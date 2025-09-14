import math
import pytest
from shapes.circle import Circle

def test_circle_area():
    c = Circle(1)
    assert math.isclose(c.area(), math.pi, rel_tol=1e-9)

def test_circle_zero_radius():
    c = Circle(0)
    assert c.area() == 0

def test_circle_negative_radius():
    with pytest.raises(ValueError):
        Circle(-5)
