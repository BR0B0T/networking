import threading
import time


def worker(stop_event):
    thread_name = threading.current_thread().name
    print(f"{thread_name} started")

    while not stop_event.is_set():
        print(f"{thread_name} working...")
        time.sleep(1)
    print(f"{thread_name} terminating")


stop_event = threading.Event()

worker_thread = threading.Thread(
    target=worker,
    args=(stop_event,),
    name="Worker-1",
    daemon=False
)

worker_thread.start()
time.sleep(5)

print("\nMain thread requesting shutdown")
stop_event.set()

print("Main thread waiting for worker")
worker_thread.join()
print(f"Worker alive: {worker_thread.is_alive()}")
print("Main thread finished")