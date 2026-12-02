#stateful client
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost",5000))

while True:
    message = input("Enter command (Increment/Get/Exit):")
    client.send(message.encode())

    if message == "exit":
        break   

    responce = client.recv(1024).decode()
    print("Server:",responce)
client.close()