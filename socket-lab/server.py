import socket
import requests
import logging
import threading
import time

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

HOST = "0.0.0.0"
PORT = 5001
REST_DASHBOARD_URL = "http://rest-service:5002/api/socket_message"

def handle_client(conn, addr):
    """Handle individual client connections in a separate thread"""
    logger.info(f"New client connected: {addr}")
    try:
        with conn:
            while True:
                try:
                    data = conn.recv(1024)
                    if not data:
                        logger.info(f"Client {addr} disconnected")
                        break
                    
                    message = data.decode('utf-8')
                    logger.info(f"Received from {addr}: {message}")

                    response = message.upper()
                    conn.sendall(response.encode('utf-8'))
                    logger.info(f"Sent to {addr}: {response}")

                    try:
                        response_rest = requests.post(
                            REST_DASHBOARD_URL, 
                            json={"message": message},
                            timeout=5
                        )
                        if response_rest.status_code == 201:
                            logger.info("Message successfully sent to REST dashboard")
                        else:
                            logger.warning(f"REST dashboard returned status: {response_rest.status_code}")
                    except requests.exceptions.RequestException as e:
                        logger.error(f"Failed to send to REST dashboard: {e}")
                    
                except UnicodeDecodeError as e:
                    logger.error(f"Failed to decode message from {addr}: {e}")
                    conn.sendall(b"ERROR: Invalid message encoding")
                except Exception as e:
                    logger.error(f"Error handling client {addr}: {e}")
                    break
    except Exception as e:
        logger.error(f"Unexpected error with client {addr}: {e}")
    finally:
        logger.info(f"Connection with {addr} closed")

def start_server():
    """Start the socket server with multi-threaded client handling"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:

            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((HOST, PORT))
            server_socket.listen(5) 
            logger.info(f"Socket server listening on {HOST}:{PORT}")
            
            while True:
                try:
                    conn, addr = server_socket.accept()
    
                    client_thread = threading.Thread(
                        target=handle_client, 
                        args=(conn, addr),
                        daemon=True
                    )
                    client_thread.start()
                except Exception as e:
                    logger.error(f"Error accepting connection: {e}")
                    time.sleep(1)  
                    
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
        raise

if __name__ == "__main__":
    start_server()
