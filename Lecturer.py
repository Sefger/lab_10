from typing import TYPE_CHECKING
from ResearchAssociate import ResearchAssociate

if TYPE_CHECKING:
    from Course import Course


class Lecturer(ResearchAssociate):
    def __init__(self, ss_no: int, name: str, email: str, field_of_study: str) -> None:
        super().__init__(ss_no, name, email, field_of_study)
        self.courses: list["Course"] = []

    def assign_course(self, course: "Course") -> None:
        if course not in self.courses:
            self.courses.append(course)

    def get_weekly_teaching_hours(self) -> float:
        return sum(c.hours for c in self.courses)

    def get_role_summary(self) -> str:
        return (
            f"Преподаватель ({self.field_of_study}): {self.name}, "
            f"недельных часов по курсам: {self.get_weekly_teaching_hours()}"
        )