import queue
import threading
import time
import statistics

NUM_MESSAGES   = 30
NUM_CONSUMERS  = 8
QUEUE_CAPACITY = 5

PRODUCER_DELAY = 0.1
CONSUMER_DELAY = 0.25

message_queue = queue.Queue(
    maxsize=QUEUE_CAPACITY
)

STOP = object()
worker_results = [[] for _ in range(NUM_CONSUMERS)]
put_results = []


def producer():
    for message_id in range(1, NUM_MESSAGES + 1):
        message = {
            "message_id": message_id,
            "created_ns": time.perf_counter_ns()
        }
        put_start_ns = time.perf_counter_ns()
        message_queue.put(message)
        put_duration_ns = (
            time.perf_counter_ns() - put_start_ns
        )
        put_results.append(put_duration_ns)
        print(
            f"[Producer] Submitted: {message_id} | "
            f"Put: {put_duration_ns / 1e6:.4f} ms | "
            f"Depth: {message_queue.qsize()}"
        )
        time.sleep(PRODUCER_DELAY)


def consumer(worker_id):
    local_results = []
    while True:
        message = message_queue.get()
        try:
            if message is STOP:
                break
            latency_ns = (
                time.perf_counter_ns()
                - message["created_ns"]
            )
            time.sleep(CONSUMER_DELAY)
            local_results.append(latency_ns)
            print(
                f"[Consumer {worker_id + 1}] "
                f"Processed: {message['message_id']} | "
                f"Latency: {latency_ns / 1e6:.2f} ms"
            )
        finally:
            message_queue.task_done()

    worker_results[worker_id] = local_results


def main():
    producer_thread = threading.Thread(
        target=producer,
        name="Producer"
    )
    consumer_threads = [
        threading.Thread(
            target=consumer,
            args=(worker_id,),
            name=f"Consumer-{worker_id + 1}"
        )
        for worker_id in range(NUM_CONSUMERS)
    ]
    start = time.perf_counter()

    for thread in consumer_threads:
        thread.start()

    producer_thread.start()
    producer_thread.join()

    for _ in consumer_threads:
        message_queue.put(STOP)

    message_queue.join()

    for thread in consumer_threads:
        thread.join()

    elapsed = time.perf_counter() - start
    latencies = [
        latency
        for results in worker_results
        for latency in results
    ]

    print("\n--- Performance summary ---")
    print(f"Consumers: {NUM_CONSUMERS}")
    print(f"Messages processed: {len(latencies)}")
    print(f"Elapsed: {elapsed:.4f}s")
    print(
        f"Throughput: "
        f"{len(latencies) / elapsed:.2f} msg/s"
    )
    print(
        f"Mean latency: "
        f"{statistics.mean(latencies) / 1e6:.2f} ms"
    )
    print(
        f"Median latency: "
        f"{statistics.median(latencies) / 1e6:.2f} ms"
    )
    print(
        f"Maximum latency: "
        f"{max(latencies) / 1e6:.2f} ms"
    )
    print(
        f"Maximum put duration: "
        f"{max(put_results) / 1e6:.4f} ms"
    )
    print("\n--- Workload distribution ---")

    for worker_id, results in enumerate(worker_results):
        print(
            f"Consumer {worker_id + 1}: "
            f"{len(results)} messages"
        )

    print(
        f"\nRemaining queue depth: "
        f"{message_queue.qsize()}"
    )


if __name__ == "__main__":
    main()