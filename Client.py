import socket
import time
import threading
import tkinter as tk
import queue

HOST = '127.0.0.1'
PORT = 4000

class Client:
    def __init__(self, root):
        self.root = root
        self.root.title("Client")
        self.chat = tk.Text(root, state='disabled', width=36, height=20)
        self.chat.pack(padx=10, pady=5)
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(side=tk.LEFT, padx=13, pady=5)
        self.send_btn = tk.Button(root, text="SEND", command=self.add_to_queue)
        self.send_btn.pack(side=tk.LEFT)
        self.log("Starting client . . .")
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.message_queue = queue.Queue()
        self.connected = False

        threading.Thread(target=self.receive_loop, daemon=True).start()
        threading.Thread(target=self.send_loop, daemon=True).start()

    def log(self, msg):
        self.chat.config(state='normal')
        self.chat.insert(tk.END, msg + "\n")
        self.chat.config(state='disabled')
        self.chat.see(tk.END)

    def receive_loop(self):
        while True:
            try:
                self.root.after(0, self.log, "Connecting to server...")
                self.client.connect((HOST, PORT))
                self.connected = True
                break
            except:
                self.root.after(0, self.log, "Server not ready...")
                time.sleep(1)
        self.root.after(0, self.log, "--- CONNECTED ---")
        try:
            while True:
                data = self.client.recv(1024)
                if not data:
                    break
                message = data.decode()
                self.root.after(0, self.log, "Server: " + message)
        except:
            pass
        self.client.close()
        self.root.after(0, self.log, "Disconnected . . .")

    def add_to_queue(self):
        message = self.entry.get()
        if message:
            self.message_queue.put(message)
            self.entry.delete(0, tk.END)

    def send_loop(self):
        while True:
            message = self.message_queue.get()
            if message.lower() == "exit":
                self.root.after(0, self.log, "Exiting . . .")
                try:
                    self.client.send("Client exited".encode())
                except:
                    pass
                self.client.close()
                self.root.quit()
                break
            if not self.connected:
                self.root.after(0, self.log, "Not connected yet :(")
                continue
            try:
                self.client.send(message.encode())
                self.root.after(0, self.log, "You: " + message)
            except:
                self.root.after(0, self.log, "Send failed :(")

root = tk.Tk()
app = Client(root)
root.mainloop()