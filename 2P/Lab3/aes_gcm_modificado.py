from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = AESGCM.generate_key(bit_length=256)
aesgcm = AESGCM(key)
nonce = os.urandom(12)

mensaje = "Seguridad informática con AES-256"
datos = mensaje.encode("utf-8")

ciphertext = aesgcm.encrypt(nonce, datos, None)

print("MENSAJE ORIGINAL:", mensaje)
print("CIFRADO ORIGINAL:", ciphertext.hex())

# Manipulación del ciphertext
ciphertext = bytearray(ciphertext)
ciphertext[0] ^= 1
ciphertext = bytes(ciphertext)

print("CIFRADO MODIFICADO:", ciphertext.hex())

try:
    texto_descifrado = aesgcm.decrypt(nonce, ciphertext, None)
    print("DESCIFRADO:", texto_descifrado.decode("utf-8"))
except Exception as e:
    print("ERROR AL DESCIFRAR: el ciphertext fue modificado o no es auténtico.")