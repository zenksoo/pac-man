class Vector2D:
    # directions
    def __init__(self, x: int = 0, y: int = 0):
        self.x = x
        self.y = y

    @classmethod
    def from_tuple(cls, vec: tuple[int, int]) -> "Vector2D":
        return Vector2D(vec[0], vec[1])

    @staticmethod
    def zero():
        return Vector2D(0, 0)

    # for directions
    @staticmethod
    def up():
        return Vector2D(0, -1)

    @staticmethod
    def down():
        return Vector2D(0, 1)

    @staticmethod
    def right():
        return Vector2D(1, 0)

    @staticmethod
    def left():
        return Vector2D(-1, 0)

class Area2D:
    def __init__(self, area_width: int = 0, area_height: int = 0):
        self.area_width: int = area_width
        self.area_height: int = area_height

    def on_body_area_entred(self, area_pos: Vector2D, body_pos: Vector2D) -> bool:
        middle_x = self.area_width // 2
        middle_y = self.area_height // 2

        if (body_pos.x >= area_pos.x - middle_x and body_pos.x <= area_pos.x + middle_x and
            body_pos.y >= area_pos.y - middle_y and body_pos.y <= area_pos.y + middle_y):
            return True

        return False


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

