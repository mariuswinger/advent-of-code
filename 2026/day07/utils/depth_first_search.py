from day07.utils.instruction import (
    BetweenCoordinateInstruction,
    CoordinateInstruction,
    Instruction,
    RelativeCoordinateInstruction,
)


class DepthFirstSearch:
    instructions: dict[str, list[Instruction]]
    _discovered_locations: set[str]
    _coordinates: dict[str, tuple[int, int]]

    def __init__(self, instructions: dict[str, list[Instruction]]) -> None:
        self.instructions = instructions
        self._discovered_locations = set({})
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
        self._discovered_locations.add(key)
        for instruction in self.instructions[key]:
            for child in instruction.list_children():
                if child in self._discovered_locations:
                    continue
                self._main(key=child)

            # update coordinates before returning
            self._update_coordinates(key=key, instruction=instruction)

    def _update_coordinates(self, key: str, instruction: Instruction) -> None:
        if isinstance(instruction, RelativeCoordinateInstruction):
            self._coordinates[key] = instruction.get_coordinates(self._coordinates[instruction.location])
        elif isinstance(instruction, BetweenCoordinateInstruction):
            self._coordinates[key] = instruction.get_coordinates(
                location_1_coordinates=self._coordinates[instruction.location_1],
                location_2_coordinates=self._coordinates[instruction.location_2],
            )
        elif isinstance(instruction, CoordinateInstruction):
            self._coordinates[key] = instruction.coordinates
