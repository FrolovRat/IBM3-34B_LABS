import math

from lab_python_oop.shape import Shape


class Point(Shape):
    # Точка на плоскости: координаты и код цвета

    KIND = "Точка"            # атрибут класса: название вида
    ANCHOR = "Координаты"     # атрибут класса: подпись опорной точки при выводе характеристик

    def __init__(self, x, y, color="#000000"):
        # конструктор: код цвета передаётся в конструктор базового класса
        super().__init__(color)
        self.x = x
        self.y = y

    @property
    def x(self):
        # координата x
        return self.__x

    @x.setter
    def x(self, value):
        # координата x: любое число
        self.check_number(value, "Координата x")
        self.__x = value

    @property
    def y(self):
        # координата y
        return self.__y

    @y.setter
    def y(self, value):
        # координата y: любое число
        self.check_number(value, "Координата y")
        self.__y = value

    @staticmethod
    def offset(distance, angle):
        # смещение по осям при перемещении на distance в направлении angle градусов
        Shape.check_number(distance, "Расстояние")
        Shape.check_number(angle, "Угол")
        if distance < 0:
            raise ValueError("Расстояние не может быть отрицательным")
        a = math.radians(angle)
        return round(distance * math.cos(a), 10), round(distance * math.sin(a), 10)

    def length(self):
        # у точки нет протяжённости, её длина равна нулю
        return 0

    def move(self, distance, angle=0):
        # перемещение точки на расстояние distance в направлении angle градусов от оси X
        dx, dy = self.offset(distance, angle)
        self.x = self.x + dx
        self.y = self.y + dy

    def distance_to(self, other):
        # расстояние до другой точки
        if not isinstance(other, Point):
            raise TypeError("Расстояние считается только до точки")
        return math.hypot(other.x - self.x, other.y - self.y)

    def coords(self):
        # координаты в виде строки (x, y)
        return "({}, {})".format(self.fmt(self.x), self.fmt(self.y))

    def characteristics(self):
        # характеристики родителя, дополненные координатами опорной точки
        return super().characteristics() + [[self.ANCHOR, self.coords()]]

    def __str__(self):
        # строковое представление точки
        return "Точка {} цвета {}".format(self.coords(), self.color)
