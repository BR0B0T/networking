import queue
import threading
import time

NUM_MESSAGES   = 10
QUEUE_CAPACITY = 5

DECODE_DELAY   = 0.05
RESEARCH_DELAY = 0.10
DATABASE_DELAY = 0.20

STOP = object()

decode_queue   = queue.Queue(maxsize=QUEUE_CAPACITY)
research_queue = queue.Queue(maxsize=QUEUE_CAPACITY)
database_queue = queue.Queue(maxsize=QUEUE_CAPACITY)

latency_results = []


def producer():
    for message_id in range(1, NUM_MESSAGES + 1):
        message = {
            "message_id": message_id,
            "created_ns": time.perf_counter_ns()
        }
        decode_queue.put(message)
        print(f"[Producer] Message: {message_id}")
    decode_queue.put(STOP)


def decoder():
    while True:
        message = decode_queue.get()
        try:
            if message is STOP:
                research_queue.put(STOP)
                break
            time.sleep(DECODE_DELAY)
            message["decoded"] = True
            print(
                f"[Decoder] Message: "
                f"{message['message_id']}"
            )
            research_queue.put(message)
        finally:
            decode_queue.task_done()


def researcher():
    while True:
        message = research_queue.get()
        try:
            if message is STOP:
                database_queue.put(STOP)
                break
            time.sleep(RESEARCH_DELAY)
            message["research_complete"] = True
            print(
                f"[Research] Message: "
                f"{message['message_id']}"
            )
            database_queue.put(message)
        finally:
            research_queue.task_done()


def database_writer():
    while True:
        message = database_queue.get()
        try:
            if message is STOP:
                break
            time.sleep(DATABASE_DELAY)
            completed_ns = time.perf_counter_ns()
            latency_ms   = (completed_ns - message["created_ns"]) / 1e6
            latency_results.append(latency_ms)
            print(
                f"[Database] Message: "
                f"{message['message_id']} | "
                f"Latency: {latency_ms:.2f} ms"
            )
        finally:
            database_queue.task_done()


def main():
    threads = [
        threading.Thread(
            target=database_writer,
            name="Database"
        ),
        threading.Thread(
            target=researcher,
            name="Research"
        ),
        threading.Thread(
            target=decoder,
            name="Decoder"
        ),
        threading.Thread(
            target=producer,
            name="Producer"
        )
    ]

    start = time.perf_counter()

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    elapsed = time.perf_counter() - start

    print("\n--- Performance summary ---")
    print(f"Messages processed: {len(latency_results)}")
    print(f"Elapsed: {elapsed:.4f}s")

    print(
        f"Throughput: "
        f"{len(latency_results) / elapsed:.2f} msg/s"
    )

    print(
        f"Mean latency: "
        f"{sum(latency_results) / len(latency_results):.2f} ms"
    )

    print(
        f"Maximum latency: "
        f"{max(latency_results):.2f} ms"
    )

    print("\n--- Remaining queue depths ---")
    print(f"Decode: {decode_queue.qsize()}")
    print(f"Research: {research_queue.qsize()}")
    print(f"Database: {database_queue.qsize()}")


if __name__ == "__main__":
    main()