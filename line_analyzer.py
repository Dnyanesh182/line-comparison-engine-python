# UC7 – Add Iterator Support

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

    def __str__(self):
        return f"Length: {self.calculate_length()}"


class LineCollection:
    def __init__(self):
        self.lines = []
        self.index = 0

    def add_line(self, line):
        self.lines.append(line)

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index < len(self.lines):
            line = self.lines[self.index]
            self.index += 1
            return line
        else:
            raise StopIteration


# Example Usage
collection = LineCollection()
collection.add_line(Line(Point(0, 0), Point(3, 4)))
collection.add_line(Line(Point(0, 0), Point(6, 8)))
collection.add_line(Line(Point(0, 0), Point(1, 1)))

for line in collection:
    print(line)