import pytest
from shapes import Circle, Rectangle

# 1. Тесты для класса Circle

@pytest.mark.parametrize("radius", [1, 2.5, 10])
def test_circle_creation_success(radius):
    circle = Circle(radius)
    assert circle.radius == radius

@pytest.mark.parametrize("radius", [0, -1, -5])
def test_circle_creation_exception(radius):
    with pytest.raises(ValueError, match="Radius must be positive."):
        Circle(radius)

@pytest.mark.parametrize("radius,expected_area,expected_perimeter", [
    (1, round(math.pi * 1 ** 2, 5), round(2 * math.pi * 1, 5)),
    (2.5, round(math.pi * 2.5 ** 2, 5), round(2 * math.pi * 2.5, 5)),
    (10, round(math.pi * 10 ** 2, 5), round(2 * math.pi * 10, 5)),
])
def test_circle_area_perimeter(radius, expected_area, expected_perimeter):
    circle = Circle(radius)
    assert round(circle.area(), 5) == expected_area
    assert round(circle.perimeter(), 5) == expected_perimeter

# 2. Тесты для класса Rectangle

@pytest.mark.parametrize("width, height", [
    (1, 2),
    (3.5, 4.5),
    (10, 20),
])
def test_rectangle_creation_success(width, height):
    rect = Rectangle(width, height)
    assert rect.width == width
    assert rect.height == height

@pytest.mark.parametrize("width, height", [
    (0, 5),
    (-1, 5),
    (5, 0),
    (5, -2),
])
def test_rectangle_creation_exception(width, height):
    with pytest.raises(ValueError, match="Width and height must be positive."):
        Rectangle(width, height)

@pytest.mark.parametrize("width, height, expected_area, expected_perimeter", [
    (2, 3, 6, 10),
    (4.5, 5.5, 24.75, 20),
    (10, 20, 200, 60),
])
def test_rectangle_area_perimeter(width, height, expected_area, expected_perimeter):
    rect = Rectangle(width, height)
    assert rect.area() == expected_area
    assert rect.perimeter() == expected_perimeter

# 3. Фикстура для объекта Circle

@pytest.fixture
def circle():
    return Circle(1)

def test_circle_fixture_area(circle):
    assert round(circle.area(), 5) == round(math.pi, 5)
    
    assert round(circle.perimeter(), 5) == round(2 * math.pi, 5)