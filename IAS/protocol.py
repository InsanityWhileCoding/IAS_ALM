import socket, struct

def recv_exact(sock, n):
    data = bytearray()
    while len(data) < n:
        part = sock.recv(min(65536, n-len(data)))
        if not part:
            raise ConnectionError("Connection closed early")
        data.extend(part)
    return bytes(data)

def send_frame(sock, data):
    sock.sendall(struct.pack("!Q", len(data)) + data)

def recv_frame(sock):
    n = struct.unpack("!Q", recv_exact(sock, 8))[0]
    return recv_exact(sock, n)

def show_plain(data):
    print(data.decode("utf-8"))

def show_cipher(data):
    print(data.hex())
