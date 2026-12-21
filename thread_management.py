import threading
import time


def worker(stop_event):

    thread_name = threading.current_thread().name
    print(f"{thread_name} started")

    while not stop_event.is_set():
        print(f"{thread_name} working...")
        if stop_event.wait(timeout=2):
            break
    print(f"{thread_name} terminated")


stop_event = threading.Event()

worker_threads = []

for i in range(3):
    worker_thread = threading.Thread(
        target=worker,
        args=(stop_event,),
        name=f"Worker-{i + 1}",
        daemon=False
    )
    worker_threads.append(worker_thread)
    worker_thread.start()


time.sleep(5)

print("\nMain thread requesting shutdown")

stop_event.set()

for stored_thread in worker_threads:
    stored_thread.join()

print("\nAll workers terminated")
print("Main thread finished")