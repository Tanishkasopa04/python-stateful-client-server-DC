#stateful server
import socket

with socket.socket() as server:
    server.bind(("localhost", 5000))
    server.listen(1)
    print("Stateful server is running...")
    print("Waiting for client...")

    conn, address = server.accept()
    with conn:
        print("Client connected:", address)
        counter = 0

        while data := conn.recv(1024).decode():
            if data == "exit":
                break
            if data == "increment":
                counter += 1
            if data in ("increment", "get"):
                conn.send(f"counter = {counter}".encode())