from dataclasses import dataclass
from typing import Protocol


class Button(Protocol):
    raw_str: str

    def apply(self, current: int, max_display_length: int = 4) -> int: ...

    def __str__(self) -> str:
        return self.raw_str


@dataclass
class AppendButton(Button):
    raw_str: str
    value: int

    def apply(self, current: int, max_display_length: int = 4) -> int:
        if current == 0:
            return self.value
        if len(str(current)) == max_display_length:
            return current
        return int(f"{current}{self.value}")


@dataclass
class MultiplyButton(Button):
    raw_str: str
    value: int

    def apply(self, current: int, max_display_length: int = 4) -> int:
        new_value = current * self.value
        if len(str(new_value)) > max_display_length:
            return current
        return new_value


@dataclass
class DivideButton(Button):
    raw_str: str
    value: int

    def apply(self, current: int, max_display_length: int = 4) -> int:
        return current // self.value


@dataclass
class ReplaceButton(Button):
    raw_str: str
    value_1: int
    value_2: int

    def apply(self, current: int, max_display_length: int = 4) -> int:
        return int(str(current).replace(str(self.value_1), str(self.value_2)))


@dataclass
class OctalButton(Button):
    raw_str: str

    def apply(self, current: int, max_display_length: int = 4) -> int:
        octal_str = oct(current)[2:]
        if len(octal_str) > max_display_length:
            return current
        return int(octal_str)


@dataclass
class BackspaceButton(Button):
    raw_str: str

    def apply(self, current: int, max_display_length: int = 4) -> int:
        current_str = str(current)
        if len(current_str) == 1:
            return 0
        return int(current_str[:-1])
