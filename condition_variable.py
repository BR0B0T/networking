import threading
import time

condition = threading.Condition()


# def worker():
#     print("[Worker] Starting")
#     with condition:
#         print("[Worker] Lock acquired")
#         print("[Worker] Waiting for notification")
#         condition.wait()
#         print("[Worker] Notification received")
#         print("[Worker] Lock reacquired")
#     print("[Worker] Finished")


# worker_thread = threading.Thread(
#     target=worker,
#     name="Worker"
# )

# worker_thread.start()

# time.sleep(3)

# with condition:
#     print("[Main] Lock acquired")
#     print("[Main] Sending notification")
#     condition.notify()

# print("[Main] Lock released")

# worker_thread.join()

# print("[Main] Finished")


##################################################
##################################################
##################################################


worker_ready = threading.Event()


def worker():
    with condition:
        worker_ready.set()
        print("[Worker] Waiting")
        start = time.perf_counter()
        condition.wait()
        elapsed = time.perf_counter() - start
        print(f"[Worker] Wait completed after {elapsed:.4f}s")


worker_thread = threading.Thread(target=worker)

worker_thread.start()
worker_ready.wait()
time.sleep(2)

with condition:
    print("[Main] Sending notification")
    condition.notify()
    print("[Main] Holding lock for another 3 seconds")
    time.sleep(3)

print("[Main] Lock released")

worker_thread.join()