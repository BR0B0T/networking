import queue
import threading
import time
import statistics

QUEUE_CAPACITY = 100
NUM_CONSUMERS = 2

message_queue = queue.Queue(
    maxsize=QUEUE_CAPACITY
)

stop_event = threading.Event()

STOP = object()

latency_results = [
    [] for _ in range(NUM_CONSUMERS)
]


def stream_worker():
    message_id = 0
    while not stop_event.is_set():
        if stop_event.wait(timeout=0.01):
            break
        message_id += 1
        message = {
            "message_id": message_id,
            "market_id": "1.23456",
            "back_price": 2.10,
            "lay_price": 2.12,
            "received_ns": time.perf_counter_ns()
        }
        while not stop_event.is_set():
            try:
                message_queue.put(
                    message,
                    timeout=0.1
                )
                break
            except queue.Full:
                print("[Stream] Queue saturated")
    print("[Stream] Worker terminated")


def research_worker(worker_id):
    local_latencies = []
    while True:
        message = message_queue.get()
        try:
            if message is STOP:
                break
            processing_ns = time.perf_counter_ns()
            latency_ns = (
                processing_ns -
                message["received_ns"]
            )
            local_latencies.append(latency_ns)
            spread = (
                message["lay_price"] -
                message["back_price"]
            )
            # Simulate research workload
            time.sleep(0.005)
        finally:
            message_queue.task_done()
    latency_results[worker_id] = local_latencies
    print(
        f"[Research {worker_id}] "
        f"Processed {len(local_latencies)} messages"
    )


def main():
    research_threads = []
    for worker_id in range(NUM_CONSUMERS):
        worker_thread = threading.Thread(
            target=research_worker,
            args=(worker_id,),
            name=f"Research-{worker_id}"
        )
        research_threads.append(worker_thread)
        worker_thread.start()
    stream_thread = threading.Thread(
        target=stream_worker,
        name="StreamWorker"
    )
    stream_thread.start()
    try:
        for _ in range(5):
            time.sleep(1)
            print(
                f"[Main] Queue depth: "
                f"{message_queue.qsize()}"
            )

    except KeyboardInterrupt:
        print("\nShutdown requested")

    finally:
        shutdown_start = time.perf_counter()
        stop_event.set()
        stream_thread.join()
        for _ in research_threads:
            message_queue.put(STOP)
        message_queue.join()

        for worker_thread in research_threads:
            worker_thread.join()

        shutdown_elapsed = (
            time.perf_counter() - shutdown_start
        )
        latencies_us = [
            latency / 1000
            for result in latency_results
            for latency in result
        ]

        print("\n--- Pipeline statistics ---")
        print(
            f"Messages processed: "
            f"{len(latencies_us)}"
        )

        if latencies_us:
            print(
                f"Mean latency: "
                f"{statistics.mean(latencies_us):.2f} us"
            )
            print(
                f"Median latency: "
                f"{statistics.median(latencies_us):.2f} us"
            )
            print(
                f"Maximum latency: "
                f"{max(latencies_us):.2f} us"
            )

        if len(latencies_us) >= 2:
            percentiles = statistics.quantiles(
                latencies_us,
                n=100,
                method="inclusive"
            )
            print(
                f"P95 latency: "
                f"{percentiles[94]:.2f} us"
            )
            print(
                f"P99 latency: "
                f"{percentiles[98]:.2f} us"
            )

        print(
            f"Remaining messages: "
            f"{message_queue.qsize()}"
        )
        print(
            f"Shutdown duration: "
            f"{shutdown_elapsed:.6f}s"
        )


if __name__ == "__main__":
    main()