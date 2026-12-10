from dataclasses import dataclass, field
from pathlib import Path
from shutil import rmtree
from string import Template

import requests
from requests.models import Response
from rich import print

from cli.utils.arguments.day import Day
from cli.utils.command_base import CommandBase
from cli.utils.context import ContextObject
from utilities.repository.client.file_client import FileClient
from utilities.repository.crypt_file_repository import CryptFileRepository, get_crypt_file_repository


@dataclass
class InitCommand(CommandBase):
    day: Day
    crypt_file_repository: CryptFileRepository = field(default_factory=get_crypt_file_repository)

    @property
    def solution_dir_path(self) -> Path:
        """Return path to solutions."""
        return self.get_solution_dir_path(self.day)

    @property
    def solution_dir_utils_path(self) -> Path:
        """Return path to solutions utils directory."""
        return self.solution_dir_path / "utils"

    def __init__(self, context: ContextObject, day: Day):
        super().__init__(context=context)
        self.day = day

    def run(self) -> None:
        """Initialize new directory for solving the queried day."""
        print(f"initializing AoC-{self.year}, day {self.day} ...")
        self._render_template()

        print(f"downloading input data for AoC-{self.year} day {self.day} ...")
        response = self._post_request()
        if response.status_code != 200:
            raise ValueError(f"unexpected response code: {response.status_code}")

        print(f"writing input data to '{self.solution_dir_path}' ...")
        self._export_input_data(response.text)

    def _render_template(self) -> None:
        """Render template files to new directory."""
        solution_dir_utils_path = self.solution_dir_path / "utils"
        solution_dir_utils_path.mkdir(parents=True)

        substitutions = {
            "year": self.year,
            "day": self.day,
            "day_module": self.solution_dir_path.name,
        }
        day_template_directory = self._context.day_template_directory
        file_client = FileClient()
        try:
            for template_file_path in day_template_directory.rglob("*.tmpl"):
                template_contents = file_client.read(file_path=template_file_path)
                rendered_contents = Template(template_contents).substitute(substitutions)
                destination_file_name = template_file_path.relative_to(day_template_directory).with_suffix("")
                file_client.create(file_path=self.solution_dir_path / destination_file_name, contents=rendered_contents)
        except Exception:
            rmtree(self.solution_dir_path)
            raise

    def _post_request(self) -> Response:
        """Post request for getting input data."""
        url = f"https://adventofcode.com/{self.year}/day/{self.day}/input"
        return requests.get(url, cookies={"session": self._context.session_token})

    def _export_input_data(self, input_data: str) -> None:
        """Write input data to file."""
        input_file_path = self.solution_dir_path / "input.txt"
        FileClient().write(file_path=input_file_path, contents=input_data)
        self.crypt_file_repository.encrypt_file(file_path=input_file_path)
