# UC5 – Use Operator Overloading

import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Line:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def calculate_length(self):
        return math.sqrt(
            (self.end.x - self.start.x) ** 2 +
            (self.end.y - self.start.y) ** 2
        )

    def __eq__(self, other):
        return self.calculate_length() == other.calculate_length()

    def __gt__(self, other):
        return self.calculate_length() > other.calculate_length()

    def __lt__(self, other):
        return self.calculate_length() < other.calculate_length()


# Example Usage
line1 = Line(Point(0, 0), Point(3, 4))   # length = 5
line2 = Line(Point(0, 0), Point(6, 8))   # length = 10

print("line1 > line2:", line1 > line2)
print("line1 == line2:", line1 == line2)