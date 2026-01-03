import socket
from crypto.caesar import encrypt

HOST = "127.0.0.1"
PORT = 9000

message = "this message is secret and must be protected"
key = 7

ciphertext = encrypt(message, key)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
client.sendall(ciphertext.encode())
client.close()

print("[CLIENT] Ciphertext sent:")
print(ciphertext)
