# import threading
# import time


# NUM_WORKERS = 10
# NUM_INCREMENTS = 100

# counter = 0
# counter_lock = threading.Lock()


# def worker():
#     global counter
#     for _ in range(NUM_INCREMENTS):
#         with counter_lock:
#             temporary = counter
#             time.sleep(0.001)
#             temporary += 1
#             counter = temporary


# worker_threads = []
# start = time.perf_counter()

# for i in range(NUM_WORKERS):
#     worker_thread = threading.Thread(
#         target=worker,
#         name=f"Worker-{i + 1}"
#     )
#     worker_threads.append(worker_thread)
#     worker_thread.start()


# for stored_thread in worker_threads:
#     stored_thread.join()


# elapsed = time.perf_counter() - start
# expected = NUM_WORKERS * NUM_INCREMENTS
# lost_updates = expected - counter

# print(f"Expected counter: {expected}")
# print(f"Actual counter:   {counter}")
# print(f"Lost updates:     {lost_updates}")
# print(f"Elapsed time:     {elapsed:.4f} seconds")

import sys


numbers = [10, 20, 30]
print(f"Initial: {sys.getrefcount(numbers)}")
a = numbers
print(f"After creating a: {sys.getrefcount(numbers)}")
b = numbers
print(f"After creating b: {sys.getrefcount(numbers)}")
del a
print(f"After deleting a: {sys.getrefcount(numbers)}")
del b
print(f"After deleting b: {sys.getrefcount(numbers)}")