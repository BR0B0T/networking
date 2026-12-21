import threading

lock = threading.Lock()


def worker(lock):
    print(f"Worker sees locked: {lock.locked()}")
    lock.release()
    print("Worker released the lock")


lock.acquire()

print("Main thread acquired the lock")

worker_thread = threading.Thread(
    target=worker,
    args=(lock,),
    name="Worker-1"
)
worker_thread.start()
worker_thread.join()

print(f"Final state: {lock.locked()}")