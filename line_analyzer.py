# UC4 – Compare Greater / Less

import math


class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"


class Line:
    def __init__(self, start: Point, end: Point):
        self.start = start
        self.end = end

    def calculate_length(self) -> float:
        return math.sqrt(
            (self.end.x - self.start.x) ** 2 +
            (self.end.y - self.start.y) ** 2
        )

    def __eq__(self, other):
        if not isinstance(other, Line):
            return NotImplemented
        return self.calculate_length() == other.calculate_length()

    def __lt__(self, other):
        if not isinstance(other, Line):
            return NotImplemented
        return self.calculate_length() < other.calculate_length()

    def __gt__(self, other):
        if not isinstance(other, Line):
            return NotImplemented
        return self.calculate_length() > other.calculate_length()

    def display(self):
        print(f"Line from {self.start} to {self.end}")


# 🔹 Example Usage
if __name__ == "__main__":
    line1 = Line(Point(0, 0), Point(3, 4))   # length = 5
    line2 = Line(Point(0, 0), Point(6, 8))   # length = 10

    print("Line1 Length:", line1.calculate_length())
    print("Line2 Length:", line2.calculate_length())

    print("Line1 < Line2:", line1 < line2)
    print("Line1 > Line2:", line1 > line2)