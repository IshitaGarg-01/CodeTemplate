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
from threading import Thread, RLock
import heapq
import time
import uuid


class ScheduledTask:
    def __init__(
        self,
        task_id: str,
        run_at: datetime,
        action,
        interval_seconds: int = None,
    ):
        self.task_id = task_id
        self.run_at = run_at
        self.action = action
        self.interval_seconds = interval_seconds
        self.cancelled = False


class TaskScheduler:
    def __init__(self):
        self.tasks = []
        self.sequence = 0
        self.lock = RLock()
        self.running = True

        self.worker = Thread(target=self._run, daemon=True)
        self.worker.start()

    def schedule(self, action, run_at: datetime, interval_seconds: int = None):
        if run_at is None:
            raise ValueError("run_at is required")

        task = ScheduledTask(
            task_id=str(uuid.uuid4()),
            run_at=run_at,
            action=action,
            interval_seconds=interval_seconds,
        )

        with self.lock:
            self.sequence += 1
            heapq.heappush(self.tasks, (run_at.timestamp(), self.sequence, task))

        return task.task_id

    def cancel(self, task_id: str):
        with self.lock:
            for _, _, task in self.tasks:
                if task.task_id == task_id:
                    task.cancelled = True
                    return True
        return False

    def _run(self):
        while self.running:
            task = None

            with self.lock:
                while self.tasks:
                    run_timestamp, _, first_task = self.tasks[0]

                    if first_task.cancelled:
                        heapq.heappop(self.tasks)
                        continue

                    if run_timestamp > datetime.now().timestamp():
                        break

                    heapq.heappop(self.tasks)
                    task = first_task
                    break

            if task is not None:
                try:
                    task.action()
                except Exception as error:
                    print(f"Task {task.task_id} failed: {error}")

                if task.interval_seconds is not None and not task.cancelled:
                    next_run = datetime.fromtimestamp(
                        task.run_at.timestamp() + task.interval_seconds
                    )
                    task.run_at = next_run

                    with self.lock:
                        self.sequence += 1
                        heapq.heappush(
                            self.tasks,
                            (next_run.timestamp(), self.sequence, task),
                        )

            time.sleep(0.05)

    def shutdown(self):
        self.running = False
        self.worker.join(timeout=1)


if __name__ == "__main__":
    from datetime import timedelta

    scheduler = TaskScheduler()

    scheduler.schedule(
        lambda: print("Task executed"),
        datetime.now() + timedelta(seconds=1),
    )

    time.sleep(2)
    scheduler.shutdown()
