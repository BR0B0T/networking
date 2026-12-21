import threading
import time
import os


def cpu_worker(stop_event):
    result = 0
    while not stop_event.is_set():
        for i in range(100_000):
            result += i * i


stop_event = threading.Event()
worker_threads = []

NUM_WORKERS = 8

print(f"Process ID: {os.getpid()}")

for i in range(NUM_WORKERS):
    worker_thread = threading.Thread(
        target=cpu_worker,
        args=(stop_event,),
        name=f"CPU-Worker-{i + 1}"
    )
    worker_threads.append(worker_thread)
    worker_thread.start()


try:
    time.sleep(60)

except KeyboardInterrupt:
    print("\nShutdown requested")

finally:
    stop_event.set()
    for stored_thread in worker_threads:
        stored_thread.join()
    print("All workers terminated")