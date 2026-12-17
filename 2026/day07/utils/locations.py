from dataclasses import dataclass, field


@dataclass
class LocationIndices:
    _location_indices: dict[str, int] = field(default_factory=dict)

    def __contains__(self, location: str) -> bool:
        return location in self._location_indices

    def __len__(self) -> int:
        return len(self._location_indices)

    def __getitem__(self, location: str) -> int:
        return self._location_indices[location]

    def add(self, location: str) -> bool:
        """Add location, index pair.

        Returns True if location inserted, else False.
        """
        if location not in self:
            self._location_indices[location] = len(self)
            return True
        return False
