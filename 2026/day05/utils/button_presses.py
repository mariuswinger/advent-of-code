from __future__ import annotations

from typing import Self

from day05.utils.button import Button


class ButtonPresses:
    instruction_length: int
    _value_map: dict[int, list[Button]]

    def __repr__(self) -> str:
        return f"ButtonPresses(instruction_length={self.instruction_length}, _value_map={self._value_map})"

    def __init__(self, instruction_length: int, value_map: dict[int, list[Button]]) -> None:
        self._value_map = value_map
        self.instruction_length = instruction_length

    @classmethod
    def default(cls) -> Self:
        return cls(instruction_length=0, value_map={0: []})

    @property
    def reachable_values(self) -> list[int]:
        """Return reachable numbers."""
        return list(self._value_map)

    def add_button_press(self, *buttons: Button, max_display_length: int = 4) -> ButtonPresses:
        """Add entries from new button presses."""
        updated_values = {**self._value_map}
        for current, previous_buttons in self._value_map.items():
            if len(previous_buttons) > self.instruction_length + 1:
                continue
            for button in buttons:
                new_value = button.apply(current=current, max_display_length=max_display_length)
                if new_value in self._value_map:
                    continue
                updated_values[new_value] = [*previous_buttons, button]
        return ButtonPresses(instruction_length=self.instruction_length + 1, value_map=updated_values)
