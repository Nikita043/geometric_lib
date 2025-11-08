import unittest
from square import area as square_area, perimeter as square_perimeter
from rectangle import area as rectangle_area, perimeter as rectangle_perimeter
from triangle import area as triangle_area, perimeter as triangle_perimeter
from circle import area as circle_area, perimeter as circle_perimeter


class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        result = square_area(0)
        self.assertEqual(result,0,"Нет, площадь квадрата должна быть равна 0")

    def test_area_usual(self):
        result = square_area(2)
        self.assertEqual(result,4,"Нет, площадь квадрата должна быть равна 4")
        
    def test_perimetr_zero(self):
        result = square_perimeter(0)
        self.assertEqual(result,0,"Нет, периметр квадрата должна быть равна 0")

    def test_perimeter_usual(self):
        result = square_perimeter(4)
        self.assertEqual(result,16,"Нет, периметр квадрата должна быть равна 16")
    
    def test_area_float(self):
        result = square_area(2.5)
        self.assertAlmostEqual(result,6.25,msg ="Нет, площадь квадрата должна быть равна 6.25")

# =====================================================================================================

class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        result = rectangle_area(0,5)
        self.assertEqual(result,0,"Нет, площадь прямоугольника должна быть равна 0")
        result = rectangle_area(5,0)
        self.assertEqual(result,0,"Нет, площадь прямоугольника должна быть равна 0")

    def test_area_usual(self):
        result = rectangle_area(2,6)
        self.assertEqual(result,12,"Нет, площадь прямоугольника должна быть равна 12")
        
    def test_perimetr_zero(self):
        result = rectangle_perimeter(0,2)
        self.assertEqual(result,4,"Нет, периметр прямоугольника должна быть равна 4")
        result = rectangle_perimeter(2,0)
        self.assertEqual(result,4,"Нет, периметр прямоугольника должна быть равна 4")

    def test_perimeter_usual(self):
        result = rectangle_perimeter(4,7)
        self.assertEqual(result,22,"Нет, периметр прямоугольника должна быть равна 22")
    
    def test_area_float(self):
        result = rectangle_area(2.5,9.2)
        self.assertAlmostEqual(result,23,msg = "Нет, площадь прямоугольника должна быть равна 23")

# =====================================================================================================

class TriangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        result = triangle_area(10,0)
        self.assertEqual(result,0,"Нет, площадь треугольника должна быть равна 0")
        result = triangle_area(0,10)
        self.assertEqual(result,0,"Нет, площадь треугольника должна быть равна 0")

    def test_area_usual(self):
        result = triangle_area(4,2)
        self.assertAlmostEqual(result,4,"Нет, площадь треугольника должна быть равна 4")
        
    def test_perimetr_zero(self):
        result = triangle_perimeter(0,5,6)
        self.assertEqual(result,11,"Нет, периметр треугольника должна быть равна 11")
        result = triangle_perimeter(5,0,6)
        self.assertEqual(result,11,"Нет, периметр треугольника должна быть равна 11")
        result = triangle_perimeter(6,5,0)
        self.assertEqual(result,11,"Нет, периметр треугольника должна быть равна 11")

    def test_perimeter_usual(self):
        result = triangle_perimeter(2,5,9)
        self.assertEqual(result,16,"Нет, периметр треугольника должна быть равна 16")
    
    def test_area_float(self):
        result = triangle_area(7.5,9.2)
        self.assertAlmostEqual(result,34.5,msg = "Нет, площадь треугольника должна быть равна 34.5")
        
# =====================================================================================================

class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        result = circle_area(0)
        self.assertEqual(result,0,"Нет, площадь круга должна быть равна 0")

    def test_area_usual(self):
        result = circle_area(5)
        self.assertAlmostEqual(result, 78.54, places=2, msg = "Нет, площадь круга должна быть равна 78.54")
        
    def test_perimetr_zero(self):
        result = circle_perimeter(0)
        self.assertEqual(result,0,"Нет, периметр круга должна быть равна 0")

    def test_perimeter_usual(self):
        result = circle_perimeter(7)
        self.assertAlmostEqual(result,43.98,places = 2,msg = "Нет, периметр круга должна быть равна 43.98")
    
    def test_area_float(self):
        result = circle_area(7.6)
        self.assertAlmostEqual(result,181.46,places = 2,msg = "Нет, периметр круга должна быть равна 181.46")
        