import webcolors

from lab_python_oop.point import Point
from lab_python_oop.segment import Segment
from lab_python_oop.circle import Circle

N = 25  # номер варианта по списку группы

MENU = """
Выберите тип объекта для демонстрации:
1 — точка (Point)
2 — отрезок (Segment)
3 — окружность (Circle)
4 — все объекты (полиморфизм)
0 — выход"""


def make_point():
    return Point(N, 0, "#FF0000")


def make_segment():
    return Segment(0, 0, 15, 20, "#0000FF")


def make_circle():
    return Circle(0, 0, N, "#008000")


def try_set(obj, name, bad_value):
    # попытка записать недопустимое значение в свойство — сеттер должен отказать
    try:
        setattr(obj, name, bad_value)
    except (TypeError, ValueError) as e:
        print("{} = {!r} -> ошибка: {}".format(name, bad_value, e))


def demo_common(obj):
    # методы базового класса, общие для всех объектов
    obj.show()
    print("Длина: {}".format(obj.fmt(obj.length())))
    obj.move(N)
    print("После move({}): {}".format(N, obj))
    obj.move(10, 90)
    print("После move(10, 90): {}".format(obj))
    try:
        obj.move(-5)
    except ValueError as e:
        print("move(-5) -> ошибка:", e)
    try_set(obj, "color", "#12345G")
    try_set(obj, "x", "abc")


def demo_point():
    p = make_point()
    demo_common(p)
    p.color = webcolors.name_to_hex("orange")
    print("Цвет по названию orange (webcolors.name_to_hex): {}, название по коду: {}".format(p.color, p.color_name()))
    print("Расстояние до начала координат: {}".format(p.fmt(p.distance_to(Point(0, 0)))))


def demo_segment():
    s = make_segment()
    demo_common(s)
    print("Переопределённый move(): сдвинулись оба конца, длина не изменилась: {}".format(s.fmt(s.length())))
    m = s.midpoint()
    print("Середина отрезка:", m)
    try_set(s, "y2", None)


def demo_circle():
    c = make_circle()
    demo_common(c)
    print("Перегрузка length(angle):")
    print("  длина окружности length():   {}".format(c.fmt(c.length())))
    print("  длина дуги 90° length(90):   {}".format(c.fmt(c.length(90))))
    print("Площадь круга: {}".format(c.fmt(c.area())))
    print("move() не переопределён: сдвинулся центр, радиус прежний: {}".format(c.fmt(c.radius)))
    try_set(c, "radius", 0)
    try:
        c.length(400)
    except ValueError as e:
        print("length(400) -> ошибка:", e)


def demo_all():
    # полиморфизм: одни и те же вызовы length() и move() для объектов разных классов
    for obj in [make_point(), make_segment(), make_circle()]:
        before = str(obj)
        obj.move(N, 45)
        print("{}\n  длина {}, после move({}, 45): {}".format(before, obj.fmt(obj.length()), N, obj))


def main():
    while True:
        print(MENU)
        choice = input("Ваш выбор: ")
        if choice == "1":
            demo_point()
        elif choice == "2":
            demo_segment()
        elif choice == "3":
            demo_circle()
        elif choice == "4":
            demo_all()
        elif choice == "0":
            break
        else:
            print("Нет такого пункта, повторите выбор")


if __name__ == "__main__":
    main()
