import socket

HOST = "127.0.0.1"
PORT = 9000

sniffer = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sniffer.bind((HOST, PORT + 1))
sniffer.listen(1)

print("[INTERCEPTOR] Listening...")

conn, _ = sniffer.accept()
data = conn.recv(4096).decode()

with open("data/intercepted.txt", "w", encoding="utf-8") as f:
    f.write(data)

print("[INTERCEPTOR] Intercepted ciphertext saved.")
conn.close()
sniffer.close()
