from heapq import heappop, heappush
from typing import List, Tuple
# from .CharacterBody2D import Vector2D

LEFT = (-1, 0)
RIGHT = (1, 0)
UP = (0, -1)
DOWN = (0, 1)
STILL = (0, 0)

class PathFinding:
    def __init__(self) -> None:
        self._curr_path: list[tuple[int, int]] = []
        self._next_pos_idx: int = 0

    @staticmethod
    def _manhattan_distance(start: tuple[int, int], end: tuple[int, int]) -> int:
        sx, sy = start
        ex, ey = end
        return abs(ex - sx) + abs(ey - sy)

    @staticmethod
    def _get_cell_neighbors_pos(cell_pos: tuple[int, int]) -> List[Tuple[int, int]]:
        x, y = cell_pos
        return [(x, y + 1),
                (x - 1, y),
                (x, y - 1),
                (x + 1, y)]

    @staticmethod
    def _common_prefix_length(paths: List[List[Tuple[int, int]]]) -> List[Tuple[int, int]]:
        # if every path in the open set must pass through the same next k nodes, those k steps are the optimal first k steps regardless of which path ultimately wins
        prefix_path: List[Tuple[int, int]] = []
        for cell, i in zip(paths[0], range(len(paths[0]))):
            if (not all([len(path) > i for path in paths]) or
                not all([path[i] == cell for path in paths])):
                break
            prefix_path.append(paths[0][i])
        if (len(prefix_path) > 1):
            print("prefix path is : ", prefix_path)
            return prefix_path
        return []

    @staticmethod
    def _check_bounds(width: int, height: int, pos: tuple[int, int]) -> bool:
        x, y = pos
        if x < 0 or x >= width or y < 0 or y >= height:
            return False
        return True

    @classmethod
    def _get_perpendicular_directions(cls, direction: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
        # get an angle of 90° to a horizontal line or surface
        dir_x, dir_y = direction
        return ((dir_y, -dir_x), (-dir_y, dir_x))

    @classmethod
    def _to_intersection_path(cls,
                              map: list[list[int]],
                              start: tuple[int, int],
                              curr_dir: tuple[int, int]) -> list[tuple[int, int]]:
        path: list[tuple[int, int]] = [start]

        if curr_dir == STILL:
            return path

        x, y = start
        dx, dy = curr_dir

        map_shift: list[tuple[int, int]] = [UP, RIGHT, DOWN, LEFT]

        first_wanted_dir, second_wanted_dir = cls._get_perpendicular_directions(Vector2D(dx, dy))
        while (cls._check_bounds(len(map[0]), len(map), (x, y)) and map[y][x] >> map_shift.index(first_wanted_dir) & 1 and
               map[y][x] >> map_shift.index(second_wanted_dir) & 1):
            x += dx
            y += dy
            path.append((x, y))

        return path

    def get_shortest_path(self,
            map: List[List[int]],
            start: tuple[int, int],
            end: tuple[int, int],
            curr_direction: tuple[int, int] = (0, 0),
            full_path: bool = True,
            ) -> None:

        shortest_path: List[Tuple[int, int]] = []

        sx, sy = start
        ex, ey = end

        if (sx < 0 or sy< 0 or
            sx >= len(map[0]) or
            sy >= len(map) or
            ex < 0 or ey < 0 or
            ex >= len(map[0]) or
            ey >= len(map)): # mean the start or end points is out of map zone
            raise ValueError("no path between start to the end")

        if (map[sy][sx] == 0b1111 or
            map[ey][ex] == 0b1111): # mean the cell walls is closed
            raise ValueError("no path between start to the end")

        # path_to_intersection: list[tuple[int, int]] = self._to_intersection_path(map, start, curr_direction)

        queue: List[Tuple[int, List[Tuple[int, int]]]] = [(0, [(sx, sy)])]

        visited_cells: set[tuple[int, int]] = set()

        while queue:
            _, curr_path = heappop(queue)
            last_node = curr_path[-1]

            if not full_path:
                shortest_path = self._common_prefix_length(
                    [curr_path] + [path[1] for path in queue]
                )
                if (shortest_path):
                    break

            if (last_node == (ex, ey)):
                shortest_path = curr_path
                break

            neighbors = self._get_cell_neighbors_pos(last_node)

            for neigh, shift in zip(neighbors, range(len(neighbors))):
                x, y = neigh
                if (x < 0 or x >= len(map[0]) or y < 0 or y >= len(map)): # if the cell outside the maze skip them :)
                    continue
                if ((x, y) in visited_cells or ((map[y][x] >> shift) & 1)): # if the wall is closed or the cell is visited skip them :)
                    continue

                # f(x) = g(x) + h(x)
                g = len(curr_path)
                h = self._manhattan_distance(neigh, end)
                heappush(queue, (g + h, curr_path + [(x, y)]))
                visited_cells.add((x, y))

        print("the shortest path from start to target position is : ", shortest_path)
        self._next_pos_idx = 0
        self._curr_path = shortest_path[1:]
