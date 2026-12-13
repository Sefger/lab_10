from Employee import Employee


class AdministrativeEmployee(Employee):
    def __init__(self, ss_no: int, name: str, email: str, position: str) -> None:
        super().__init__(ss_no, name, email)
        self.position = position

    def get_role_summary(self) -> str:
        return f"Административный сотрудник ({self.position}): {self.name} <{self.email}>"