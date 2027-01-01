import threading
import time

from concurrent.futures import ThreadPoolExecutor


NUM_TASKS   = 4
MAX_WORKERS = 2
TASK_DELAY  = 3


def process_task(task_id):
    thread_name = threading.current_thread().name
    print(f"[{thread_name}] Starting task {task_id}")
    time.sleep(TASK_DELAY)
    result = task_id * 10
    print(f"[{thread_name}] Completed task {task_id}")
    return result


def inspect_futures(futures):
    for task_id, future in enumerate(futures, start=1):
        print(
            f"Task {task_id} | "
            f"Running: {future.running()} | "
            f"Done: {future.done()} | "
            f"Cancelled: {future.cancelled()}"
        )


def main():
    start = time.perf_counter()
    with ThreadPoolExecutor(
        max_workers=MAX_WORKERS,
        thread_name_prefix="Worker"
    ) as executor:
        futures = [
            executor.submit(process_task, task_id)
            for task_id in range(1, NUM_TASKS + 1)
        ]
        print("\n--- Immediately after submission ---")
        inspect_futures(futures)
        time.sleep(3.5)
        print("\n--- After 3.5 seconds ---")
        inspect_futures(futures)

    print("\n--- After executor shutdown ---")
    inspect_futures(futures)
    elapsed = time.perf_counter() - start
    print(f"\nElapsed: {elapsed:.4f}s")


if __name__ == "__main__":
    main()