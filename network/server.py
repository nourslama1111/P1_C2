import socket

HOST = "127.0.0.1"
PORT = 9000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("[SERVER] Waiting for connection...")
conn, addr = server.accept()
print(f"[SERVER] Connected by {addr}")

data = conn.recv(4096).decode()
print("[SERVER] Received (ciphertext):")
print(data)

conn.close()
server.close()
