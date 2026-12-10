from pathlib import Path
from shutil import rmtree
from string import Template

import requests
from requests.models import Response
from rich import print

from cli.utils.arguments.day import Day
from cli.utils.command_base import CommandBase
from cli.utils.context import ContextObject


class InitCommand(CommandBase):
    day: Day

    def __init__(
        self,
        context: ContextObject,
        day: Day,
    ):
        super().__init__(context=context)
        self.day = day

    @property
    def solution_dir_path(self) -> Path:
        """Return path to solutions."""
        return self.get_solution_dir_path(self.day)

    @property
    def solution_input_data_directory_path(self) -> Path:
        """Return path to solutions."""
        return self.get_solution_input_data_directory_path(self.day)

    def run(self) -> None:
        """Initialize new directory for solving the queried day."""
        print(f"initializing AoC-{self.year}, day {self.day} ...")
        self._render_template()

        print(f"downloading input data for AoC-{self.year} day {self.day} ...")
        response = self._post_request()
        if response.status_code != 200:
            raise ValueError(f"unexpected response code: {response.status_code}")

        print(f"writing input data to '{self.solution_input_data_directory_path}' ...")
        self._store_encrypted_input_data(response.text)

    def _render_template(self) -> None:
        """Render template files to new directory."""
        try:
            self.solution_input_data_directory_path.mkdir(parents=True)
        except FileExistsError:
            raise ValueError(f"'{self.solution_dir_path}' already exists, refusing to overwrite") from None

        substitutions: dict[str, int | str] = {
            "year": self.year,
            "day": self.day,
            "day_module": self.solution_dir_path.name,
        }
        try:
            for template_file_path in self._context.day_template_directory.rglob("*.tmpl"):
                self._render_template_file(template_file_path=template_file_path, substitutions=substitutions)
        except Exception:
            rmtree(self.solution_dir_path)
            raise

    def _render_template_file(self, template_file_path: Path, substitutions: dict[str, int | str]) -> None:
        """Render single template file."""
        template_contents = self.file_client.read(file_path=template_file_path)
        rendered_contents = Template(template_contents).substitute(substitutions)
        destination_file_name = template_file_path.relative_to(self._context.day_template_directory).with_suffix("")
        destination_file_path = self.solution_dir_path / destination_file_name
        destination_file_path.parent.mkdir(parents=True, exist_ok=True)
        self.file_client.create(file_path=destination_file_path, contents=rendered_contents)

    def _post_request(self) -> Response:
        """Post request for getting input data."""
        url = f"https://adventofcode.com/{self.year}/day/{self.day}/input"
        return requests.get(url, cookies={"session": self._context.session_token})

    def _store_encrypted_input_data(self, input_data: str) -> None:
        """Write input data to file."""
        input_file_path = self.solution_input_data_directory_path / "input.txt"
        self.file_client.write(file_path=input_file_path, contents=input_data)
        self.crypt_file_repository.encrypt_file(file_path=input_file_path)
