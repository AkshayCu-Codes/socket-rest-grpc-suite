import socket
import time
import sys

services = [
    ("socket-service", 5001),
    ("rest-service", 5002),
    ("grpc-service", 5003),
]

def wait_for_service(host, port, timeout=30):
    start = time.time()
    while True:
        try:
            with socket.create_connection((host, port), timeout=2):
                print(f"{host}:{port} is up!")
                return
        except (ConnectionRefusedError, socket.timeout):
            if time.time() - start > timeout:
                print(f"Timeout waiting for {host}:{port}")
                sys.exit(1)
            time.sleep(1)

if __name__ == "__main__":
    for host, port in services:
        wait_for_service(host, port)
    print("All services are up!")
