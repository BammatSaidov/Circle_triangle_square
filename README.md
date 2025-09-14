# Circle_triangle_square
Shapes Library

Библиотека на Python для работы с простыми геометрическими фигурами.
Поддерживает вычисление площади круга и треугольника, а также проверку прямоугольности треугольника.

✨ Возможности

Площадь круга по радиусу

Площадь треугольника по трём сторонам (формула Герона)

Проверка, является ли треугольник прямоугольным

Единый интерфейс Shape для лёгкого добавления новых фигур

📂 Структура проекта
shapes/
│── setup.py
│── README.md
│── shapes/
│   ├── __init__.py
│   ├── base.py
│   ├── circle.py
│   ├── triangle.py
│── tests/
    ├── test_circle.py
    ├── test_triangle.py

⚙️ Установка

Клонировать проект:

git clone https://github.com/your-username/shapes.git
cd shapes


Установить библиотеку в режиме разработки:

py -3.11 -m pip install -e .

▶️ Использование
from shapes.circle import Circle
from shapes.triangle import Triangle

# Круг
c = Circle(5)
print("Площадь круга:", c.area())

# Треугольник
t = Triangle(3, 4, 5)
print("Площадь треугольника:", t.area())
print("Прямоугольный?", t.is_right())

🧪 Тесты

Убедитесь, что установлен pytest:

py -3.11 -m pip install pytest


Запуск тестов:

py -3.11 -m pytest tests/


Пример успешного запуска:

collected 7 items

tests/test_circle.py ...                                                                 [ 42%]
tests/test_triangle.py ....                                                              [100%]

7 passed in 0.03s
