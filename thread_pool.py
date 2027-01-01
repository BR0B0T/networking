import threading
import time

from concurrent.futures import ThreadPoolExecutor


NUM_TASKS = 12
MAX_WORKERS = 4
TASK_DELAY = 0.5


def process_task(task_id):
    thread_name = threading.current_thread().name
    native_id = threading.get_native_id()
    print(
        f"[{thread_name}] "
        f"Native ID: {native_id} | "
        f"Starting task {task_id}"
    )
    time.sleep(TASK_DELAY)
    print(
        f"[{thread_name}] "
        f"Completed task {task_id}"
    )


def main():
    start = time.perf_counter()
    with ThreadPoolExecutor(
        max_workers=MAX_WORKERS,
        thread_name_prefix="Worker"
    ) as executor:
        for task_id in range(1, NUM_TASKS + 1):
            executor.submit(process_task, task_id)
    elapsed = time.perf_counter() - start
    print("\n--- Performance summary ---")
    print(f"Tasks submitted: {NUM_TASKS}")
    print(f"Maximum workers: {MAX_WORKERS}")
    print(f"Elapsed: {elapsed:.4f}s")
    print(
        f"Throughput: "
        f"{NUM_TASKS / elapsed:.2f} tasks/s"
    )


if __name__ == "__main__":
    main()