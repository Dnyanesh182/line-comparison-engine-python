# UC9 – Add Persistence (File/JSON)

import math
import json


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

    def to_dict(self):
        return {
            "start": {"x": self.start.x, "y": self.start.y},
            "end": {"x": self.end.x, "y": self.end.y}
        }

    @staticmethod
    def from_dict(data):
        start = Point(data["start"]["x"], data["start"]["y"])
        end = Point(data["end"]["x"], data["end"]["y"])
        return Line(start, end)

    def __str__(self):
        return f"Length: {self.calculate_length()}"


# 🔹 Save to JSON
def save_lines(lines, filename):
    with open(filename, "w") as f:
        json.dump([line.to_dict() for line in lines], f, indent=4)


# 🔹 Load from JSON
def load_lines(filename):
    with open(filename, "r") as f:
        data = json.load(f)
        return [Line.from_dict(item) for item in data]


# Example Usage
lines = [
    Line(Point(0, 0), Point(3, 4)),
    Line(Point(0, 0), Point(6, 8))
]

save_lines(lines, "lines.json")

loaded_lines = load_lines("lines.json")

print("Loaded Lines:")
for line in loaded_lines:
    print(line)