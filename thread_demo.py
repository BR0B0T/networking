import threading
import os


def worker():
    print("--- Inside worker() ---")
    print(f"Process ID: {os.getpid()}")
    print(f"Thread: {threading.current_thread().name}")


print("--- Before creating worker ---")
print(f"Process ID: {os.getpid()}")
print(f"Thread: {threading.current_thread().name}")

worker_thread = threading.Thread(
    target=worker,
    name="MyWorker"
)

worker_thread.start()
worker_thread.join()

print("--- After join() ---")
print(f"Process ID: {os.getpid()}")
print(f"Thread: {threading.current_thread().name}")