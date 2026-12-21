import threading
import time
from collections import deque

buffer = deque()

condition  = threading.Condition()
stop_event = threading.Event()


def stream_worker():
    message_id = 0
    while not stop_event.is_set():
        if stop_event.wait(timeout=0.5):
            break
        message_id += 1
        message = {
            "message_id": message_id,
            "market_id": "1.23456",
            "back_price": 2.10,
            "lay_price": 2.12,
            "received_ns": time.perf_counter_ns()
        }

        with condition:
            if stop_event.is_set():
                break
            buffer.append(message)
            condition.notify()

        print(f"[Stream] Received message {message_id}")

    print("[Stream] Worker terminated")


def research_worker():
    processed = 0
    while True:
        with condition:
            condition.wait_for(
                lambda: bool(buffer) or stop_event.is_set()
            )
            if stop_event.is_set() and not buffer:
                break
            message = buffer.popleft()
        processing_ns = time.perf_counter_ns()
        latency_ns = (
            processing_ns - message["received_ns"]
        )
        spread = (
            message["lay_price"] -
            message["back_price"]
        )
        processed += 1
        print(
            f"[Research] Message: {message['message_id']} | "
            f"Spread: {spread:.2f} | "
            f"Latency: {latency_ns / 1000:.2f} us"
        )

    print(f"[Research] Processed {processed} messages")
    print("[Research] Worker terminated")


stream_thread = threading.Thread(
    target=stream_worker,
    name="StreamWorker"
)

research_thread = threading.Thread(
    target=research_worker,
    name="ResearchWorker"
)

stream_thread.start()
research_thread.start()

try:
    time.sleep(5)

except KeyboardInterrupt:
    print("\nShutdown requested")

finally:
    shutdown_start = time.perf_counter()
    with condition:
        stop_event.set()
        condition.notify_all()

    stream_thread.join()
    research_thread.join()
    elapsed = time.perf_counter() - shutdown_start

    print(f"Remaining messages: {len(buffer)}")
    print(f"Shutdown duration: {elapsed:.6f}s")
    print("All workers terminated")