from mazegen.maze import Maze


def format_maze(maze: Maze, path: str) -> str:
    output = ""
    for cell in maze.cells:
        for row in cell:
            output += f"{row:X}"
        output += "\n"

    entry_x, entry_y = maze.entry
    output += f"\n{entry_x},{entry_y}\n"
    exit_x, exit_y = maze.exit
    output += f"{exit_x},{exit_y}\n"
    output += f"{path}\n"
    return output
