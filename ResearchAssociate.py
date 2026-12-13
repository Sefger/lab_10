from typing import TYPE_CHECKING
from Employee import Employee
from Participation import Participation

if TYPE_CHECKING:
    from Institute import Institute
    from Project import Project


class ResearchAssociate(Employee):
    def __init__(self, ss_no: int, name: str, email: str, field_of_study: str) -> None:
        super().__init__(ss_no, name, email)
        self.field_of_study = field_of_study
        self.institutes: list["Institute"] = []
        self.participations: list[Participation] = []

    def assign_to_institute(self, institute: "Institute") -> None:
        if institute not in self.institutes:
            self.institutes.append(institute)

    def join_project(self, project: "Project", hours: int) -> None:
        if hours > 0:
            self.participations.append(Participation(self, project, hours))

    def get_total_project_hours(self) -> int:
        return sum(p.hours for p in self.participations)

    def get_role_summary(self) -> str:
        return (
            f"Научный сотрудник ({self.field_of_study}): {self.name}, "
            f"часов в проектах: {self.get_total_project_hours()}"
        )