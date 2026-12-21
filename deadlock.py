
import threading
import time
import os

print(f"Process ID: {os.getpid()}")


lock_a = threading.Lock()
lock_b = threading.Lock()


def worker_a():
    with lock_a:
        print("[Worker-A] Acquired Lock A")
        time.sleep(.1)
        print("[Worker-A] Attempting Lock B")
        with lock_b:
            print("[Worker-A] Acquired Lock B")


def worker_b():
    with lock_b:
        print("[Worker-B] Acquired Lock B")
        time.sleep(.1)
        print("[Worker-B] Attempting Lock A")
        with lock_a:
            print("[Worker-B] Acquired Lock A")


worker_thread_a = threading.Thread(
    target=worker_a,
    name="Worker-A"
)

worker_thread_b = threading.Thread(
    target=worker_b,
    name="Worker-B"
)

worker_thread_a.start()
worker_thread_b.start()

worker_thread_a.join()
worker_thread_b.join()

print("All workers terminated")
