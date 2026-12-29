from heapq import heappop, heappush
from typing import List, Tuple
from time import perf_counter
from abc import ABC, abstractmethod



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
    def _manhattan_distance(start: Tuple[int, int], end: Tuple[int, int]) -> int:
        return abs(end[0] - start[0]) + abs(end[1] - start[1])

    @staticmethod
    def _get_cell_neighbors(cell: Tuple[int, int]) -> List[Tuple[int, int]]:
        return [(cell[0], cell[1] + 1),
                (cell[0] - 1, cell[1]),
                (cell[0], cell[1] - 1),
                (cell[0] + 1, cell[1])]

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
    def _get_perpendicular_directions(cls,
                                      direction: int
                                      ) -> tuple[tuple[int, int], tuple[int, int]]:
        # get an angle of 90° to a horizontal line or surface
        return ((direction[1], -direction[0]), (-direction[1], direction[0]))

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

        map_shift = [UP, RIGHT, DOWN, LEFT]

        first_wanted_dir, second_wanted_dir = cls._get_perpendicular_directions(curr_dir)
        while (cls._check_bounds(len(map[0]), len(map), (x, y)) and map[y][x] >> map_shift.index(first_wanted_dir) & 1 and
               map[y][x] >> map_shift.index(second_wanted_dir) & 1):
            x += dx
            y += dy
            path.append((x, y))

        return path

    def _astart_shortest_path(self,
            map: List[List[int]],
            start: Tuple[int, int],
            end: Tuple[int, int],
            curr_direction: tuple[int, int] = STILL,
            full_path: bool = True,
            ) -> None:

        shortest_path: List[Tuple[int, int]] = []

        if (start[0] < 0 or start[1] < 0 or
            start[0] >= len(map[0]) or
            start[1] >= len(map) or
            end[0] < 0 or end[1] < 0 or
            end[0] >= len(map[0]) or
            end[1] >= len(map)): # mean the start or end points is out of map zone
            return []

        if (map[start[1]][start[0]] == 0b1111 or
            map[end[1]][end[0]] == 0b1111): # mean the cell walls is closed
            print("no path between start to the end")
            return []

        path_to_intersection: list[tuple[int, int]] = self._to_intersection_path(map, start, curr_direction)

        queue: List[Tuple[int, List[Tuple[int, int]]]] = [(0, [start])]

        visited_cells: set[tuple[int, int]] = set([(start[0] - curr_direction[0], start[1] - curr_direction[1])])
        visited_cells.update([start])

        while queue:
            _, curr_path = heappop(queue)
            last_node = curr_path[-1]

            if not full_path:
                shortest_path = self._common_prefix_length(
                    [curr_path] + [path[1] for path in queue]
                )
                if (shortest_path):
                    break

            if (last_node == end):
                shortest_path = curr_path
                break

            neighbors = self._get_cell_neighbors(last_node)

            for neigh, shift in zip(neighbors, range(len(neighbors))):
                x, y = neigh
                if (x < 0 or x >= len(map[0]) or y < 0 or y >= len(map)): # if the cell outside the maze skip them :)
                    continue
                if ((x, y) in visited_cells or ((map[y][x] >> shift) & 1)): # if the wall is closed or the cell is visited skip them :)
                    continue

                # f(x) = g(x) + h(x)
                g = len(curr_path)
                h = self._manhattan_distance((x, y), end)
                heappush(queue, (g + h, curr_path + [(x, y)]))
                map[y][x] |= (1 << 4)

        print("")
        for y in range(len(map)):
            for x in range(len(map[y])):
                if ((x, y) == end):
                    print("\033[42m E \033[49m", end="")
                elif ((x, y) == start):
                    print("\033[43m S \033[49m", end="")
                elif ((x, y) in shortest_path):
                    print("\033[46m   \033[49m", end="")
                elif ((map[y][x] >> 4) & 1):
                    print("\033[45m   \033[49m", end="")

                else:
                    if ((map[y][x] << 4) == 0b11110000):
                        print("\033[41m . \033[49m", end="")
                    else:
                        print("\033[47m . \033[49m", end="")
            print("")

        visited_cells.add((x, y))
        self._next_pos_idx = 0
        self._curr_path = shortest_path[1:]
