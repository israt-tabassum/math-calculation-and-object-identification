import unittest
from robot import MathRobot

class TestMathRobot(unittest.TestCase):
    def setUp(self):
        self.robot = MathRobot()

    def test_addition(self):
        self.assertEqual(self.robot.solve("add", 2, 3), 5)

    def test_division_by_zero(self):
        self.assertIn("Error", self.robot.solve("div", 10, 0))

    def test_subtraction(self):
        self.assertEqual(self.robot.solve("sub", 10, 4), 6)

    def test_area_rectangle(self):
        self.assertEqual(self.robot.solve("area_rectangle", 5, 3), 15)

    def test_area_circle(self):
        result = self.robot.solve("area_circle", 2)
        self.assertAlmostEqual(result, 12.56637, places=4)  # pi*2^2
   

if __name__ == "__main__":
    unittest.main()
