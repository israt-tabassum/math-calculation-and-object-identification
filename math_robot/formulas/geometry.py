import math

class Geometry:
    def area_rectangle(self, length: float, width: float) -> float:
        return length * width

    def area_circle(self, radius: float) -> float:
        return math.pi * radius ** 2
