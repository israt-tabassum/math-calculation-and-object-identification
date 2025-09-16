from robot import MathRobot
from formulas.addition import Addition
from formulas.subtraction import Subtraction
from formulas.multiplication import Multiplication
from formulas.division import Division
from formulas.geometry import Geometry
from objective_identifications.object_identifier import ObjectIdentifier

def main():
    # ---- Object detection (ML model) ----
    obj_bot = ObjectIdentifier()
    detected = obj_bot.identify("images.jpeg")  # path to image
    print("Detected objects:", detected)

    # ---- MathRobot ----
    robot = MathRobot()
    print(robot.greet())

    print("5 + 3 =", robot.solve_add(5, 3))
    print("10 - 2 =", robot.solve_sub(10, 2))
    print("4 * 6 =", robot.solve_mul(4, 6))
    print("20 / 4 =", robot.solve_div(20, 4))
    print("Area of rectangle (5, 3) =", robot.solve_area_rectangle(5, 3))
    print("Area of circle (r=3) =", robot.solve_area_circle(3))


if __name__ == "__main__":
    main()
