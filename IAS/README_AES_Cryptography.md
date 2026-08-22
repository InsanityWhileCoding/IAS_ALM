# AES Cryptography Client-Server

A Python client-server implementation of AES encryption using **PyCryptodome** and **TCP sockets**.

## Project Overview

This project demonstrates secure text-file transfer between a client and a server using the Advanced Encryption Standard (AES).

The system performs two-way encrypted communication:

- **Client → Server:** sends exactly **10 KB** of human-readable text.
- **Server → Client:** sends a different **5 KB** human-readable text file.
- Both sides display the **plaintext** and **AES ciphertext** during the transfer.
- The receiver decrypts the ciphertext and saves the recovered text file.

## Technologies Used

- Python 3
- TCP Sockets
- PyCryptodome
- AES-256
- AES-CBC mode
- PKCS#7 padding

## Project Structure

```text
IAS/
├── aes_cipher.py
├── client.py
├── client_10KB.txt
├── protocol.py
├── server.py
├── server_5KB.txt
├── README.md
└── screenshots/
    ├── server.png
    ├── client.png
    └── transfer.png
```

## File Description

| File | Description |
|---|---|
| `aes_cipher.py` | Contains AES encryption and decryption functions using PyCryptodome |
| `client.py` | Sends the 10 KB file and receives the 5 KB file |
| `server.py` | Receives the 10 KB file and sends the 5 KB file |
| `protocol.py` | Handles TCP message framing and data transmission |
| `client_10KB.txt` | Human-readable 10 KB client file |
| `server_5KB.txt` | Different human-readable 5 KB server file |
| `README.md` | Project documentation |

## Installation

Make sure Python 3 is installed.

Install PyCryptodome:

```bash
python3 -m pip install pycryptodome
```

## How to Run

### 1. Open the project folder

Open the `IAS` folder in VS Code.

### 2. Start the server

Open the first VS Code terminal:

```bash
python3 server.py
```

The server should display:

```text
[SERVER] Listening on 0.0.0.0:5001
```

Keep this terminal running.

### 3. Start the client

Open a second terminal:

```bash
python3 client.py
```

The client will ask:

```text
Press Enter for it, or enter another .txt path:
```

Press **Enter** to use the included `client_10KB.txt`.

You can also provide another `.txt` file, but it must be exactly **10,240 bytes**.

## Communication Flow

### Client → Server

```text
10 KB Plaintext
      |
      v
 AES Encryption
      |
      v
 AES Ciphertext
      |
      v
   TCP Socket
      |
      v
    Server
      |
      v
 AES Decryption
      |
      v
10 KB Plaintext
```

### Server → Client

```text
5 KB Plaintext
      |
      v
 AES Encryption
      |
      v
 AES Ciphertext
      |
      v
   TCP Socket
      |
      v
    Client
      |
      v
 AES Decryption
      |
      v
5 KB Plaintext
```

## AES Implementation

AES-256-CBC is implemented using PyCryptodome.

The encryption process:

1. Generate a random 16-byte Initialization Vector (IV).
2. Create an AES cipher using the secret key and IV.
3. Apply PKCS#7 padding.
4. Encrypt the plaintext.
5. Send the IV together with the ciphertext.

The decryption process:

1. Extract the IV from the received data.
2. Create the AES cipher using the same key and IV.
3. Decrypt the ciphertext.
4. Remove PKCS#7 padding.
5. Recover the original plaintext.

## File Size Requirements

| Transfer | Required Plaintext Size |
|---|---:|
| Client → Server | **10 KB = 10,240 bytes** |
| Server → Client | **5 KB = 5,120 bytes** |

The program checks the plaintext size after decryption to ensure that the assignment requirements are satisfied.

## Output

The client displays:

```text
===== CLIENT -> SERVER =====

Plaintext size: 10240 bytes

--- PLAINTEXT ---
...

--- AES CIPHERTEXT (HEX) ---
...
```

The server decrypts the received ciphertext and displays:

```text
--- DECRYPTED PLAINTEXT ---
...
Plaintext size: 10240 bytes
```

The server then encrypts its 5 KB file and sends it back to the client.

The client decrypts the response and displays:

```text
===== SERVER -> CLIENT =====

--- AES CIPHERTEXT (HEX) ---
...

--- DECRYPTED PLAINTEXT ---
...

Plaintext size: 5120 bytes
```

## Generated Files

After a successful transfer:

```text
received_client_10KB.txt
```

is created by the server, containing the decrypted client file.

The client creates:

```text
received_server_5KB.txt
```

containing the decrypted server file.

## Screenshots

### Server Output

![Server Output](screenshots/server.png)

### Client Output

![Client Output](screenshots/client.png)

### AES File Transfer

![AES File Transfer](screenshots/transfer.png)

## Security Note

This project is intended for educational purposes.

AES-CBC is used because it demonstrates the AES encryption/decryption process required for the assignment. The project uses a fixed demonstration key.

For real-world applications, a securely generated key and an authenticated encryption mode such as **AES-GCM** should be used.

## Conclusion

This project demonstrates how AES encryption can be integrated with TCP client-server programming to securely transfer human-readable text files.

The implementation successfully demonstrates:

- AES encryption
- AES decryption
- Plaintext and ciphertext display
- TCP socket communication
- 10 KB client-to-server transfer
- 5 KB server-to-client transfer
- File verification after decryption
