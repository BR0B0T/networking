import threading
import time


def worker(stop_event):
    print("Worker started")
    print("Worker waiting for 10 seconds...")

    start = time.perf_counter()
    event_triggered = stop_event.wait(timeout=10)
    elapsed = time.perf_counter() - start

    print(f"Event triggered: {event_triggered}")
    print(f"Worker waited: {elapsed:.4f} seconds")
    print("Worker terminating")


stop_event = threading.Event()

worker_thread = threading.Thread(
    target=worker,
    args=(stop_event,),
    name="Worker-1",
    daemon=False
)

worker_thread.start()

time.sleep(3)
print("\nMain thread setting Event")

# stop_event.set()
worker_thread.join()

print("Main thread finished")