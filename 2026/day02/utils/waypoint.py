from __future__ import annotations

from enum import IntEnum

import numpy as np


class WaypointOrder(IntEnum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5

    @classmethod
    def from_character(cls, char: str) -> WaypointOrder:
        match char:
            case "r":
                return WaypointOrder.RED
            case "o":
                return WaypointOrder.ORANGE
            case "y":
                return WaypointOrder.YELLOW
            case "g":
                return WaypointOrder.GREEN
            case "b":
                return WaypointOrder.BLUE
            case "v":
                return WaypointOrder.VIOLET
            case _:
                raise ValueError("invalid character")


_DISTANCE_FROM_RED_TO_OTHER_WAYPOINTS = np.array(
    [6, WaypointOrder.ORANGE, WaypointOrder.YELLOW, WaypointOrder.GREEN, WaypointOrder.BLUE, WaypointOrder.VIOLET]
)
_DISTANCE_FROM_ORANGE_TO_OTHER_WAYPOINTS = np.roll(_DISTANCE_FROM_RED_TO_OTHER_WAYPOINTS, 1)
_DISTANCE_FROM_YELLOW_TO_OTHER_WAYPOINTS = np.roll(_DISTANCE_FROM_ORANGE_TO_OTHER_WAYPOINTS, 1)
_DISTANCE_FROM_GREEN_TO_OTHER_WAYPOINTS = np.roll(_DISTANCE_FROM_YELLOW_TO_OTHER_WAYPOINTS, 1)
_DISTANCE_FROM_BLUE_TO_OTHER_WAYPOINTS = np.roll(_DISTANCE_FROM_GREEN_TO_OTHER_WAYPOINTS, 1)
_DISTANCE_FROM_VIOLET_TO_OTHER_WAYPOINTS = np.roll(_DISTANCE_FROM_BLUE_TO_OTHER_WAYPOINTS, 1)


def get_distance_array() -> np.ndarray:
    return np.array(
        [
            _DISTANCE_FROM_RED_TO_OTHER_WAYPOINTS,
            _DISTANCE_FROM_ORANGE_TO_OTHER_WAYPOINTS,
            _DISTANCE_FROM_YELLOW_TO_OTHER_WAYPOINTS,
            _DISTANCE_FROM_GREEN_TO_OTHER_WAYPOINTS,
            _DISTANCE_FROM_BLUE_TO_OTHER_WAYPOINTS,
            _DISTANCE_FROM_VIOLET_TO_OTHER_WAYPOINTS,
        ]
    )
