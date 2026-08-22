from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

AES_KEY = b"ALM_AES_2026_PROJECT_KEY_32BYTE!"  # 32 bytes = AES-256

def aes_encrypt(data: bytes) -> bytes:
    iv = get_random_bytes(16)
    cipher = AES.new(AES_KEY, AES.MODE_CBC, iv)
    return iv + cipher.encrypt(pad(data, 16))

def aes_decrypt(data: bytes) -> bytes:
    if len(data) < 32:
        raise ValueError("Invalid AES ciphertext")
    iv, ciphertext = data[:16], data[16:]
    cipher = AES.new(AES_KEY, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ciphertext), 16)
