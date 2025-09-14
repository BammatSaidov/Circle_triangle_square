import math
from .base import Shape

class Triangle(Shape):
    """Класс для работы с треугольником"""

    def __init__(self, a: float, b: float, c: float):
        # Проверка, что стороны могут образовать треугольник
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Стороны должны быть положительными числами")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Указанные стороны не образуют треугольник")

        self.a, self.b, self.c = a, b, c

    def area(self) -> float:
        """Площадь по формуле Герона"""
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def is_right(self, eps: float = 1e-9) -> bool:
        """Проверка, является ли треугольник прямоугольным"""
        sides = sorted([self.a, self.b, self.c])
        return abs(sides[0] ** 2 + sides[1] ** 2 - sides[2] ** 2) < eps
