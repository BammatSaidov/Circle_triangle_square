from abc import ABC, abstractmethod

class Shape(ABC):
    """Базовый класс для всех фигур"""

    @abstractmethod
    def area(self) -> float:
        """Вычислить площадь фигуры"""
        pass
