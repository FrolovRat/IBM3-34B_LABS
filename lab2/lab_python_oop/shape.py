from abc import ABC, abstractmethod

import webcolors


class Shape(ABC):

    KIND = "Геометрический объект"  

    def __init__(self, color):
        self.color = color

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        if not isinstance(value, str):
            raise TypeError("Код цвета должен быть строкой")
        try:
            self.__color = webcolors.normalize_hex(value)
        except ValueError:
            raise ValueError("«{}» не является кодом цвета вида #RRGGBB".format(value))

    def color_name(self):
        try:
            return webcolors.hex_to_name(self.color)
        except ValueError:
            return "без названия"

    @staticmethod
    def check_number(value, what):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("{}: требуется число".format(what))

    @staticmethod
    def fmt(value):
        value = round(value, 3)
        if value == int(value):
            return str(int(value))
        return str(value)

    def characteristics(self):
        return [
            ["Вид", self.KIND],
            ["Код цвета", self.color],
            ["Название цвета", self.color_name()],
            ["Длина", self.fmt(self.length())],
        ]

    def show(self):
        print(self)
        for name, value in self.characteristics():
            print("  {:<16} {}".format(name, value))

    @abstractmethod
    def length(self):
        pass

    @abstractmethod
    def move(self, distance, angle=0):
        pass

    def __str__(self):
        return "{} цвета {}".format(self.KIND, self.color)
