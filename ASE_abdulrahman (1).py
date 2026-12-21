import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

IV_SIZE = 16 

def get_key(password: str) -> bytes:
    
    return hashlib.sha256(password.encode('utf-8')).digest()

def encrypt_text(plain_text: str, password: str) -> bytes:
    
    key = get_key(password)
    iv = get_random_bytes(IV_SIZE)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    padded_data = pad(plain_text.encode('utf-8'), AES.block_size)
    cipher_text = cipher.encrypt(padded_data)
    
    return iv + cipher_text

def decrypt_text(encrypted_data: bytes, password: str) -> str:
    
    key = get_key(password)
    iv = encrypted_data[:IV_SIZE]
    cipher_text = encrypted_data[IV_SIZE:]
    
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_padded = cipher.decrypt(cipher_text)
    
    try:
        return unpad(decrypted_padded, AES.block_size).decode('utf-8')
    except ValueError:
        raise ValueError("wrong password")