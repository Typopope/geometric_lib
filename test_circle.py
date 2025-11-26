import unittest
import math
from circle import area, perimeter

class CircleTestCase(unittest.TestCase):
    
    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)
    
    def test_area_normal(self):
        res = area(5)
        self.assertAlmostEqual(res, math.pi * 25)
    
    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)
    
    def test_perimeter_normal(self):
        res = perimeter(5)
        self.assertAlmostEqual(res, 2 * math.pi * 5)

if __name__ == "__main__":
    unittest.main()