from abc import ABC, abstractmethod
from .Pathfinding import PathFinding, LEFT, RIGHT, UP, DOWN, STILL
from .CharacterBody2D import CharacterBody2D, Vector2D, Area2D
from random import randint

class Ghost(ABC, CharacterBody2D, PathFinding):
    # abstract base class for all ghost in the game so the abstract method must be implemented for each ghost :)
    def __init__(self):
        CharacterBody2D.__init__(self)
        PathFinding.__init__(self)
        self.mlx_ghost_id: int
        # self._pos: Tuple[int, int] = (0, 0) # position of the ghost in maze grid
        # self.dir: tuple[int, int] = STILL
        self.home_corner: tuple[int, int] = (0, 0)
        self.texture_path: str = ""
        self.chassing_area: Area2D = Area2D()


    def _move_toward(self):
        if (self._next_pos_idx == len(self._curr_path)):
            return
        next_pos = self._curr_path[self._next_pos_idx]

        dx = next_pos[0] - self._position.x
        dy = next_pos[1] - self._position.y


        self._set_new_direction(Vector2D(dx, dy))
        self._set_new_position(next_pos[0], next_pos[1])

        self._next_pos_idx += 1

    def reach_end_of_path(self) -> bool:
        if (self._next_pos_idx == len(self._curr_path)):
            return True
        return False

    def get_next_position(self) -> tuple[int, int]:
        return self._curr_path[self._next_pos_idx]

    def _is_ghostarea_body_entred(self, body_pos: tuple[int, int]) -> bool:
        return self.chassing_area.on_body_area_entred(self._position, Vector2D.from_tuple(body_pos))

    @abstractmethod
    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str) -> None:
        pass

    @abstractmethod
    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]) -> None:
        pass


class Blinky(Ghost):
    def __init__(self) -> None:
        super().__init__()
        self.chassing_area.area_height = 8
        self.chassing_area.area_width = 8

    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str):
        self._position = Vector2D(len(map[0]) - 2, 0)
        self.home_corner =  (len(map[0]) - 2, 0)
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]) -> None:
        t_ghost_pos: tuple[int, int] = (self._position.x, self._position.y)
        t_ghost_dir: tuple[int, int] = (self._direction.x, self._direction.y)

        if self._is_ghostarea_body_entred(body_pos):
            self.get_shortest_path(map, t_ghost_pos, body_pos, t_ghost_dir, False)
        if (self.reach_end_of_path()):
            if ((self._position.x, self._position.y) != body_pos):
                self.get_shortest_path(map, t_ghost_pos, body_pos)


class Clyde(Ghost):
    def __init__(self) -> None:
        super().__init__()
        self.chassing_area.area_height = 8
        self.chassing_area.area_width = 8

    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str):
        self._position   = Vector2D(1, len(map) - 1)
        self.home_corner = (1, len(map) - 1)
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]):

        t_ghost_pos: tuple[int, int] = (self._position.x, self._position.y)
        t_ghost_dir: tuple[int, int] = (self._direction.x, self._direction.y)

        start_corner = (0, len(map) - 1)
        bl_four_cells: list[tuple[int, int]] = [start_corner,
                                         (0, len(map) - 2),
                                         (1, len(map) - 1),
                                         (1, len(map) - 2)
                                         ]

        if self._is_ghostarea_body_entred(body_pos):
            if self.reach_end_of_path():
                self.get_shortest_path(map, t_ghost_pos, bl_four_cells[randint(0, len(bl_four_cells) - 1)], t_ghost_dir, False)
            elif not self._curr_path[-1] in bl_four_cells:
                self.get_shortest_path(map, t_ghost_pos, start_corner, t_ghost_dir, False)
        elif self.reach_end_of_path():
            self.get_shortest_path(map, t_ghost_pos, body_pos, t_ghost_dir)


class Inky(Ghost):
    def __init__(self) -> None:
        super().__init__()
        self.chassing_area.area_height = 8
        self.chassing_area.area_width = 8

    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str):
        map_w = len(map[0])
        map_h = len(map)

        self._position = Vector2D(map_w - 2, map_h - 1)
        self.home_corner = (map_w - 2, map_h - 1)
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]):
        return super()._get_path_to_body(map, body_pos)


class Pinky(Ghost):
    def __init__(self):
        super().__init__()
        self.chassing_area.area_height = 8
        self.chassing_area.area_width = 8

    def set_ghost_metadata(self, map: list[list[int]], sprite_path: str):
        self._position = Vector2D(1, 0)
        self.home_corner = (1, 0)
        self.texture_path = sprite_path

    def _get_path_to_body(self, map: list[list[int]], body_pos: tuple[int, int]):
        return super()._get_path_to_body(map, body_pos)

