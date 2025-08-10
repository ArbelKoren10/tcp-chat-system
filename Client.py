import socket
import threading

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("127.0.0.1", 8080))  

def send_messages():
    while True:
        try:
            message = input()
            s.send(message.encode())
        except:
            print("Disconnected from server.")
            break

def receive_messages():
    while True:
        try:
            response = s.recv(1024).decode()
            print(response)
        except:
            print("Disconnected from server.")
            break

threading.Thread(target=send_messages, daemon=True).start()
receive_messages()
