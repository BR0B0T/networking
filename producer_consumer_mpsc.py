import queue
import threading
import time
import statistics

NUM_MESSAGES   = 10
QUEUE_CAPACITY = 5
CONSUMER_DELAY = 0.1

PRODUCERS = [
    ("P1", 0.1),
    ("P2", 0.2),
    ("P3", 0.25)
]

message_queue = queue.Queue(
    maxsize=QUEUE_CAPACITY
)

STOP = object()

latency_results = []
put_results = {}


def producer(producer_id, delay):
    put_durations = []
    for message_id in range(1, NUM_MESSAGES + 1):
        message = {
            "producer_id": producer_id,
            "message_id": message_id,
            "created_ns": time.perf_counter_ns()
        }
        put_start_ns = time.perf_counter_ns()
        message_queue.put(message)
        put_duration_ns = (
            time.perf_counter_ns() - put_start_ns
        )
        put_durations.append(put_duration_ns)

        print(
            f"[{producer_id}] "
            f"Submitted: {message_id} | "
            f"Put: {put_duration_ns / 1e6:.4f} ms | "
            f"Depth: {message_queue.qsize()}"
        )
        time.sleep(delay)

    put_results[producer_id] = put_durations
    print(f"[{producer_id}] Finished")


def consumer():
    while True:
        message = message_queue.get()
        try:
            if message is STOP:
                break
            latency_ns = (
                time.perf_counter_ns()
                - message["created_ns"]
            )
            latency_results.append(latency_ns)
            time.sleep(CONSUMER_DELAY)
            print(
                f"[Consumer] Processed: "
                f"{message['producer_id']}:"
                f"{message['message_id']} | "
                f"Latency: {latency_ns / 1e6:.2f} ms"
            )
        finally:
            message_queue.task_done()


def main():
    consumer_thread = threading.Thread(
        target=consumer,
        name="Consumer"
    )
    producer_threads = [
        threading.Thread(
            target=producer,
            args=(producer_id, delay),
            name=producer_id
        )
        for producer_id, delay in PRODUCERS
    ]
    start = time.perf_counter()
    consumer_thread.start()

    for thread in producer_threads:
        thread.start()

    for thread in producer_threads:
        thread.join()

    message_queue.put(STOP)
    message_queue.join()

    consumer_thread.join()

    elapsed = time.perf_counter() - start

    print("\n--- Performance summary ---")

    print(
        f"Messages processed: "
        f"{len(latency_results)}"
    )

    print(f"Elapsed: {elapsed:.4f}s")

    print(
        f"Throughput: "
        f"{len(latency_results) / elapsed:.2f} msg/s"
    )

    print(
        f"Mean latency: "
        f"{statistics.mean(latency_results) / 1e6:.2f} ms"
    )

    print(
        f"Median latency: "
        f"{statistics.median(latency_results) / 1e6:.2f} ms"
    )

    print(
        f"Maximum latency: "
        f"{max(latency_results) / 1e6:.2f} ms"
    )

    print("\n--- Producer statistics ---")

    for producer_id, _ in PRODUCERS:
        durations = put_results[producer_id]
        print(
            f"{producer_id} | "
            f"Mean put: "
            f"{statistics.mean(durations) / 1e6:.4f} ms | "
            f"Max put: "
            f"{max(durations) / 1e6:.4f} ms"
        )

    print(
        f"\nRemaining queue depth: "
        f"{message_queue.qsize()}"
    )


if __name__ == "__main__":
    main()