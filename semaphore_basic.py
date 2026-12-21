
import threading


semaphore = threading.Semaphore(3)
print(semaphore)

semaphore.acquire()
print(semaphore)

semaphore.acquire()
print(semaphore)

semaphore.acquire()
print(semaphore)

semaphore.release()
print(semaphore)
