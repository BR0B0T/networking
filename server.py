
import socket
import threading
import os
import time


HOST = "127.0.0.1"
PORT = 5000

SOCKET_TIMEOUT = 1.0


def handle_client(connection, address, stop_event):
    thread_name = threading.current_thread().name
    try:
        with connection:
            connection.settimeout(SOCKET_TIMEOUT)

            print(f"\nConnected client: {address}")
            print(f"Process ID: {os.getpid()}")
            print(f"Thread name: {thread_name}")
            print(f"Native thread ID: {threading.get_native_id()}")
            print(f"Socket FD: {connection.fileno()}")

            while not stop_event.is_set():
                try:
                    data = connection.recv(1024)
                except socket.timeout:
                    continue
                if not data:
                    break
                print(f"[{thread_name}] Received: {data!r}")
                connection.sendall(data)

    except OSError as error:

        print(f"[{thread_name}] Socket error: {error}")

    finally:

        print(f"[{thread_name}] Disconnected")
        print(f"[{thread_name}] Worker terminating")


def main():

    stop_event = threading.Event()
    worker_threads = []

    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as server_socket:

            server_socket.setsockopt(
                socket.SOL_SOCKET,
                socket.SO_REUSEADDR,
                1
            )
            server_socket.bind((HOST, PORT))
            server_socket.listen()

            print(f"Server listening on {HOST}:{PORT}")
            print(f"Process ID: {os.getpid()}")
            print(f"Thread name: {threading.current_thread().name}")
            print(f"Listening socket FD: {server_socket.fileno()}")

            while not stop_event.is_set():

                print("\nWaiting for incoming connection...")
                connection, address = server_socket.accept()
                worker_thread = threading.Thread(
                    target=handle_client,
                    args=(connection, address, stop_event),
                    name=f"Client-{address[1]}",
                    daemon=False
                )
                worker_thread.start()
                worker_threads.append(worker_thread)

                # Remove references to terminated workers
                worker_threads = [
                    stored_thread
                    for stored_thread in worker_threads
                    if stored_thread.is_alive()
                ]

    except KeyboardInterrupt:

        print("\nShutdown requested by user")

    finally:

        shutdown_start = time.perf_counter()
        print("Signalling worker threads...")
        stop_event.set()

        for stored_thread in worker_threads:
            print(f"Waiting for {stored_thread.name}...")
            stored_thread.join()
            print(f"{stored_thread.name} terminated")

        elapsed = time.perf_counter() - shutdown_start
        print("\nAll worker threads terminated")
        print(f"Shutdown duration: {elapsed:.4f} seconds")
        print("Server shutdown complete")


if __name__ == "__main__":

    main()
