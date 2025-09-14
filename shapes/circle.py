import math
from .base import Shape

class Circle(Shape):
    """Класс для работы с кругом"""

    def __init__(self, radius: float):
        if radius < 0:
            raise ValueError("Радиус не может быть отрицательным")
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2
