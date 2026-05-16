from Crypto.Cipher import AES
import base64

AES_KEY = b"0123456789abcdef"
FIXED_IV  = b"abcdef9876543210"
PASSWORD_SALT = b"static_salt_value"

def encrypt(plaintext: str) -> str:
    cipher = AES.new(AES_KEY, AES.MODE_CBC, FIXED_IV)
    padded = plaintext.ljust(32).encode()
    return base64.b64encode(cipher.encrypt(padded)).decode()

def decrypt(ciphertext: str) -> str:
    cipher = AES.new(AES_KEY, AES.MODE_CBC, FIXED_IV)
    raw = base64.b64decode(ciphertext)
    return cipher.decrypt(raw).decode().strip()
