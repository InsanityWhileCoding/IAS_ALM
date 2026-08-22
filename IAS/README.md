# AES Cryptography Client-Server

A simple Python client-server application that uses **AES encryption with PyCryptodome** and TCP sockets to securely transfer text files.

## Features

* AES-256 encryption and decryption
* TCP client-server communication
* Client → Server: **10 KB text file**
* Server → Client: **5 KB text file**
* Displays plaintext and ciphertext
* Uses PyCryptodome

## Run

Install PyCryptodome:

```bash
python3 -m pip install pycryptodome
```

Start the server:

```bash
python3 server.py
```

Open another terminal and run:

```bash
python3 client.py
```

Press **Enter** to use the default 10 KB text file.

## Output

The program displays:

```text
Plaintext
    ↓
AES Encryption
    ↓
Ciphertext
    ↓
TCP Transfer
    ↓
AES Decryption
    ↓
Plaintext
```

## Files

```text
aes_cipher.py   - AES encryption/decryption
client.py       - Client program
server.py       - Server program
protocol.py     - TCP communication
client_10KB.txt - 10 KB client file
server_5KB.txt  - 5 KB server file
```
