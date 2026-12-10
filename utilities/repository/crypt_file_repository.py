from pathlib import Path

from cryptography.fernet import Fernet

from utilities.get_env import get_env
from utilities.repository.client.file_client import FileClient


class CryptFileRepository:
    _cryptosystem: Fernet
    _file_client: FileClient

    def __init__(self, cryptosystem: Fernet, file_client: FileClient) -> None:
        self._cryptosystem = cryptosystem
        self._file_client = file_client

    def encrypt_bytes(self, content: bytes) -> bytes:
        """Encrypt byte content to bytes."""
        return self._cryptosystem.encrypt(content)

    def decrypt_bytes(self, content: bytes) -> bytes:
        """Decrypt byte content to bytes."""
        return self._cryptosystem.decrypt(content)

    def encrypt(self, content: str) -> bytes:
        """Encrypt string content to bytes."""
        return self.encrypt_bytes(content.encode())

    def decrypt(self, content: bytes) -> str:
        """Decrypt byte content to string."""
        return self.decrypt_bytes(content).decode()

    def encrypt_file(self, file_path: Path, output_path: Path | None = None) -> Path:
        """Create encrypted copy of a file."""
        if self._is_file_encrypted(file_path):
            raise ValueError("file already encrypted")
        file_contents = file_path.read_bytes()
        encrypted_contents = self.encrypt_bytes(file_contents)

        output_path = output_path if output_path is not None else file_path.with_name(f"{file_path.name}.ENCRYPTED")
        self._file_client.write_bytes(file_path=output_path, contents=encrypted_contents)
        return output_path

    def decrypt_file(self, file_path: Path, output_path: Path | None = None) -> Path:
        """Create decrypted copy of a file."""
        if not self._is_file_encrypted(file_path):
            raise ValueError("file is not encrypted")

        file_contents = file_path.read_bytes()
        decrypted_contents = self.decrypt_bytes(file_contents)

        output_path = output_path if output_path is not None else file_path.with_suffix("")
        self._file_client.write_bytes(file_path=output_path, contents=decrypted_contents)
        return output_path

    @staticmethod
    def _is_file_encrypted(file_path: Path) -> bool:
        suffixes = file_path.suffixes
        if len(suffixes) == 0:
            return False
        return suffixes[-1] == ".ENCRYPTED"


def get_crypt_file_repository(
    cryptosystem: Fernet | None = None,
    file_client: FileClient | None = None,
) -> CryptFileRepository:
    cryptosystem = cryptosystem if cryptosystem else Fernet(get_env("ENCRYPTION_KEY").encode())
    file_client = file_client if file_client is not None else FileClient()
    return CryptFileRepository(cryptosystem=cryptosystem, file_client=file_client)
