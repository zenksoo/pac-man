# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    amissa_main.py                                     :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: zenkso <zenkso@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/23 00:44:08 by zenkso            #+#    #+#              #
#    Updated: 2026/12/23 20:38:14 by zenkso           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import ctypes
import os
from random import randint

from mazegenerator import MazeGenerator

from ghosts import Ghost, Blinky
from logs import Log
from pacvlib import Window
from pacvlib.Window import LEFT, RIGHT, UP, DOWN, STILL
from pacvlib.libmlx import (
    MLX_KEY_A, MLX_KEY_D,
    MLX_KEY_Q, MLX_KEY_S,
    MLX_KEY_W, MLX_KEY_UP,
    MLX_KEY_DOWN, MLX_KEY_RIGHT,
    MLX_KEY_LEFT, MLX_PRESS,
    MLX_RELEASE, MLX_REPEAT,)
from scoringsys import ScoreSys
import copy
import sys

def ghost_movement(param):
    data: list[Ghost] = ctypes.cast(param, ctypes.py_object).value
    win: Window = data["window"]
    ghosts: list[Blinky] = data["ghosts"]
    print(win._pacman.move_state)

    for ghost in ghosts:
        pacman_pos = win.pacman_pos()
        if not win.ghost_is_moving(ghost.id):
            if ghost._is_ghostarea_body_entred(pacman_pos, 8, 8):
                ghost._get_path_to_body(win._map, win.pacman_pos())
            if (not ghost._curr_path):
                if (ghost._pos != win.pacman_pos()):
                    ghost._get_path_to_body(win._map, win.pacman_pos())
                else:
                    continue

            win.move_ghost(ghost.id, ghost._curr_path[0])

            ghost._pos = ghost._curr_path[0]
            ghost._curr_path = ghost._curr_path[1:]

logger = sys.stderr.write
enable_logging = True


def log(message: str, kind: str = "info") -> None:
    if not enable_logging:
        return
    logger(f"{kind.upper():8}: {message}\n")


def on_key(keydata, _param):
    _param = ctypes.cast(_param, ctypes.py_object).value
    window: Window = _param

    try:
        # logging key events
        if keydata.action == MLX_PRESS:
            log(f"Key pressed: {keydata.key}", "press")
        elif keydata.action == MLX_RELEASE:
            log(f"Key released: {keydata.key}", "release")
        elif keydata.action == MLX_REPEAT:
            log(f"Key repeated: {keydata.key}", "repeat")
        else:
            log(f"Unknown key action: {keydata.action}", "unknown")

        if keydata.action == MLX_PRESS:
            direction = None
            if keydata.key == MLX_KEY_Q:
                os._exit(0)
            if keydata.key == MLX_KEY_UP:
                direction = 8
            elif keydata.key == MLX_KEY_DOWN:
                direction = 2
            elif keydata.key == MLX_KEY_LEFT:
                direction = 4
            elif keydata.key == MLX_KEY_RIGHT:
                direction = 6
            if direction is not None:
                print(window._pacman.queued_move)
                window._move_pacman(direction)

    except Exception as e:
        log(f"Error: {e}", "error")



# def on_key(key, param):
#     win: Window = ctypes.cast(param, ctypes.py_object).value
#     print(key.key)
#     if key.key == MLX_KEY_Q:
#         # sys.exit(1)
#         os._exit(0)
#     if key.key == MLX_KEY_W:

#         win.move_pacman_up()
#     elif key.key == MLX_KEY_A:
#         win.move_pacman_left()
#     elif key.key == MLX_KEY_D:
#         win.move_pacman_right()
#     elif key.key == MLX_KEY_S:
#         win.move_pacman_down()

#     print(win._ghosts)


class player:
    def __init__(self, x, y) -> None:
        self.x = x
        self.y = y


def maze_bottom_right_pos(maze_w: int, maze_h: int) -> tuple[int, int]:
    return (maze_w - 2, maze_h - 1)

def maze_bottom_left_pos(maze_h: int) -> tuple[int, int]:
    return (1, maze_h - 1)

def maze_top_right_pos(maze_w: int) -> tuple[int, int]:
    return (maze_w - 2, 0)

def maze_top_left_pos() -> tuple[int, int]:
    return (1, 0)

BLINKY = 0
CLYDE = 1
INKY = 2
PINKY = 3


def _create_ghost(win: Window, ghost_type: int, maze_w: int, maze_h: int) -> Ghost:
    ghost: Ghost = Blinky()

    if ghost_type == BLINKY:
        ghost._pos = maze_bottom_right_pos(maze_w, maze_h)
        ghost.id = win.add_ghost("./assets/blinky.png", ghost._pos)
    elif ghost_type == CLYDE:
        ghost._pos = maze_top_right_pos(maze_w)
        ghost.id = win.add_ghost("./assets/clyde.png", ghost._pos)
    elif ghost_type == INKY:
        ghost._pos = maze_top_left_pos()
        ghost.id = win.add_ghost("./assets/inky.png", ghost._pos)
    elif ghost_type == PINKY:
        ghost._pos = maze_bottom_left_pos(maze_h)
        ghost.id = win.add_ghost("./assets/pinky.png", ghost._pos)

    return ghost


if __name__ == "__main__":
    # score = ScoreSys("highscore.json")
    maze = MazeGenerator(size=(20, 10), perfect=False)
    win = Window(
        map_h=maze._height,
        map_w=maze._width,
        cell_size=23,
        wall_size=4,
        with_menu=False,
        title=b"pacman",
        margin=(20, 20)
    )


    p = player(1, 1)
    blinky = _create_ghost(win, BLINKY, maze._width, maze._height)
    inky = _create_ghost(win, INKY, maze._width, maze._height)
    pinky = _create_ghost(win, PINKY, maze._width, maze._height)
    clyde = _create_ghost(win, CLYDE, maze._width, maze._height)

    # blinky = Blinky()

    # blinky._pos = maze_bottom_right_pos(maze._width, maze._height)
    # blinky._get_path_to_body(maze.maze, p)

    # for pos in ghost.path:
    #     win.add_point("./assets/point.png", pos)

    data = {
        "window": win,
        "ghosts": [blinky, inky],
        "msg": "hello"
    }

    win.draw_map(maze.maze)
    win.add_pacman("./assets/pacman.png", (p.x, p.y))

    win.add_key_hook(on_key, win)
    win.add_func_hook(ghost_movement, data)

    win.run()
