import queue
import threading
import time

NUM_MESSAGES = 10

message_queue = queue.Queue(maxsize=5)

STOP = object()


def producer():
    for message_id in range(1, NUM_MESSAGES + 1):
        message = {
            "message_id": message_id,
            "created_ns": time.perf_counter_ns()
        }
        put_start_ns = time.perf_counter_ns()
        message_queue.put(message)
        put_elapsed_ns = (time.perf_counter_ns() - put_start_ns)
        print(
            f"[Producer] Message {message_id} | "
            f"Put duration: {put_elapsed_ns / 1e6:.4f} ms | "
            f"Queue depth: {message_queue.qsize()}"
        )
        print(
            f"[Producer] Submitted: {message_id}"
        )
        time.sleep(0.1)
    message_queue.put(STOP)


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
            time.sleep(0.25)
            print(
                f"[Consumer] Processed: "
                f"{message['message_id']} | "
                f"Latency: {latency_ns / 1e6:.2f} ms"
            )
        finally:
            message_queue.task_done()


def main():
    producer_thread = threading.Thread(
        target=producer,
        name="Producer"
    )
    consumer_thread = threading.Thread(
        target=consumer,
        name="Consumer"
    )
    start = time.perf_counter()
    consumer_thread.start()
    producer_thread.start()

    producer_thread.join()
    message_queue.join()
    consumer_thread.join()

    elapsed = time.perf_counter() - start
    print(f"\nElapsed: {elapsed:.4f}s")


if __name__ == "__main__":
    main()