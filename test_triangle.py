import unittest
from triangle import area, perimeter

class TriangleTestCase(unittest.TestCase):
    
    def test_area_zero(self):
        res = area(10, 0)
        self.assertEqual(res, 0)
    
    def test_area_normal(self):
        res = area(10, 5)
        self.assertEqual(res, 25)
    
    def test_perimeter_zero(self):
        res = perimeter(0, 0, 0)
        self.assertEqual(res, 0)
    
    def test_perimeter_normal(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)

if __name__ == "__main__":
    unittest.main()