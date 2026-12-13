from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ResearchAssociate import ResearchAssociate
    from Project import Project


class Participation:
    def __init__(self, researcher: "ResearchAssociate", project: "Project", hours: int) -> None:
        self.researcher = researcher
        self.project = project
        self.hours = hours