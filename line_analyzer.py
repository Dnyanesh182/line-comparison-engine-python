# UC10 – Advanced Geometry Features

import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Line:
    def __init__(self, start, end):
        if start.x == end.x and start.y == end.y:
            raise ValueError("Invalid Line: Start and End points cannot be same")
        self.start = start
        self.end = end

    def calculate_length(self):
        return math.sqrt(
            (self.end.x - self.start.x) ** 2 +
            (self.end.y - self.start.y) ** 2
        )

    def slope(self):
        dx = self.end.x - self.start.x
        dy = self.end.y - self.start.y

        if dx == 0:
            return float('inf')  # vertical line
        return dy / dx

    def is_parallel(self, other):
        return self.slope() == other.slope()

    def is_perpendicular(self, other):
        m1 = self.slope()
        m2 = other.slope()

        # Handle vertical & horizontal case
        if m1 == float('inf') and m2 == 0:
            return True
        if m2 == float('inf') and m1 == 0:
            return True

        return m1 * m2 == -1

    def __str__(self):
        return f"Line(length={self.calculate_length()}, slope={self.slope()})"


# 🔹 Example Usage
line1 = Line(Point(0, 0), Point(4, 4))   # slope = 1
line2 = Line(Point(1, 1), Point(5, 5))   # slope = 1 (parallel)
line3 = Line(Point(0, 0), Point(4, -4))  # slope = -1 (perpendicular)

print("Line1:", line1)
print("Line2:", line2)
print("Line3:", line3)

print("Line1 parallel Line2:", line1.is_parallel(line2))
print("Line1 perpendicular Line3:", line1.is_perpendicular(line3))