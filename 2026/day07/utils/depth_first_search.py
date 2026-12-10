from day07.utils.instruction import (
    BetweenCoordinateInstruction,
    CoordinateInstruction,
    Instruction,
    RelativeCoordinateInstruction,
)


class DepthFirstSearch:
    directions: dict[str, Instruction]
    _discovered: set[str]
    _coordinates: dict[str, tuple[int, int]]

    def __init__(self, directions: dict[str, Instruction]) -> None:
        self.directions = directions
        self._discovered = set({})
        self._coordinates = {}

    @property
    def coordinates(self) -> dict[str, tuple[int, int]]:
        """Return coordinates."""
        return self._coordinates

    def run(self, start: str) -> None:
        """Run DFS from given start key."""
        self._main(key=start)

    def _main(self, key: str) -> None:
        """Recursive main loop of DFS."""
        self._discovered.add(key)
        for child in self.directions[key].list_children():
            if child in self._discovered:
                continue
            self._main(key=child)

        # update coordinates before returning
        self._update_coordinates(key=key)

    def _update_coordinates(self, key: str) -> None:
        instruction = self.directions[key]
        if isinstance(instruction, RelativeCoordinateInstruction):
            self._coordinates[key] = instruction.get_coordinates(self._coordinates[instruction.location])
        elif isinstance(instruction, BetweenCoordinateInstruction):
            self._coordinates[key] = instruction.get_coordinates(
                location_1_coordinates=self._coordinates[instruction.location_1],
                location_2_coordinates=self._coordinates[instruction.location_2],
            )
        elif isinstance(instruction, CoordinateInstruction):
            self._coordinates[key] = instruction.coordinates
