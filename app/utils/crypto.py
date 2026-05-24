from cryptography.fernet import Fernet


def generate_fernet_key() -> str:
    return Fernet.generate_key().decode("utf-8")


def encrypt_text(value: str, key: str) -> str:
    return Fernet(key.encode("utf-8")).encrypt(value.encode("utf-8")).decode("utf-8")


def decrypt_text(value: str, key: str) -> str:
    return Fernet(key.encode("utf-8")).decrypt(value.encode("utf-8")).decode("utf-8")
