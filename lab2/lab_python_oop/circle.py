import math

from lab_python_oop.point import Point


class Circle(Point):
    # Окружность: центр задаётся координатами родителя-точки, дополнительно хранится радиус

    KIND = "Окружность"  # атрибут класса: название вида
    ANCHOR = "Центр"     # атрибут класса: опорная точка окружности — её центр

    def __init__(self, x, y, radius, color="#000000"):
        # конструктор: центр и цвет передаются в конструктор родителя
        super().__init__(x, y, color)
        self.radius = radius

    @property
    def radius(self):
        # радиус окружности
        return self.__radius

    @radius.setter
    def radius(self, value):
        # радиус: число больше нуля
        self.check_number(value, "Радиус")
        if value <= 0:
            raise ValueError("Радиус должен быть больше нуля")
        self.__radius = value

    def length(self, angle=360):
        # перегрузка метода родителя length(): без аргумента — длина всей окружности,
        # с аргументом angle — длина дуги с центральным углом angle градусов
        self.check_number(angle, "Угол")
        if angle <= 0 or angle > 360:
            raise ValueError("Угол дуги должен быть больше 0 и не больше 360")
        return 2 * math.pi * self.radius * angle / 360

    def area(self):
        # площадь круга, ограниченного окружностью
        return math.pi * self.radius ** 2

    def characteristics(self):
        # характеристики родителя, дополненные радиусом и площадью
        return super().characteristics() + [["Радиус", self.fmt(self.radius)],
                                            ["Площадь круга", self.fmt(self.area())]]

    def __str__(self):
        # строковое представление окружности
        return "Окружность с центром {} радиусом {} цвета {}".format(self.coords(), self.fmt(self.radius), self.color)
