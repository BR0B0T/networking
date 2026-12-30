import queue
import threading
import time
import statistics

NUM_PRODUCERS = 3
NUM_CONSUMERS = 5

MESSAGES_PER_PRODUCER = 20
QUEUE_CAPACITY = 10

PRODUCER_DELAY = 0.1
CONSUMER_DELAY = 0.15

message_queue = queue.Queue(
    maxsize=QUEUE_CAPACITY
)

STOP = object()

producer_results = [[] for _ in range(NUM_PRODUCERS)]
consumer_results = [[] for _ in range(NUM_CONSUMERS)]


def producer(producer_id):

    time.sleep(
        producer_id * PRODUCER_DELAY / NUM_PRODUCERS
    )

    local_results = []
    local_results = []
    for message_id in range(
        1, MESSAGES_PER_PRODUCER + 1
    ):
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
        local_results.append(put_duration_ns)

        print(
            f"[Producer {producer_id + 1}] "
            f"Submitted: {message_id} | "
            f"Put: {put_duration_ns / 1e6:.4f} ms | "
            f"Depth: {message_queue.qsize()}"
        )

        time.sleep(PRODUCER_DELAY)
    producer_results[producer_id] = local_results


def consumer(consumer_id):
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

            local_results.append({
                "producer_id": message["producer_id"],
                "message_id": message["message_id"],
                "latency_ns": latency_ns
            })

            print(
                f"[Consumer {consumer_id + 1}] "
                f"Processed: "
                f"P{message['producer_id'] + 1}:"
                f"M{message['message_id']} | "
                f"Latency: {latency_ns / 1e6:.2f} ms"
            )

        finally:
            message_queue.task_done()

    consumer_results[consumer_id] = local_results


def main():
    producers = [
        threading.Thread(
            target=producer,
            args=(producer_id,),
            name=f"Producer-{producer_id + 1}"
        )
        for producer_id in range(NUM_PRODUCERS)
    ]

    consumers = [
        threading.Thread(
            target=consumer,
            args=(consumer_id,),
            name=f"Consumer-{consumer_id + 1}"
        )
        for consumer_id in range(NUM_CONSUMERS)
    ]

    start = time.perf_counter()

    for thread in consumers:
        thread.start()

    for thread in producers:
        thread.start()

    for thread in producers:
        thread.join()

    for _ in consumers:
        message_queue.put(STOP)

    message_queue.join()

    for thread in consumers:
        thread.join()

    elapsed = time.perf_counter() - start

    records = [
        record
        for results in consumer_results
        for record in results
    ]

    latencies = [
        record["latency_ns"]
        for record in records
    ]

    put_durations = [
        duration
        for results in producer_results
        for duration in results
    ]

    expected_messages = (
        NUM_PRODUCERS * MESSAGES_PER_PRODUCER
    )

    expected_ids = {
        (producer_id, message_id)
        for producer_id in range(NUM_PRODUCERS)
        for message_id in range(
            1, MESSAGES_PER_PRODUCER + 1
        )
    }

    processed_ids = {
        (record["producer_id"], record["message_id"])
        for record in records
    }

    duplicates = len(records) - len(processed_ids)
    missing = expected_ids - processed_ids
    unexpected = processed_ids - expected_ids

    print("\n--- Performance summary ---")
    print(f"Producers: {NUM_PRODUCERS}")
    print(f"Consumers: {NUM_CONSUMERS}")
    print(f"Expected messages: {expected_messages}")
    print(f"Messages processed: {len(records)}")
    print(f"Elapsed: {elapsed:.4f}s")

    print(
        f"Throughput: "
        f"{len(records) / elapsed:.2f} msg/s"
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

    percentiles = statistics.quantiles(
        latencies,
        n=100,
        method="inclusive"
    )

    print(f"P95 latency: {percentiles[94] / 1e6:.2f} ms")
    print(f"P99 latency: {percentiles[98] / 1e6:.2f} ms")

    print(
        f"Maximum put duration: "
        f"{max(put_durations) / 1e6:.4f} ms"
    )

    print("\n--- Producer statistics ---")

    for producer_id, results in enumerate(producer_results):
        print(
            f"Producer {producer_id + 1} | "
            f"Messages: {len(results)} | "
            f"Mean put: "
            f"{statistics.mean(results) / 1e6:.4f} ms | "
            f"Max put: "
            f"{max(results) / 1e6:.4f} ms"
        )

    print("\n--- Workload distribution ---")

    for consumer_id, results in enumerate(
        consumer_results
    ):

        print(
            f"Consumer {consumer_id + 1}: "
            f"{len(results)} messages"
        )

    print("\n--- Message integrity ---")

    print(f"Missing messages: {len(missing)}")
    print(f"Duplicate messages: {duplicates}")
    print(f"Unexpected messages: {len(unexpected)}")

    print(
        f"Remaining queue depth: "
        f"{message_queue.qsize()}"
    )


if __name__ == "__main__":
    main()