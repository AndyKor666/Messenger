import socket
import time
import threading
import tkinter as tk

HOST = '127.0.0.1'
PORT = 4000

class Client:
    def __init__(self, root):
        self.root = root
        self.root.title("Client Receiver")
        self.chat = tk.Text(root, state='disabled', width=60, height=20)
        self.chat.pack(padx=10, pady=10)
        self.log("Starting client...")
        threading.Thread(target=self.network_loop, daemon=True).start()

    def log(self, msg):
        self.chat.config(state='normal')
        self.chat.insert(tk.END, msg + "\n")
        self.chat.config(state='disabled')
        self.chat.see(tk.END)

    def network_loop(self):
        while True:
            try:
                self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                self.root.after(0, self.log, "Connecting to server . . .")
                self.client.connect((HOST, PORT))
                break
            except:
                self.root.after(0, self.log, "Server is not ready :(")
                time.sleep(1)

        self.root.after(0, self.log, "--- CONNECTED ---")
        self.root.after(0, self.log, "Waiting for messages . . .\n")
        try:
            while True:
                data = self.client.recv(1024)
                if not data:
                    break
                msg = data.decode()
                self.root.after(0, self.log, "Server: " + msg)
        except:
            pass
        self.client.close()
        self.root.after(0, self.log, "Disconnected from server.")

root = tk.Tk()
app = Client(root)
root.mainloop()
