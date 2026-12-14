from dataclasses import dataclass, field
from functools import cached_property

import numpy as np
from rich.progress import track


@dataclass(frozen=True)
class PasswordSeed:
    seed: str
    start: int  # one-indexed
    length: int

    @property
    def password_start_index(self) -> int:
        """Return required length to contain password."""
        return self.start - 1

    @property
    def password_end_index(self) -> int:
        """Return required length to contain password."""
        return self.password_start_index + self.length

    @property
    def password_indices(self) -> range:
        """Return 0-indexed password indices."""
        return range(self.password_start_index, self.password_end_index)

    @cached_property
    def seed_length(self) -> int:
        """Return length of seed."""
        return len(self.seed)

    def get_step_count_from_index(self, index: int) -> int:
        """Get step count where given index resides."""
        return int(np.ceil((-1 + np.sqrt(1 + 8 * (index + 1 - self.seed_length))) / 2))

    def get_step_count_start_index(self, step_count: int) -> int:
        """Return start index for the given step count."""
        return self.seed_length + int((step_count - 1) * step_count / 2)


@dataclass
class PasswordGenerator:
    seed: PasswordSeed
    _cached_step_count_from_index: dict[int, int] = field(default_factory=dict)
    _cached_step_count_start_indices: dict[int, int] = field(default_factory=dict)

    def generate_password(self) -> str:
        """Generate password."""
        password = ""
        for index in track(
            self.seed.password_indices,
            description="Generating password ",
        ):
            password += str(self.get_character(index))
        return password

    def _get_current_step_count(self, index: int) -> int:
        try:
            return self._cached_step_count_from_index[index]
        except KeyError:
            step_count = self.seed.get_step_count_from_index(index=index)
            self._cached_step_count_from_index[index] = step_count
            return step_count

    def _get_step_count_start_index(self, step_count: int) -> int:
        try:
            return self._cached_step_count_start_indices[step_count]
        except KeyError:
            start_index = self.seed.get_step_count_start_index(step_count)
            self._cached_step_count_start_indices[step_count] = start_index
            return start_index

    def get_character(self, index: int):
        """Get character for given index."""
        if index < self.seed.seed_length:
            return self.seed.seed[index]
        current_step_count = self._get_current_step_count(index)
        step_count_start_index = self._get_step_count_start_index(current_step_count)
        index_map = {
            step_count_start_index + i: (current_step_count - 1) + (current_step_count - (i + 1))
            for i in range(current_step_count)
        }
        return self.get_character(index=index_map[index])
