import queue
import threading
import time

# message_queue = queue.Queue()


# def producer():
#     for i in range(1, 6):
#         time.sleep(1)
#         message = f"Market update {i}"
#         message_queue.put(message)
#         print(f"[Producer] Added: {message}")


# def consumer():
#     for _ in range(5):
#         message = message_queue.get()
#         print(f"[Consumer] Processing: {message}")


# producer_thread = threading.Thread(
#     target=producer,
#     name="Producer"
# )

# consumer_thread = threading.Thread(
#     target=consumer,
#     name="Consumer"
# )

# consumer_thread.start()
# producer_thread.start()

# producer_thread.join()
# consumer_thread.join()

# print("All threads terminated")

####################################################
####################################################

# message_queue = queue.Queue()

# message_queue.put("M1")
# message_queue.put("M2")
# message_queue.put("M3")

# print(f"Queue size: {message_queue.qsize()}")
# print(f"Unfinished: {message_queue.unfinished_tasks}")

# message = message_queue.get()

# print(f"\nRetrieved: {message}")
# print(f"Queue size: {message_queue.qsize()}")
# print(f"Unfinished: {message_queue.unfinished_tasks}")

# message_queue.task_done()

# print("\nTask completed")
# print(f"Queue size: {message_queue.qsize()}")
# print(f"Unfinished: {message_queue.unfinished_tasks}")


####################################################
####################################################

message_queue = queue.Queue()


def consumer():
    for _ in range(3):
        message = message_queue.get()
        print(f"[Worker] Processing: {message}")
        time.sleep(2)
        message_queue.task_done() # comment out to see what happens
        print(f"[Worker] Completed: {message}")


for i in range(1, 4):
    message_queue.put(f"Task {i}")


worker_thread = threading.Thread(
    target=consumer,
    name="Consumer"
)

worker_thread.start()
print("[Main] Waiting for tasks to complete")

start = time.perf_counter()
message_queue.join()
elapsed = time.perf_counter() - start
print(f"[Main] All tasks completed after {elapsed:.4f}s")

worker_thread.join()
print("[Main] Worker terminated")