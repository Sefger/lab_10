from datetime import date


class Project:
    def __init__(self, name: str, start: date, end: date) -> None:
        self.name = name
        self.start = start
        self.end = end

    def __str__(self) -> str:
        return f"{self.name} ({self.start} .. {self.end})"