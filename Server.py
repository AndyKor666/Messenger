import socket
import threading

HOST = '127.0.0.1'
PORT = 4000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
client=[]
lock=threading.Lock()

print("--- SERVER STARTED ---")
def handle_client(conn, addr):
    print(f"Client connected: {addr} :)")
    with lock:
        client.append(conn)
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = data.decode()
            print(f"[{addr}] {message}")
    except:
        pass
    finally:
        print(f"Client disconnected: {addr} :(")
        with lock:
            if conn in client:
                client.remove(conn)
        conn.close()

def accept_clients():
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
threading.Thread(target=accept_clients, daemon=True).start()

while True:
    msg = input("Server broadcast: ")
    if msg.lower() == "exit":
        print("Shutting down server . . .")
        with lock:
            for c in client:
                try:
                    c.send("Server closed".encode())
                    c.close()
                except:
                    pass
            client.clear()
        break
    dead=[]
    with lock:
        for c in client:
            try:
                c.send(msg.encode())
            except:
                dead.append(c)
        for c in dead:
            if c in client:
                client.remove(c)

server.close()
print("Server stopped . . .")