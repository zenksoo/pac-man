import ctypes
import os

from mazegenerator import MazeGenerator

from ghosts import Ghost, Blinky, Clyde, Inky, Pinky
# from logs import Log
from pacvlib import Window
# from pacvlib.Window import LEFT, RIGHT, UP, DOWN, STILL
from pacvlib.libmlx import (
    MLX_KEY_A, MLX_KEY_D,
    MLX_KEY_Q, MLX_KEY_S,
    MLX_KEY_W, MLX_PRESS,
    MLX_RELEASE, MLX_REPEAT, MLX_KEY_SPACE)
# from scoringsys import ScoreSys
import sys

logger = sys.stderr.write
enable_logging = True

STOP_ANIMATION: bool = False


def log(message: str, kind: str = "info") -> None:
    if not enable_logging:
        return
    logger(f"{kind.upper():8}: {message}\n")


def ghost_movement(param):
    data: dict[str, any] = ctypes.cast(param, ctypes.py_object).value
    win: Window = data["window"]
    ghosts: list[Ghost] = data["ghosts"]
    global STOP_ANIMATION

    if STOP_ANIMATION:
        return

    for ghost in ghosts:
        pacman_pos = win.pacman_pos()
        if not win.ghost_is_moving(ghost.mlx_ghost_id):
            ghost._get_path_to_body(win._map, pacman_pos)
            if not ghost._curr_path:
                continue

            win.move_ghost(ghost.mlx_ghost_id, ghost.get_next_position())
            ghost._move_toward()


def on_key(keydata, _param):
    _param = ctypes.cast(_param, ctypes.py_object).value
    window: Window = _param

    global STOP_ANIMATION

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
            if keydata.key == MLX_KEY_SPACE:
                STOP_ANIMATION = not STOP_ANIMATION
                window.stop_animation = not window.stop_animation
            if keydata.key == MLX_KEY_Q:
                os._exit(0)
            if keydata.key == MLX_KEY_W:
                direction = 8
            elif keydata.key == MLX_KEY_S:
                direction = 2
            elif keydata.key == MLX_KEY_A:
                direction = 4
            elif keydata.key == MLX_KEY_D:
                direction = 6
            if direction is not None:
                print(window._pacman.queued_move)
                window._move_pacman(direction)

    except Exception as e:
        log(f"Error: {e}", "error")


# def maze_bottom_right_pos(maze_w: int, maze_h: int) -> tuple[int, int]:
#     return (maze_w - 2, maze_h - 1)

# def maze_bottom_left_pos(maze_h: int) -> tuple[int, int]:
#     return (1, maze_h - 1)

# def maze_top_right_pos(maze_w: int) -> tuple[int, int]:
#     return (maze_w - 2, 0)

# def maze_top_left_pos() -> tuple[int, int]:
#     return (1, 0)

# BLINKY = 0
# CLYDE = 1
# INKY = 2
# PINKY = 3


# def _create_ghost(win: Window, ghost_type: int, maze_w: int, maze_h: int) -> Ghost:
#     ghost: Ghost
#     if ghost_type == BLINKY:
#         ghost = Blinky()
#         ghost._pos = maze_top_right_pos(maze_w)
#         ghost.mlx_ghost_id = win.add_ghost("./assets/blinky.png", ghost._pos)
#     elif ghost_type == CLYDE:
#         ghost = Clyde()
#         ghost._pos = maze_bottom_left_pos(maze_h)
#         ghost.mlx_ghost_id = win.add_ghost("./assets/clyde.png", ghost._pos)
#     elif ghost_type == INKY:
#         ghost = Inky()
#         ghost._pos = maze_bottom_right_pos(maze_w, maze_h)
#         ghost.mlx_ghost_id = win.add_ghost("./assets/inky.png", ghost._pos)
#     elif ghost_type == PINKY:
#         ghost = Pinky()
#         ghost._pos = maze_top_left_pos()
#         ghost.mlx_ghost_id = win.add_ghost("./assets/pinky.png", ghost._pos)

#     return ghost


def create_ghosts(win: Window) -> list[Ghost]:
    ghosts: list[Ghost] = []

    ghosts.append(Blinky())
    ghosts[-1].set_ghost_metadata(win._map, "./assets/blinky.png")

    ghosts.append(Clyde())
    ghosts[-1].set_ghost_metadata(win._map, "./assets/clyde.png")

    ghosts.append(Inky())
    ghosts[-1].set_ghost_metadata(win._map, "./assets/inky.png")

    ghosts.append(Pinky())
    ghosts[-1].set_ghost_metadata(win._map, "./assets/pinky.png")

    return ghosts


def add_small_points(win: Window, point_png: str):
    for y in range(len(win._map)):
        for x in range(len(win._map[0])):
            win.add_point(point_png, (x, y))

if __name__ == "__main__":
    # score = ScoreSys("highscore.json")
    maze = MazeGenerator(size=(20, 12), perfect=False)
    win = Window(
        map_h=maze._height,
        map_w=maze._width,
        scale=2,
        cell_size=24,
        wall_size=8,
        with_menu=True,
        title=b"pacman",
        margin=(20, 20)
    )

    win.draw_map(maze.maze)

    add_small_points(win, "./assets/point.png")

    ghosts: list[Ghost] = create_ghosts(win)

    for ghost in ghosts:
        ghost.mlx_ghost_id = win.add_ghost(ghost.texture_path, ghost._pos)

    data = {
        "window": win,
        "ghosts": ghosts[0:2],
        "msg": "hello"
    }

    win.add_pacman("./assets/pacman.png", (0, 0))

    win.add_key_hook(on_key, win)
    win.add_func_hook(ghost_movement, data)

    win.run()
