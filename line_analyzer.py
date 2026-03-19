# UC1 – Create Line Class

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

    def display(self):
        print(f"Line from {self.start} to {self.end}")


# Example Usage
if __name__ == "__main__":
    p1 = Point(1, 2)
    p2 = Point(4, 6)

    line = Line(p1, p2)
    line.display()