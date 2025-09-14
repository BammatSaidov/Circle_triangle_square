import math
import pytest
from shapes.triangle import Triangle

def test_triangle_area():
    t = Triangle(3, 4, 5)
    assert math.isclose(t.area(), 6.0, rel_tol=1e-9)

def test_triangle_right():
    t = Triangle(3, 4, 5)
    assert t.is_right()

def test_triangle_not_right():
    t = Triangle(2, 2, 3)
    assert not t.is_right()

def test_triangle_invalid_sides():
    with pytest.raises(ValueError):
        Triangle(1, 2, 10)
