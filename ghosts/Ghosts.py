from typing import List, Tuple, Any
from abc import ABC, abstractmethod
from heapq import heappop, heappush
import time
from .Pathfinding import PathFinding, LEFT, RIGHT, UP, DOWN, STILL
from .CharacterBody2D import CharacterBody2D, Vector2D
from random import randint

class Ghost(ABC, CharacterBody2D, PathFinding):
    # abstract base class for all ghost in the game so the abstract method must be implemented for each ghost :)
    def __init__(self):
        CharacterBody2D.__init__(self)
        PathFinding.__init__(self)
        self.mlx_ghost_id: Any = None
        self._pos: Tuple[int, int] = (0, 0) # position of the ghost in maze grid
        self.dir: int = STILL
        self.home_corner: tuple[int, int] = (0, 0)
        self.texture_path: str = ""

    def _move_toward(self):
        if (self._next_pos_idx == len(self._curr_path)):
            return
        next_pos = self._curr_path[self._next_pos_idx]

        dx = next_pos[0] - self._pos[0]
        dy = next_pos[1] - self._pos[1]

        self.dir = (dx, dy)
        print("current direction is: ", self.dir)
        self._pos = next_pos
        self._next_pos_idx += 1

    def reach_end_of_path(self) -> bool:
        if (self._next_pos_idx == len(self._curr_path)):
            return True
        return False

    def get_next_position(self) -> tuple[int, int]:
        return self._curr_path[self._next_pos_idx]

    def _is_ghostarea_body_entred(self, body_pos: tuple[int, int],
                                  area_w: int, area_h: int) -> bool:
        # the body is must be an object with x and y coordinate to check his position with the ghost area
        gx, gy = self._pos
        bx, by = body_pos

        middle_x = area_w // 2
        middle_y = area_h // 2

        if (bx >= gx - middle_x and bx <= gx + middle_x and
            by >= gy - middle_y and by <= gy + middle_y):
            return True

        return False

    @abstractmethod
    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str) -> None:
        pass

    @abstractmethod
    def _get_path_to_body(self, map: List[List[int]], body_pos: tuple[int, int]) -> None:
        pass


class Blinky(Ghost):
    def __init__(self) -> None:
        super().__init__()

    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str):
        self._pos = (len(map[0]) - 2, 0)
        self.home_corner =  (len(map[0]) - 2, 0)
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]) -> None:
        print(">>>>> i'm runing :)")
        if self._is_ghostarea_body_entred(body_pos, 8, 8):
            print("### i'm finding path to pacman :)")
            self._astart_shortest_path(
                map, self._pos, body_pos, self.dir)
        if (self.reach_end_of_path):
            if (self._pos != body_pos):
                self._astart_shortest_path(map, self._pos, body_pos)


class Clyde(Ghost):
    def __init__(self) -> None:
        super().__init__()

    def set_ghost_metadata(self, map, sprite_path: str):
        self.home_corner = (1, len(map) - 1)

        self._pos = self.home_corner
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]):
        start_corner = (0, len(map) - 1)
        bottom_left_four_cells = [start_corner, (0, len(map) - 2), (1, len(map) - 1), (1, len(map) - 2)]

        if self._is_ghostarea_body_entred(body_pos, 8, 8):
            if self.reach_end_of_path():
                self._astart_shortest_path(map, self._pos, bottom_left_four_cells[randint(0, len(bottom_left_four_cells) - 1)], self.dir)
            elif not self._curr_path[-1] in bottom_left_four_cells:
                self._astart_shortest_path(map, self._pos, start_corner, self.dir)
        elif self.reach_end_of_path():
            self._astart_shortest_path(map, self._pos, body_pos, self.dir)


class Inky(Ghost):
    def __init__(self) -> None:
        super().__init__()

    def set_ghost_metadata(self, map, sprite_path: str):
        map_w = len(map[0])
        map_h = len(map)

        self._pos = self.home_corner = (map_w - 2, map_h - 1)
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]):
        return super()._get_path_to_body(map, body_pos)


class Pinky(Ghost):
    def __init__(self):
        super().__init__()

    def set_ghost_metadata(self, map, sprite_path):
        self.home_corner = (1, 0)
        self._pos = self.home_corner
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]):
        return super()._get_path_to_body(map, body_pos)

