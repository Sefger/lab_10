class Course:
    def __init__(self, course_id: int, name: str, hours: float) -> None:
        self.id = course_id
        self.name = name
        self.hours = hours

    def __str__(self) -> str:
        return f"[{self.id}] {self.name} ({self.hours} ч/нед)"