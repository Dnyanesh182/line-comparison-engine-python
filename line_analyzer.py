# UC2 – Calculate Line Length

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

    def display(self):
        print(f"Line from {self.start} to {self.end}")


# 🔹 Example Usage
if __name__ == "__main__":
    p1 = Point(1, 2)
    p2 = Point(4, 6)

    line = Line(p1, p2)

    line.display()
    print("Length of line:", line.calculate_length())