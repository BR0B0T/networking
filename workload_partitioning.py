import queue
import threading
import time
import zlib

NUM_CONSUMERS = 3

STOP = object()

partition_queues = [
    queue.Queue()
    for _ in range(NUM_CONSUMERS)
]

MESSAGES = [
    ("1.23456", 1, 2.10),
    ("1.23457", 1, 3.50),
    ("1.23456", 2, 2.12),
    ("1.23458", 1, 1.85),
    ("1.23456", 3, 2.14),
    ("1.23457", 2, 3.55),
]


def get_partition(market_id):
    hash_value = zlib.crc32(
        market_id.encode("utf-8")
    )
    return hash_value % NUM_CONSUMERS


def dispatcher():
    for market_id, sequence, price in MESSAGES:
        partition_id = get_partition(market_id)
        message = {
            "market_id": market_id,
            "sequence": sequence,
            "price": price
        }
        partition_queues[partition_id].put(message)
        print(
            f"[Dispatcher] "
            f"Market: {market_id} | "
            f"Sequence: {sequence} | "
            f"Partition: {partition_id}"
        )


def consumer(partition_id):
    message_queue = partition_queues[partition_id]
    market_cache = {}

    while True:
        message = message_queue.get()
        try:
            if message is STOP:
                break

            market_id = message["market_id"]
            sequence = message["sequence"]
            price = message["price"]

            # Simulate variable processing times
            if sequence == 1:
                time.sleep(0.3)
            else:
                time.sleep(0.01)

            market_cache[market_id] = {
                "sequence": sequence,
                "price": price
            }

            print(
                f"[Consumer {partition_id}] "
                f"Market: {market_id} | "
                f"Sequence: {sequence} | "
                f"Price: {price:.2f}"
            )

        finally:
            message_queue.task_done()

    print(
        f"[Consumer {partition_id}] "
        f"Final cache: {market_cache}"
    )


def main():
    consumers = [
        threading.Thread(
            target=consumer,
            args=(partition_id,),
            name=f"Consumer-{partition_id}"
        )
        for partition_id in range(NUM_CONSUMERS)
    ]

    dispatcher_thread = threading.Thread(
        target=dispatcher,
        name="Dispatcher"
    )

    start = time.perf_counter()

    for thread in consumers:
        thread.start()

    dispatcher_thread.start()
    dispatcher_thread.join()

    for message_queue in partition_queues:
        message_queue.put(STOP)

    for message_queue in partition_queues:
        message_queue.join()

    for thread in consumers:
        thread.join()

    elapsed = time.perf_counter() - start
    print(f"\nElapsed: {elapsed:.4f}s")


if __name__ == "__main__":
    main()