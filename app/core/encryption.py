from cryptography.fernet import Fernet

# Generate once and keep this key safe
SECRET_KEY = Fernet.generate_key()

cipher = Fernet(SECRET_KEY)


def encrypt_data(data: str) -> str:
    return cipher.encrypt(data.encode()).decode()


def decrypt_data(data: str) -> str:
    return cipher.decrypt(data.encode()).decode()