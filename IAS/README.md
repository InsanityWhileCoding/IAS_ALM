# ALM AES Client-Server — macOS

## Requirements
Python 3 and PyCryptodome.

Install:
```bash
python3 -m pip install pycryptodome
```

## Files
- `client.py` — sends exactly 10 KB text and receives 5 KB text.
- `server.py` — receives 10 KB and sends a different 5 KB text.
- `aes_cipher.py` — AES-256-CBC using PyCryptodome.
- `protocol.py` — TCP framing.
- `client_10KB.txt` — exact 10 KB sample.
- `server_5KB.txt` — exact 5 KB sample.

## Run on macOS

Terminal 1:
```bash
cd ~/Downloads/ALM-AES-Cryptography-macOS
python3 server.py
```

Terminal 2:
```bash
cd ~/Downloads/ALM-AES-Cryptography-macOS
python3 client.py
```

The client may use the included 10 KB file or another `.txt` file that is exactly 10,240 bytes.

The program displays plaintext and ciphertext. AES ciphertext is displayed as hexadecimal because ciphertext is binary.

AES uses CBC mode with PKCS#7 padding. The IV is randomly generated for every transfer and is included at the beginning of the encrypted message. The demo key is hard-coded for the academic project; production systems should use secure key management and authenticated encryption such as AES-GCM.
