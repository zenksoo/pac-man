from scoringsys import ScoreSys
from logs import Log
from ghosts import Blinky
from random import randint
from typing import List
from mazegenerator import MazeGenerator

class player:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y
if __name__ == "__main__":
    # score = ScoreSys("highscore.json")
    # maze = MazeGenerator(size=(100, 40), perfect=False)
    maze = MazeGenerator(size=(20, 20), perfect=False)

    p = player(randint(0, maze._width -1), randint(0, maze._height -1))
    ghost = Blinky()

    print(ghost.__dict__)

    ghost.grid_pos = (randint(0, maze._width - 1), randint(0, maze._height - 1))

    # ghost._get_next_cell_to_body(map, p)
    print(type(list))
    print(type(List))
    ghost._get_path_to_body(maze.maze, (p.x, p.y))
    print(ghost._curr_path)

