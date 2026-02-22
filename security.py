from cryptography.fernet import Fernet

# Generate key only once and keep it safe
key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt_password(password):
    return cipher.encrypt(password.encode())

def decrypt_password(encrypted_password):
    return cipher.decrypt(encrypted_password).decode()