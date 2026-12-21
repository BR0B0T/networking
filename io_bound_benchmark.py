# # import threading
# # import time


# # NUM_TASKS = 4
# # WAIT_TIME = 2


# # def io_task():
# #     thread_name = threading.current_thread().name
# #     print(f"[{thread_name}] Started")
# #     time.sleep(WAIT_TIME)
# #     print(f"[{thread_name}] Finished")


# # # Sequential execution

# # print("\n--- Sequential execution ---")
# # start = time.perf_counter()

# # for _ in range(NUM_TASKS):
# #     io_task()

# # sequential_time = time.perf_counter() - start


# # ############### Multithreaded execution ###############

# # print("\n--- Multithreaded execution ---")

# # worker_threads = []
# # start = time.perf_counter()

# # for i in range(NUM_TASKS):
# #     worker_thread = threading.Thread(
# #         target=io_task,
# #         name=f"Worker-{i + 1}"
# #     )
# #     worker_threads.append(worker_thread)
# #     worker_thread.start()


# # for stored_thread in worker_threads:
# #     stored_thread.join()


# # threaded_time = time.perf_counter() - start


# # ###############  Results ###############

# # print("\n--- Results ---")

# # print(f"Sequential:    {sequential_time:.4f} seconds")
# # print(f"Multithreaded: {threaded_time:.4f} seconds")

# # print(f"Speedup:       {sequential_time / threaded_time:.2f}x")



# #############################################


# import threading
# import time


# NUM_TASKS = 4
# NUM_ITERATIONS = 10_000_000


# def cpu_task():
#     result = 0
#     for i in range(NUM_ITERATIONS):
#         result += i * i
#     return result


# # Sequential execution

# start = time.perf_counter()
# for _ in range(NUM_TASKS):
#     cpu_task()

# sequential_time = time.perf_counter() - start



# # Multithreaded execution

# worker_threads = []
# start = time.perf_counter()

# for i in range(NUM_TASKS):
#     worker_thread = threading.Thread(
#         target=cpu_task,
#         name=f"Worker-{i + 1}"
#     )
#     worker_threads.append(worker_thread)
#     worker_thread.start()


# for stored_thread in worker_threads:
#     stored_thread.join()

# threaded_time = time.perf_counter() - start


# # Results

# print("\n--- Results ---")
# print(f"Sequential:    {sequential_time:.4f} seconds")
# print(f"Multithreaded: {threaded_time:.4f} seconds")
# print(f"Speedup:       {sequential_time / threaded_time:.2f}x")

# import sys

# interval = sys.getswitchinterval()

# print(f"Switch interval: {interval} seconds")
# print(f"Switch interval: {interval * 1000} milliseconds")

# import sys
# import platform

# print(f"Executable: {sys.executable}")
# print(f"Architecture: {platform.machine()}")
# print(f"Python version: {platform.python_version()}")
# print(f"Compiler: {platform.python_compiler()}")
# print(f"Switch interval: {sys.getswitchinterval()}")


import threading

lock = threading.Lock()
print(f"Initial state: {lock.locked()}")

lock.acquire()
print(f"After acquire: {lock.locked()}")

lock.release()
print(f"After release: {lock.locked()}")
