import shutil
from dataclasses import dataclass
from pathlib import Path


@dataclass
class FileClient:
    def read_bytes(self, file_path: Path) -> bytes:
        """Read bytes from file."""
        self._validate_path_is_file(file_path)
        if not file_path.exists():
            raise ValueError("could not find file")
        return file_path.read_bytes()

    def read(self, file_path: Path, encoding: str = "utf-8") -> str:
        """Read from file into string."""
        return self.read_bytes(file_path).decode(encoding=encoding)

    def read_lines(self, file_path: Path, encoding: str = "utf-8", newline: str = "\n") -> list[str]:
        """Read from file into list of strings."""
        contents = self.read(file_path=file_path, encoding=encoding).strip("\r\n")
        return contents.split(newline)

    def create_from_bytes(self, file_path: Path, contents: bytes) -> None:
        """Create new file from byte contents."""
        self._validate_path_is_file(file_path)
        if file_path.exists():
            raise ValueError("cannot overwrite existing file")
        with file_path.open(mode="wb") as file:
            file.write(contents)

    def create(self, file_path: Path, contents: str, encoding: str = "utf-8") -> None:
        """Create new file from str contents."""
        return self.create_from_bytes(file_path=file_path, contents=contents.encode(encoding=encoding))

    def write_bytes(self, file_path: Path, contents: bytes) -> None:
        """Write byte contents to file."""
        self._validate_path_is_file(file_path)
        with file_path.open(mode="wb+") as file:
            file.write(contents)

    def write(self, file_path: Path, contents: str, encoding: str = "utf-8") -> None:
        """Write string content to file."""
        self.write_bytes(file_path=file_path, contents=contents.encode(encoding=encoding))

    def write_lines(
        self,
        file_path: Path,
        contents: list[str],
        encoding: str = "utf-8",
        newline: str = "\n",
    ) -> None:
        """Write list of strings to file.

        Does not expect each item in list to have newline.
        """
        self.write(file_path=file_path, contents=newline.join(contents), encoding=encoding)

    def copy(self, source: Path, destination: Path, follow_symlinks: bool = True) -> None:
        """Copies file from source to destination."""
        shutil.copy(src=source, dst=destination, follow_symlinks=follow_symlinks)

    @staticmethod
    def _validate_path_is_file(file_path: Path) -> None:
        if len(file_path.suffixes) == 0:
            raise ValueError("file_path must have a suffix")
