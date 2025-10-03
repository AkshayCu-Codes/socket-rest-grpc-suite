import socket
import sys
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

HOST = "localhost" 
PORT = 5001

def send_message(message):
    """Send a single message to the socket server"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(10)  
            s.connect((HOST, PORT))
            logger.info(f"Connected to {HOST}:{PORT}")
            
            s.sendall(message.encode('utf-8'))
            logger.info(f"Sent: {message}")
            
            data = s.recv(1024)
            response = data.decode('utf-8')
            logger.info(f"Received: {response}")
            print(f"Server response: {response}")
            
    except socket.timeout:
        logger.error("Connection timed out")
        print("Error: Connection timed out")
    except ConnectionRefusedError:
        logger.error(f"Could not connect to {HOST}:{PORT}")
        print(f"Error: Could not connect to server at {HOST}:{PORT}")
    except Exception as e:
        logger.error(f"Error sending message: {e}")
        print(f"Error: {e}")

def interactive_client():
    """Run an interactive client session"""
    print(f"Socket Client - Connecting to {HOST}:{PORT}")
    print("Enter messages to send (type 'quit' to exit):")
    
    while True:
        try:
            message = input("> ").strip()
            if message.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            elif message:
                send_message(message)
            else:
                print("Please enter a message or 'quit' to exit")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break

def send_test_messages():
    """Send a series of test messages"""
    test_messages = [
        "hello world",
        "testing socket communication",
    ]
    
    print("Sending test messages...")
    for i, message in enumerate(test_messages, 1):
        print(f"\nTest {i}/{len(test_messages)}:")
        send_message(message)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            send_test_messages()
        elif sys.argv[1] == "--interactive":
            interactive_client()
        else:
            message = " ".join(sys.argv[1:])
            send_message(message)
    else:
        send_message("hello world")
