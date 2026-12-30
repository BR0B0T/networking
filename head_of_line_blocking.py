import queue
import threading
import time
import statistics

NUM_CONSUMERS = 1

message_queue = queue.Queue()
STOP = object()

latency_results = []
results_lock = threading.Lock()

MESSAGES = [
    (1, 1.00),
    (2, 1.00),
    (3, 1.00),
    (4, 1.00),
    (5, 1.00),
]


def consumer(consumer_id):
    while True:
        message = message_queue.get()
        try:
            if message is STOP:
                break

            message_id, service_time, created_ns = message

            started_ns = time.perf_counter_ns()
            latency_ms = (started_ns - created_ns) / 1e6

            time.sleep(service_time)

            completed_ns  = time.perf_counter_ns()
            completion_ms = (completed_ns - created_ns) / 1e6

            with results_lock:
                latency_results.append(latency_ms)

            print(
                f"[Consumer {consumer_id}] "
                f"Message: {message_id} | "
                f"Waiting: {latency_ms:.2f} ms | "
                f"Completion: {completion_ms:.2f} ms"
            )

        finally:
            message_queue.task_done()


def main():
    workers = [
        threading.Thread(
            target=consumer,
            args=(i + 1,)
        )
        for i in range(NUM_CONSUMERS)
    ]

    start = time.perf_counter()

    for message_id, service_time in MESSAGES:
        message_queue.put(
            (
                message_id,
                service_time,
                time.perf_counter_ns()
            )
        )

    for worker in workers:
        worker.start()

    for _ in workers:
        message_queue.put(STOP)

    message_queue.join()

    for worker in workers:
        worker.join()

    elapsed = time.perf_counter() - start

    print("\n--- Performance summary ---")
    print(f"Consumers: {NUM_CONSUMERS}")
    print(f"Messages processed: {len(latency_results)}")
    print(f"Elapsed: {elapsed:.4f}s")

    print(
        f"Mean latency: "
        f"{statistics.mean(latency_results):.2f} ms"
    )

    print(
        f"Maximum latency: "
        f"{max(latency_results):.2f} ms"
    )


if __name__ == "__main__":
    main()