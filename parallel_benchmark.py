
import time

from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor
)


NUM_WORKERS = 8
NUM_ITERATIONS = 10_000_000


def cpu_task(iterations):
    result = 0
    for i in range(iterations):
        result += i * i
    return result


def main():
    tasks = [NUM_ITERATIONS] * NUM_WORKERS


    ################# Sequential execution #################

    start = time.perf_counter()
    sequential_results = [
        cpu_task(iterations)
        for iterations in tasks
    ]
    sequential_time = time.perf_counter() - start


    ################# Multithreaded execution #################

    start = time.perf_counter()
    with ThreadPoolExecutor(
        max_workers=NUM_WORKERS
    ) as executor:
        threaded_results = list(
            executor.map(cpu_task, tasks)
        )
    threaded_time = time.perf_counter() - start


    # Multiprocessing

    start = time.perf_counter()

    with ProcessPoolExecutor(
        max_workers=NUM_WORKERS
    ) as executor:
        process_results = list(
            executor.map(cpu_task, tasks)
        )

    process_time = time.perf_counter() - start


    # Verify correctness

    assert sequential_results == threaded_results
    assert sequential_results == process_results


    # Results

    print("\n--- Benchmark results ---")

    print(f"Sequential:       {sequential_time:.4f} seconds")
    print(f"Multithreading:   {threaded_time:.4f} seconds")
    print(f"Multiprocessing:  {process_time:.4f} seconds")

    print("\n--- Speedup ---")

    print(f"Threads:   {sequential_time / threaded_time:.2f}x")
    print(f"Processes: {sequential_time / process_time:.2f}x")


if __name__ == "__main__":

    main()
