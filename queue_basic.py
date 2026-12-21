import queue
import time

# message_queue = queue.Queue()

# message_queue.put("Market update 1")
# message_queue.put("Market update 2")
# message_queue.put("Market update 3")
# print(f"Queue size: {message_queue.qsize()}")

# message = message_queue.get()
# print(f"Retrieved: {message}")
# print(f"Queue size: {message_queue.qsize()}")

# message = message_queue.get()
# print(f"Retrieved: {message}")
# print(f"Queue size: {message_queue.qsize()}")

# message = message_queue.get()
# print(f"Retrieved: {message}")
# print(f"Queue size: {message_queue.qsize()}")

# # message = message_queue.get(block=False)
# # print("finished")


# message_queue = queue.Queue()
# start = time.perf_counter()

# try:
#     message = message_queue.get(timeout=3)

# except queue.Empty:
#     print("No messages available")

# elapsed = time.perf_counter() - start
# print(f"Elapsed: {elapsed:.4f}s")



message_queue = queue.Queue(maxsize=3)

message_queue.put("M1")
message_queue.put("M2")
message_queue.put("M3")

print(f"Queue size: {message_queue.qsize()}")
print(f"Queue full: {message_queue.full()}")

try:
    message_queue.put_nowait("M4")

except queue.Full:
    print("Unable to insert M4: queue is full")

message = message_queue.get()
print(f"Retrieved: {message}")

message_queue.put_nowait("M4")
print(f"Queue size: {message_queue.qsize()}")