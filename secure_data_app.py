import os
import base64
import hashlib
from getpass import getpass

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


USERS = {
    "admin": {"password": "admin123", "role": "admin"},
    "user": {"password": "user123", "role": "user"}
}


def login():
    print("=== Secure Data Transmission App ===")
    username = input("Username: ")
    password = getpass("Password: ")

    if username in USERS and USERS[username]["password"] == password:
        print(f"\nLogin successful. Role: {USERS[username]['role']}")
        return username, USERS[username]["role"]
    else:
        print("\nInvalid login.")
        return None, None


def sha256_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()


def encrypt_message(message, key, nonce):
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, message.encode(), None)
    return ciphertext


def decrypt_message(ciphertext, key, nonce):
    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
    return plaintext.decode()


def generate_rsa_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()
    return private_key, public_key


def sign_message(private_key, message):
    signature = private_key.sign(
        message.encode(),
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    return signature


def verify_signature(public_key, message, signature):
    try:
        public_key.verify(
            signature,
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except Exception:
        return False


def main():
    username, role = login()
    if not username:
        return

    print("\nEnter a message to protect.")
    original_message = input("Message: ")

    # Hash the original message
    original_hash = sha256_hash(original_message)
    print("\nSHA-256 hash of original message:")
    print(original_hash)


    if role != "admin":
        print("\nAccess limited. Only admin can encrypt, decrypt, and sign data.")
        print("You successfully logged in and hashed the message.")
        return

    # Generate random AES key and nonce
    key = AESGCM.generate_key(bit_length=128)
    nonce = os.urandom(12)

    print("\nGenerated AES key (base64):")
    print(base64.b64encode(key).decode())

    print("\nGenerated nonce (base64):")
    print(base64.b64encode(nonce).decode())

    # Encrypt
    ciphertext = encrypt_message(original_message, key, nonce)
    print("\nEncrypted message (base64):")
    print(base64.b64encode(ciphertext).decode())

    # Decrypt
    decrypted_message = decrypt_message(ciphertext, key, nonce)
    print("\nDecrypted message:")
    print(decrypted_message)

    # Verify integrity
    decrypted_hash = sha256_hash(decrypted_message)
    print("\nSHA-256 hash of decrypted message:")
    print(decrypted_hash)

    if original_hash == decrypted_hash:
        print("\nIntegrity check: PASSED")
    else:
        print("\nIntegrity check: FAILED")

    
    private_key, public_key = generate_rsa_keys()
    signature = sign_message(private_key, original_message)

    print("\nDigital signature (base64):")
    print(base64.b64encode(signature).decode())

    verified = verify_signature(public_key, original_message, signature)

    if verified:
        print("\nDigital signature verification: PASSED")
    else:
        print("\nDigital signature verification: FAILED")


if __name__ == "__main__":
    main()