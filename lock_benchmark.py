
import threading
import time
import statistics


NUM_WORKERS    = 4
NUM_OPERATIONS = 500
WORK_DURATION  = 0.001

lock = threading.Lock()

worker_results = [
    [] for _ in range(NUM_WORKERS)
]


def worker(worker_id):
    local_results = []
    for _ in range(NUM_OPERATIONS):
        requested = time.perf_counter_ns()
        with lock:
            acquired = time.perf_counter_ns()
            time.sleep(WORK_DURATION)

        released = time.perf_counter_ns()
        wait_time = acquired - requested
        hold_time = released - acquired
        local_results.append(
            (wait_time, hold_time)
        )
    worker_results[worker_id] = local_results


worker_threads = []

for i in range(NUM_WORKERS):
    worker_thread = threading.Thread(
        target=worker,
        args=(i,),
        name=f"Worker-{i + 1}"
    )
    worker_threads.append(worker_thread)
    worker_thread.start()


for stored_thread in worker_threads:
    stored_thread.join()


# Combine the results after all workers terminate

results = [
    observation
    for worker_result in worker_results
    for observation in worker_result
]


# Convert nanoseconds to milliseconds

wait_times = [
    wait / 1_000_000
    for wait, hold in results
]

hold_times = [
    hold / 1_000_000
    for wait, hold in results
]


def describe(name, observations):
    percentiles = statistics.quantiles(
        observations,
        n=100,
        method="inclusive"
    )
    print(f"\n--- {name} ---")
    print(f"Observations: {len(observations)}")
    print(f"Minimum:      {min(observations):.6f} ms")
    print(f"Mean:         {statistics.mean(observations):.6f} ms")
    print(f"Median:       {statistics.median(observations):.6f} ms")
    print(f"Std dev:      {statistics.stdev(observations):.6f} ms")
    print(f"P95:          {percentiles[94]:.6f} ms")
    print(f"P99:          {percentiles[98]:.6f} ms")
    print(f"Maximum:      {max(observations):.6f} ms")


describe("Lock acquisition latency", wait_times)
describe("Lock holding time", hold_times)

