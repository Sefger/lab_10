from Employee import Employee
from Institute import Institute


class Faculty:
    def __init__(self, name: str) -> None:
        self.name = name
        self.dean: Employee | None = None
        self.institutes: list[Institute] = []

    def set_dean(self, dean: Employee) -> None:
        self.dean = dean

    def add_institute(self, institute: Institute) -> None:
        if institute not in self.institutes:
            self.institutes.append(institute)

    def print_summary(self) -> None:
        print(f"=== Факультет: {self.name} ===")
        dean_info = self.dean.get_role_summary() if self.dean else "не назначен"
        print(f"Декан: {dean_info}")
        for inst in self.institutes:
            print(f"  Кафедра: {inst}")