"""Shortest path between the entry and the exit of a maze."""

from collections import deque

from .maze import Direction, Maze

Cell = tuple[int, int]


def solve(maze: Maze) -> str:
    """Find the shortest path from the entry to the exit.

    The maze is only read, never modified.

    Args:
        maze: The maze to solve.

    Returns:
        The moves to follow from the entry, one letter per move,
        for example ``"EESWS"``.

    Raises:
        ValueError: If the exit cannot be reached from the entry.
    """

    queue: deque[Cell] = deque()
    visited: set[Cell] = set()
    came_from: dict[Cell, tuple[Cell, Direction]] = {}

    queue.append(maze.entry)
    visited.add(maze.entry)

    while queue:
        x, y = queue.popleft()
        if (x, y) == maze.exit:
            break
        for direction, nx, ny in maze.neighbours(x, y):
            if maze.has_wall(x, y, direction) or (nx, ny) in visited:
                continue
            visited.add((nx, ny))
            came_from[(nx, ny)] = ((x, y), direction)
            queue.append((nx, ny))
    if maze.exit not in visited:
        raise ValueError("The exit cannot be reached from de entry")
    return _rebuild_path(came_from, maze.entry, maze.exit)


def _rebuild_path(
    came_from: dict[Cell, tuple[Cell, Direction]], entry: Cell, exit: Cell
) -> str:
    """Follow ``came_from`` back from the exit and return the moves."""
    letters: list[str] = []
    pos = exit
    while pos != entry:
        prev_cell, direction = came_from[pos]
        letters.append(direction.letter)
        pos = prev_cell
    return "".join(reversed(letters))
