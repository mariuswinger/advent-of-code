from pathlib import Path

from cryptography.fernet import Fernet

from cli.utils.file_client import FileClient
from cli.utils.get_env import get_env


def encrypt_bytes(content: bytes) -> bytes:
    """Encrypt byte content to bytes."""
    cryptosystem = _get_cryptosystem()
    return cryptosystem.encrypt(content)


def decrypt_bytes(content: bytes) -> bytes:
    """Decrypt byte content to bytes."""
    cryptosystem = _get_cryptosystem()
    return cryptosystem.decrypt(content)


def encrypt(content: str) -> bytes:
    """Encrypt string content to bytes."""
    return encrypt_bytes(content.encode())


def decrypt(content: bytes) -> str:
    """Decrypt byte content to string."""
    return decrypt_bytes(content).decode()


def encrypt_file(file_path: Path, output_path: Path | None = None) -> Path:
    """Create encrypted copy of a file."""
    if _is_file_encrypted(file_path):
        raise ValueError("file already encrypted")
    file_contents = file_path.read_bytes()
    encrypted_contents = encrypt_bytes(file_contents)

    output_path = output_path if output_path is not None else file_path.with_name(f"{file_path.name}.ENCRYPTED")
    FileClient().write_bytes(file_path=output_path, contents=encrypted_contents)
    return output_path


def decrypt_file(file_path: Path, output_path: Path | None = None) -> Path:
    """Create decrypted copy of a file."""
    if not _is_file_encrypted(file_path):
        raise ValueError("file is not encrypted")

    file_contents = file_path.read_bytes()
    decrypted_contents = decrypt_bytes(file_contents)

    output_path = output_path if output_path is not None else file_path.with_suffix("")
    FileClient().write_bytes(file_path=output_path, contents=decrypted_contents)
    return output_path


def _get_cryptosystem() -> Fernet:
    return Fernet(get_env("ENCRYPTION_KEY").encode())


def _is_file_encrypted(file_path: Path) -> bool:
    suffixes = file_path.suffixes
    if len(suffixes) == 0:
        return False
    return suffixes[-1] == ".ENCRYPTED"
