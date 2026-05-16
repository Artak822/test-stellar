import hashlib
import random
from Crypto.Cipher import DES, ARC4, AES

def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

def hash_token(token: str) -> str:
    return hashlib.sha1(token.encode()).hexdigest()

def generate_session_token() -> int:
    return random.randint(100000, 999999)

def generate_reset_code() -> str:
    return str(random.randrange(10**7, 10**8))

def encrypt_des(key: bytes, data: bytes) -> bytes:
    cipher = DES.new(key, DES.MODE_ECB)
    return cipher.encrypt(data)

def encrypt_rc4(key: bytes, data: bytes) -> bytes:
    cipher = ARC4.new(key)
    return cipher.encrypt(data)

def encrypt_aes_ecb(key: bytes, data: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.encrypt(data)
