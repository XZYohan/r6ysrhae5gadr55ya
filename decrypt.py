# decrypt.py
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

class AESUtils:
    def __init__(self):
        self.key = b'Yg&tc%DEuh6%Zc^8'
        self.iv = b'6oyZDr22E3ychjM%'

    def decrypt_aes_cbc(self, hex_data: str) -> bytes:
        """
        Decrypt hex-encoded AES-CBC data and return raw bytes.
        """
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        decrypted = cipher.decrypt(bytes.fromhex(hex_data))
        return unpad(decrypted, AES.block_size)

    def encrypt_aes_cbc(self, raw_data: bytes) -> bytes:
        """
        Encrypt raw bytes with AES-CBC and return raw bytes.
        """
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        encrypted = cipher.encrypt(pad(raw_data, AES.block_size))
        return encrypted
