"""
Task Scheduler
==============

Primary Requirements:
- Schedule tasks to run at a future time.
- Schedule repeating tasks with a fixed interval.
- Execute tasks from a background worker.
- Cancel scheduled tasks.

Entities:
- ScheduledTask
- TaskScheduler
"""



from datetime import datetime
from enum import Enum
from threading import Thread, Condition
import heapq
import time
import uuid


class TaskType(Enum):
    ONE_TIME = "one_time"
    RECURRING = "recurring"


class ScheduledTask:

    def __init__(
        self,
        task_id,
        run_at,
        action,
        task_type,
        interval_seconds=None
    ):
        self.task_id = task_id
        self.run_at = run_at
        self.action = action
        self.task_type = task_type
        self.interval_seconds = interval_seconds
        self.cancelled = False


class TaskScheduler:

    def __init__(self):

        # Min heap: (execution_time, sequence, task)
        self.tasks = []

        # Dictionary for O(1) task lookup
        self.active_tasks = {}

        # Tie-breaker for tasks with same execution time
        self.sequence = 0

        # Synchronization between scheduler and worker
        self.condition = Condition()

        self.running = True

        # Start background worker
        self.worker = Thread(target=self._run, daemon=True)
        self.worker.start()

    # Schedule immediate, delayed, one-time or recurring task
    def schedule(
        self,
        action,
        run_at=None,
        task_type=TaskType.ONE_TIME,
        interval_seconds=None
    ):

        if not callable(action):
            raise ValueError("Action must be callable")

        # Immediate execution if run_at is not provided
        if run_at is None:
            run_at = datetime.now()

        if task_type == TaskType.RECURRING:
            if interval_seconds is None or interval_seconds <= 0:
                raise ValueError("Recurring task requires positive interval")

        elif interval_seconds is not None:
            raise ValueError("Interval is only valid for recurring tasks")

        task = ScheduledTask(
            task_id=str(uuid.uuid4()),
            run_at=run_at,
            action=action,
            task_type=task_type,
            interval_seconds=interval_seconds
        )

        with self.condition:

            if not self.running:
                raise RuntimeError("Scheduler is shut down")

            self.active_tasks[task.task_id] = task

            self.sequence += 1

            heapq.heappush(
                self.tasks,
                (run_at.timestamp(), self.sequence, task)
            )

            # Wake worker if a new earlier task is scheduled
            self.condition.notify()

        return task.task_id

    # Cancel a scheduled task
    def cancel(self, task_id):

        with self.condition:

            task = self.active_tasks.get(task_id)

            if task is None:
                return False

            task.cancelled = True

            # Remove from active lookup
            del self.active_tasks[task_id]

            # Lazy deletion from heap
            self.condition.notify()

            return True

    # Background worker
    def _run(self):

        while True:

            task = None

            with self.condition:

                while self.running:

                    # Remove cancelled tasks from heap top
                    # self.tasks[0][2].cancelled means tasks[0] is a tuple (run_timestamp, sequence, task), and we check if task.cancelled is True
                    while self.tasks and self.tasks[0][2].cancelled: 
                        heapq.heappop(self.tasks)

                    # No tasks available
                    if not self.tasks:
                        self.condition.wait()
                        continue

                    run_timestamp, _, next_task = self.tasks[0]

                    current_time = time.time()

                    # Task is not due yet
                    if run_timestamp > current_time:

                        # this makes worker sleep until the next scheduled task is due, while still allowing schedule() or cancel() to wake it early.
                        self.condition.wait(
                            timeout=run_timestamp - current_time
                        )
                        continue

                    # Task is due
                    heapq.heappop(self.tasks)
                    task = next_task
                    break

                # Shutdown
                if not self.running:
                    return

            # Execute outside lock
            if task is not None and not task.cancelled:

                try:
                    task.action()

                except Exception as error:
                    print(f"Task {task.task_id} failed: {error}")

                with self.condition:

                    # Reschedule recurring tasks
                    if (
                        self.running
                        and not task.cancelled
                        and task.task_type == TaskType.RECURRING
                    ):

                        # Fixed-rate scheduling
                        next_run = datetime.fromtimestamp(
                            task.run_at.timestamp()
                            + task.interval_seconds
                        )

                        task.run_at = next_run

                        self.sequence += 1

                        heapq.heappush(
                            self.tasks,
                            (
                                next_run.timestamp(),
                                self.sequence,
                                task
                            )
                        )

                        self.condition.notify()

                    else:
                        # One-time task completed
                        self.active_tasks.pop(task.task_id, None)

    # Graceful shutdown
    def shutdown(self):

        with self.condition:
            self.running = False
            self.condition.notify_all()

        # Wait for currently executing action to finish
        self.worker.join()


# -------------------------
# Example usage
# -------------------------

if __name__ == "__main__":

    from datetime import timedelta

    scheduler = TaskScheduler()

    # 1. Immediate task
    task1 = scheduler.schedule(
        lambda: print("Immediate task executed")
    )

    # 2. Delayed task (execute after 5 seconds)
    task2 = scheduler.schedule(
        lambda: print("Delayed task executed"),
        run_at=datetime.now() + timedelta(seconds=5)
    )

    # 3. One-time task (execute at a specified time)
    task3 = scheduler.schedule(
        lambda: print("One-time task executed"),
        run_at=datetime.now() + timedelta(seconds=8),
        task_type=TaskType.ONE_TIME
    )

    # 4. Recurring task (every 3 seconds)
    task4 = scheduler.schedule(
        lambda: print("Recurring task executed"),
        run_at=datetime.now() + timedelta(seconds=2),
        task_type=TaskType.RECURRING,
        interval_seconds=3
    )

    time.sleep(12)

    # Cancel recurring task
    scheduler.cancel(task4)

    scheduler.shutdown()


