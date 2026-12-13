from ResearchAssociate import ResearchAssociate


class Institute:
    def __init__(self, name: str, address: str) -> None:
        self.name = name
        self.address = address
        self.staff: list[ResearchAssociate] = []

    def add_staff(self, associate: ResearchAssociate) -> None:
        if associate not in self.staff:
            self.staff.append(associate)
            associate.assign_to_institute(self)

    def __str__(self) -> str:
        return f"{self.name} ({self.address})"