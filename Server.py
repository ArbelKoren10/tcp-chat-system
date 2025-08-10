import socket
import select

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 8080))  
server.listen(5)

inputs = [server]
clients = {}  
client_names = {}  

print("Server is running...")

def handle_client_registration(client):
    client.send("Enter your username: ".encode())
    username = client.recv(1024).decode().strip()
    if username in client_names:
        client.send("Username already taken. Disconnecting...\n".encode())
        client.close()
        return None
    clients[client] = username
    client_names[username] = client
    
    
    if len(client_names) > 1:  
        existing_users = ", ".join(client_names.keys())
        client.send(f"Users currently online: {existing_users}\n".encode())
    else:
        client.send("You are the first user online.\n".encode())
    
    
    notify_all(f"User '{username}' has joined the chat.\n", exclude=[client])
    return username

def notify_all(message, exclude=[]):
    for client in clients.keys():
        if client not in exclude:
            try:
                client.send(message.encode())
            except:
                pass

def handle_private_message(sender_socket, sender_name, target_name, message):
    if target_name in client_names:
        target_socket = client_names[target_name]
        try:
            target_socket.send(f"[Private from {sender_name}]: {message}\n".encode())
        except:
            sender_socket.send(f"Error: Could not send message to {target_name}.\n".encode())
    else:
        sender_socket.send(f"Error: User '{target_name}' not found.\n".encode())

def remove_client(client):
    username = clients.pop(client, None)
    if username:
        del client_names[username]
        notify_all(f"User '{username}' has left the chat.\n", exclude=[])
    client.close()
    print(f"Client {username} disconnected.")

while True:
    readables, _, _ = select.select(inputs, [], [])
    for sock in readables:
        if sock is server:
            client, addr = server.accept()
            inputs.append(client)
            print(f"New connection from {addr}")
            username = handle_client_registration(client)
            if username is None:
                inputs.remove(client)
            else:
                print(f"User '{username}' connected.")
        else:
            try:
                data = sock.recv(1024).decode().strip()
                if not data:
                    raise ConnectionResetError()
                username = clients[sock]
                if data.startswith("@"):
                    target_name, _, message = data[1:].partition(" ")
                    handle_private_message(sock, username, target_name, message)
                else:
                    sock.send("Error: Invalid command. Use @<username> <message> to send a private message.\n".encode())
            except (ConnectionResetError, BrokenPipeError):
                print(f"Connection lost from {clients.get(sock, 'Unknown')}")
                inputs.remove(sock)
                remove_client(sock)
