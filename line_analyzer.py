# UC6 – Support Multiple Lines (Collection)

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

    def __lt__(self, other):
        return self.calculate_length() < other.calculate_length()

    def __gt__(self, other):
        return self.calculate_length() > other.calculate_length()

    def __str__(self):
        return f"Length: {self.calculate_length()}"


# Example Usage
lines = [
    Line(Point(0, 0), Point(3, 4)),   # 5
    Line(Point(0, 0), Point(6, 8)),   # 10
    Line(Point(0, 0), Point(1, 1))    # ~1.41
]

longest = max(lines)
shortest = min(lines)

print("Longest Line:", longest)
print("Shortest Line:", shortest)