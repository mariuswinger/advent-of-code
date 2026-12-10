from importlib import import_module
from pathlib import Path

from cli.utils.arguments.day import Day
from cli.utils.context import ContextObject
from utilities.repository.client.file_client import FileClient
from utilities.repository.crypt_file_repository import CryptFileRepository, get_crypt_file_repository
from utilities.solution.solution_abstract import SolutionAbstract


class CommandBase:
    """Base class for AoC CLI commands."""

    _context: ContextObject
    file_client: FileClient
    crypt_file_repository: CryptFileRepository
    _default_input_data_directory_name: str
    _default_input_file_name: str

    def __init__(
        self,
        context: ContextObject,
        file_client: FileClient | None = None,
        crypt_file_repository: CryptFileRepository | None = None,
        default_input_data_directory_name: str = "input_data",
        default_input_file_name: str = "input.txt",
    ) -> None:
        self._context = context
        self.file_client = file_client if file_client else FileClient()
        self.crypt_file_repository = crypt_file_repository if crypt_file_repository else get_crypt_file_repository()
        self._default_input_file_name = default_input_file_name
        self._default_input_data_directory_name = default_input_data_directory_name

    @property
    def year(self) -> int:
        return self._context.year

    def get_solution_dir_path(self, day: Day) -> Path:
        """Return path to the directory for the queried day."""
        return self._context.year_directory.get_solution_dir_path(day)

    def get_solution_input_data_directory_path(self, day: Day) -> Path:
        """Return path to solutions input data."""
        return self.get_solution_dir_path(day=day) / self._default_input_data_directory_name

    def get_input_file_path(self, day: Day, input_file_name: str | None = None) -> Path:
        """Return path to input data."""
        input_file_name = input_file_name if input_file_name else self._default_input_file_name
        return self.get_solution_input_data_directory_path(day) / input_file_name

    def get_solution_class(self, day: Day) -> type[SolutionAbstract]:
        """Return requested solution class."""
        solution_dir_path = self.get_solution_dir_path(day)

        try:
            solution_module = import_module(f"{solution_dir_path.name}.solution")
        except ModuleNotFoundError:
            raise ValueError(f"solution for day {day} does not exist yet") from None
        return solution_module.Solution

    def get_solution_instance(self, day: Day, input_file_name: str | None = None) -> SolutionAbstract:
        """Return requested solution class instance."""
        input_file_path = self.get_input_file_path(day=day, input_file_name=input_file_name)
        if not input_file_path.exists():
            print("no input file found, trying to create from encrypted input file...")
            encrypted_input_file_path = input_file_path.with_name(f"{input_file_path.name}.ENCRYPTED")
            self.crypt_file_repository.decrypt_file(file_path=encrypted_input_file_path)

        solution_class = self.get_solution_class(day)
        return solution_class(input_file_path=input_file_path)
