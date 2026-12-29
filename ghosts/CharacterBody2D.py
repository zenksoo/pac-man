

class Vector2D:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = x


class CharacterBody2D:
    def __init__(self):
        self._position: Vector2D = Vector2D(0, 0)
        self._direction: Vector2D = Vector2D(0, 0)

    def _set_new_position(self, x: int, y: int) -> None:
        self._position = Vector2D(x, y)

    def _set_new_direction(self, next_pos: Vector2D) -> None:
        dx = next_pos.x - self._position.x
        dy = next_pos.y - self._position.y

        self._direction = Vector2D(dx, dy)

    def _get_new_direction(self, next_pos: Vector2D) -> Vector2D:
        dx = next_pos.x - self._position.x
        dy = next_pos.y - self._position.y

        return Vector2D(dx, dy)

