from abc import ABC, abstractmethod


class Employee(ABC):
    counter: int = 0

    def __init__(self, ss_no: int, name: str, email: str) -> None:
        self.ss_no = ss_no
        self.name = name
        self.email = email
        Employee.counter += 1

    @classmethod
    def get_total_employees(cls) -> int:
        return cls.counter

    @abstractmethod
    def get_role_summary(self) -> str:
        pass