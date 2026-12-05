"""
ThreadPool has a predefined number of worker threads and a task_queue. when a task is submitted one of the worker thread will pick up the task and execute it and later wait for next task

class Design:

ThreadPool
- TaskQueue (a Blocking queue that you have to implement) (Queue will have a capacity)
- Workers
- shutdown_ev
- submit(Task)

TaskQueue
- queue
- mutex
- not_empty condition
- not_full condition
- put(Task)
- get()

Task
- execute

At the end we should also create a worker class that will take care of SOLID principle (SRP) as we don't want worker thread's target in threadpool

Worker(threading.Thread):
- pool
- run()
"""

import time
import threading
from collections import deque
from abc import ABC, abstractmethod

class Task(ABC):
    @abstractmethod
    def __name__(self):
        pass

    @abstractmethod
    def execute(self):
        pass

class TaskQueue:
    def __init__(self, capacity=None):
        self.queue = deque()
        self.capacity = capacity
        self.lock = threading.Lock()
        self.not_full = threading.Condition(self.lock)
        self.not_empty = threading.Condition(self.lock)

    def put(self, task: Task):
        with self.not_full:
            while self.capacity and len(self.queue) >= self.capacity:
                self.not_full.wait()
            self.queue.append(task)
            self.not_empty.notify()

    def get(self):
        with self.not_empty:
            while len(self.queue) == 0:
                self.not_empty.wait()
            task = self.queue.popleft()
            self.not_full.notify()
            return task

    def empty(self):
        return len(self.queue) == 0

class Worker(threading.Thread):
    def __init__(self, pool):
        super().__init__()
        self.pool = pool

    def run(self):
        while True:
            if self.pool.shutdown_ev.isSet() and self.pool.taskqueue.empty():
                break
            task = self.pool.taskqueue.get()
            if task is None:
                break
            try:
                task.execute()
            except Exception as ex:
                print(f"Task: {task.__name__()} failed with {ex}")


class ThreadPool:
    def __init__(self, pool_size):
        self.taskqueue = TaskQueue(10)
        self.workers = []
        self.shutdown_ev = threading.Event()

        self.init_ev = threading.Event()
        self._init(pool_size)

    def _init(self, pool_size):
        for _ in range (pool_size):
            worker = Worker(self)
            worker.start()
            self.workers.append(worker)

        self.init_ev.set()

    def submit(self, task: Task):
        self.init_ev.wait()

        if self.shutdown_ev.isSet():
            raise Exception("ThreadPool closed")

        self.taskqueue.put(task)

    def shutdown(self):
        self.shutdown_ev.set()

        for _ in range(len(self.workers)):
            self.taskqueue.put(None)

        for worker in self.workers:
            worker.join()

class PrintTask(Task):
    def __init__(self, num):
        self.num = num

    def __name__(self):
        return "Print Task"

    def execute(self):
        print(f"Printing: {self.num}")
        time.sleep(1)

def main():
    thread_pool = ThreadPool(3)
    for i in range(20):
        print_task = PrintTask(i)
        thread_pool.submit(print_task)

    thread_pool.shutdown()

if __name__=="__main__":
    main()