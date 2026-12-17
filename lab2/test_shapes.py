import math
import unittest

from lab_python_oop.shape import Shape
from lab_python_oop.point import Point
from lab_python_oop.segment import Segment
from lab_python_oop.circle import Circle


class TestShape(unittest.TestCase):

    def test_abstract(self):
        with self.assertRaises(TypeError):
            Shape("#000000")

    def test_hierarchy(self):
        self.assertTrue(issubclass(Point, Shape))
        self.assertTrue(issubclass(Segment, Point))
        self.assertTrue(issubclass(Circle, Point))

    def test_color(self):
        p = Point(0, 0, "#FF0000")
        self.assertEqual(p.color, "#ff0000")
        self.assertEqual(p.color_name(), "red")
        p.color = "#123456"
        self.assertEqual(p.color_name(), "без названия")

    def test_bad_color(self):
        with self.assertRaises(ValueError):
            Point(0, 0, "#12345G")
        with self.assertRaises(TypeError):
            Point(0, 0, 255)

    def test_private(self):
        p = Point(1, 2)
        self.assertFalse(hasattr(p, "__x"))
        self.assertTrue(hasattr(p, "_Point__x"))
        self.assertTrue(hasattr(p, "_Shape__color"))


class TestPoint(unittest.TestCase):

    def test_length(self):
        self.assertEqual(Point(3, 4).length(), 0)

    def test_move(self):
        p = Point(25, 0)
        p.move(25)
        self.assertEqual((p.x, p.y), (50, 0))
        p.move(10, 90)
        self.assertAlmostEqual(p.x, 50)
        self.assertAlmostEqual(p.y, 10)

    def test_bad_move(self):
        with self.assertRaises(ValueError):
            Point(0, 0).move(-1)
        with self.assertRaises(TypeError):
            Point(0, 0).move("5")

    def test_distance(self):
        self.assertAlmostEqual(Point(0, 0).distance_to(Point(15, 20)), 25)

    def test_setter(self):
        with self.assertRaises(TypeError):
            Point(0, 0).x = "abc"


class TestSegment(unittest.TestCase):

    def setUp(self):
        self.s = Segment(0, 0, 15, 20, "#0000FF")

    def test_length(self):
        self.assertAlmostEqual(self.s.length(), 25)

    def test_move_overridden(self):
        self.assertIsNot(Segment.move, Point.move)
        self.s.move(25)
        self.assertEqual((self.s.x, self.s.y, self.s.x2, self.s.y2), (25, 0, 40, 20))
        self.assertAlmostEqual(self.s.length(), 25)

    def test_midpoint(self):
        m = self.s.midpoint()
        self.assertIsInstance(m, Point)
        self.assertEqual((m.x, m.y), (7.5, 10))


class TestCircle(unittest.TestCase):

    def setUp(self):
        self.c = Circle(0, 0, 25, "#008000")

    def test_length_overload(self):
        self.assertAlmostEqual(self.c.length(), 50 * math.pi)
        self.assertAlmostEqual(self.c.length(90), 12.5 * math.pi)
        with self.assertRaises(ValueError):
            self.c.length(400)

    def test_move_not_overridden(self):
        self.assertIs(Circle.move, Point.move)
        self.c.move(25)
        self.assertEqual((self.c.x, self.c.y, self.c.radius), (25, 0, 25))

    def test_area(self):
        self.assertAlmostEqual(self.c.area(), 625 * math.pi)

    def test_radius(self):
        with self.assertRaises(ValueError):
            self.c.radius = 0

    def test_str(self):
        self.assertEqual(str(self.c), "Окружность с центром (0, 0) радиусом 25 цвета #008000")


if __name__ == "__main__":
    unittest.main()
