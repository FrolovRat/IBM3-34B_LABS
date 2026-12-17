import math

from lab_python_oop.point import Point


class Segment(Point):
    # Отрезок: начало задаётся координатами родителя-точки, конец — собственными координатами

    KIND = "Отрезок"   # атрибут класса: название вида
    ANCHOR = "Начало"  # атрибут класса: опорная точка отрезка — его начало

    def __init__(self, x1, y1, x2, y2, color="#000000"):
        # конструктор: начало отрезка и цвет передаются в конструктор родителя
        super().__init__(x1, y1, color)
        self.x2 = x2
        self.y2 = y2

    @property
    def x2(self):
        # координата x конца отрезка
        return self.__x2

    @x2.setter
    def x2(self, value):
        # координата x конца: любое число
        self.check_number(value, "Координата x2")
        self.__x2 = value

    @property
    def y2(self):
        # координата y конца отрезка
        return self.__y2

    @y2.setter
    def y2(self, value):
        # координата y конца: любое число
        self.check_number(value, "Координата y2")
        self.__y2 = value

    def end(self):
        # конец отрезка в виде строки (x, y)
        return "({}, {})".format(self.fmt(self.x2), self.fmt(self.y2))

    def length(self):
        # длина отрезка — расстояние между его концами
        return math.hypot(self.x2 - self.x, self.y2 - self.y)

    def move(self, distance, angle=0):
        # переопределение метода родителя: смещается не только начало, но и конец отрезка
        super().move(distance, angle)
        dx, dy = self.offset(distance, angle)
        self.x2 = self.x2 + dx
        self.y2 = self.y2 + dy

    def midpoint(self):
        # середина отрезка — новый объект-точка того же цвета
        return Point((self.x + self.x2) / 2, (self.y + self.y2) / 2, self.color)

    def characteristics(self):
        # характеристики родителя, дополненные концом отрезка
        return super().characteristics() + [["Конец", self.end()]]

    def __str__(self):
        # строковое представление отрезка
        return "Отрезок от {} до {} цвета {}".format(self.coords(), self.end(), self.color)
