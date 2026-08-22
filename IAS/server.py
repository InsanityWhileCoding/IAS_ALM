import socket
from pathlib import Path
from aes_cipher import aes_encrypt, aes_decrypt
from protocol import send_frame, recv_frame, show_plain, show_cipher

HOST, PORT = "0.0.0.0", 5001
CLIENT_SIZE, SERVER_SIZE = 10*1024, 5*1024

def make_server_file():
    p = Path("server_5KB.txt")
    if not p.exists():
        s = ("ALM AES Server to Client Demonstration.\n"
             "This is a different human-readable text file encrypted with "
             "AES-256-CBC using PyCryptodome and sent through TCP.\n\n")
        p.write_bytes((s*((SERVER_SIZE//len(s.encode()))+1)).encode()[:SERVER_SIZE])
    data = p.read_bytes()
    if len(data) != SERVER_SIZE:
        raise ValueError(f"server_5KB.txt must be exactly 5120 bytes, got {len(data)}")
    return data

def main():
    server_plain = make_server_file()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, PORT))
        srv.listen(1)
        print(f"[SERVER] Listening on {HOST}:{PORT}")
        conn, addr = srv.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")
            client_enc = recv_frame(conn)

            print("\n===== CLIENT -> SERVER =====")
            print(f"Ciphertext size: {len(client_enc)} bytes")
            print("--- AES CIPHERTEXT (HEX) ---")
            show_cipher(client_enc)
            client_plain = aes_decrypt(client_enc)
            if len(client_plain) != CLIENT_SIZE:
                raise ValueError(f"Client plaintext must be 10 KB, got {len(client_plain)} bytes.")
            print("--- DECRYPTED PLAINTEXT ---")
            show_plain(client_plain)
            print(f"Plaintext size: {len(client_plain)} bytes")
            Path("received_client_10KB.txt").write_bytes(client_plain)
            print("[SERVER] Saved received_client_10KB.txt")

            print("\n===== SERVER -> CLIENT =====")
            print(f"Plaintext size: {len(server_plain)} bytes")
            print("--- PLAINTEXT ---")
            show_plain(server_plain)
            server_enc = aes_encrypt(server_plain)
            print("--- AES CIPHERTEXT (HEX) ---")
            show_cipher(server_enc)
            print(f"Ciphertext size: {len(server_enc)} bytes")
            send_frame(conn, server_enc)
            print("[SERVER] 5 KB encrypted file sent.")
        print("[SERVER] Transfer complete.")

if __name__ == "__main__":
    main()
