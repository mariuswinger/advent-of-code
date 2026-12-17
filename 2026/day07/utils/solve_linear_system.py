from typing import cast

import sympy as sp
from day07.utils.instruction import (
    BetweenCoordinateInstruction,
    CoordinateInstruction,
    Instructions,
    RelativeCoordinateInstruction,
)

_SYMBOL_PREFIX = "location"


def _symbol_from_index(index: int) -> sp.Symbol:
    return sp.Symbol(name=f"{_SYMBOL_PREFIX}{index}")


def get_symbols(instructions: Instructions) -> tuple[sp.Symbol, ...]:
    """Return tuple of all location symbols."""
    return sp.symbols(f"{_SYMBOL_PREFIX}:{instructions.location_count}")


def get_equations(instructions: Instructions) -> tuple[list[sp.Eq], list[sp.Eq]]:
    """Get tuple of equations for x, y coordinates based on instructions."""
    equations_x, equations_y = [], []
    for location, instruction in instructions:
        location_symbol = _symbol_from_index(instructions.get_index(location))
        match instruction:
            case CoordinateInstruction():
                equations_x.append(sp.Eq(location_symbol, instruction.coordinates[0]))
                equations_y.append(sp.Eq(location_symbol, instruction.coordinates[1]))
            case RelativeCoordinateInstruction():
                relative_location_symbol = _symbol_from_index(instructions.get_index(instruction.location))
                equations_x.append(sp.Eq(location_symbol - relative_location_symbol, instruction.offset[0]))
                equations_y.append(sp.Eq(location_symbol - relative_location_symbol, instruction.offset[1]))
            case BetweenCoordinateInstruction():
                location_1_symbol = _symbol_from_index(instructions.get_index(instruction.location_1))
                location_2_symbol = _symbol_from_index(instructions.get_index(instruction.location_2))
                equations_x.append(sp.Eq(2 * location_symbol - location_1_symbol - location_2_symbol, 0))
                equations_y.append(sp.Eq(2 * location_symbol - location_1_symbol - location_2_symbol, 0))

    return cast(list[sp.Eq], equations_x), cast(list[sp.Eq], equations_y)


def solve_from_list_of_equations(equations: list[sp.Eq], symbols: tuple[sp.Symbol, ...]) -> dict[sp.Symbol, sp.Basic]:
    """Solve a system of equations."""
    matrix, constants = sp.linear_eq_to_matrix(equations, symbols)
    solutions = sp.linsolve((matrix, constants), symbols)
    solution_count = len(solutions)
    if solution_count == 0 or solution_count > 1:
        raise ValueError("no unique solution exists")
    solution = cast(sp.Tuple, next(iter(solutions)))
    return dict(zip(symbols, solution))


def solve_from_tuple_list_of_equations(
    equations: tuple[list[sp.Eq], list[sp.Eq]], symbols: tuple[sp.Symbol, ...]
) -> dict[sp.Symbol, tuple[sp.Basic, sp.Basic]]:
    """Solve a system of equations over two dimensions."""
    solution_x = solve_from_list_of_equations(equations=equations[0], symbols=symbols)
    solution_y = solve_from_list_of_equations(equations=equations[1], symbols=symbols)
    return {symbol: (solution_x[symbol], solution_y[symbol]) for symbol in symbols}
