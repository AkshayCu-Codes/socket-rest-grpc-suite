# tests/test_socket.py
import socket
import pytest

HOST, PORT = "socket-service", 5001 

def test_connection_establishment():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

def test_message_roundtrip():
    msg = "hello"
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(msg.encode())
        data = s.recv(1024)
    assert data.decode() == msg.upper()

def test_invalid_connection():
    with pytest.raises(ConnectionRefusedError):
        socket.create_connection(("localhost", 9999), timeout=1)
