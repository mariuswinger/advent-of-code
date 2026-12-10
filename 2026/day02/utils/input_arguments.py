from dataclasses import dataclass

from day02.utils.waypoint import WaypointOrder

from utilities.solution.input_arguments_base import InputArgumentsBase


@dataclass(frozen=True)
class InputArgumentsA(InputArgumentsBase):
    starting_waypoint: WaypointOrder


@dataclass(frozen=True)
class InputArgumentsB(InputArgumentsA):
    pass
