import socket
from pathlib import Path
from aes_cipher import aes_encrypt, aes_decrypt
from protocol import send_frame, recv_frame, show_plain, show_cipher

HOST, PORT = "127.0.0.1", 5001
CLIENT_SIZE, SERVER_SIZE = 10*1024, 5*1024

def make_client_file():
    p = Path("client_10KB.txt")
    if not p.exists():
        s = ("ALM AES Client to Server Demonstration.\n"
             "This is a human-readable text file encrypted with AES-256-CBC "
             "using PyCryptodome and transferred through a TCP socket.\n\n")
        p.write_bytes((s*((CLIENT_SIZE//len(s.encode()))+1)).encode()[:CLIENT_SIZE])
    return p

def main():
    default = make_client_file()
    print(f"Default file: {default.resolve()}")
    choice = input("Press Enter for it, or enter another .txt path: ").strip().strip('"')
    p = default if not choice else Path(choice)
    if not p.is_file() or p.suffix.lower() != ".txt":
        raise ValueError("Please provide an existing .txt file.")
    plain = p.read_bytes()
    if len(plain) != CLIENT_SIZE:
        raise ValueError(f"Client file must be exactly 10 KB (10240 bytes), got {len(plain)} bytes.")

    print("\n===== CLIENT -> SERVER =====")
    print(f"Plaintext size: {len(plain)} bytes")
    print("--- PLAINTEXT ---")
    show_plain(plain)
    enc = aes_encrypt(plain)
    print("--- AES CIPHERTEXT (HEX) ---")
    show_cipher(enc)
    print(f"Ciphertext size: {len(enc)} bytes")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        send_frame(s, enc)
        print("[CLIENT] 10 KB encrypted file sent.")
        server_enc = recv_frame(s)

    server_plain = aes_decrypt(server_enc)
    if len(server_plain) != SERVER_SIZE:
        raise ValueError(f"Server response must be 5 KB, got {len(server_plain)} bytes.")
    Path("received_server_5KB.txt").write_bytes(server_plain)

    print("\n===== SERVER -> CLIENT =====")
    print(f"Ciphertext size: {len(server_enc)} bytes")
    print("--- AES CIPHERTEXT (HEX) ---")
    show_cipher(server_enc)
    print("--- DECRYPTED PLAINTEXT ---")
    show_plain(server_plain)
    print(f"Plaintext size: {len(server_plain)} bytes")
    print("[CLIENT] Saved received_server_5KB.txt")
    print("[CLIENT] Transfer complete.")

if __name__ == "__main__":
    main()
