from datetime import date
from AdministrativeEmployee import AdministrativeEmployee
from Course import Course
from Employee import Employee
from Faculty import Faculty
from Institute import Institute
from Lecturer import Lecturer
from Project import Project


def main() -> None:
    faculty = Faculty("Факультет компьютерных наук")
    institute = Institute("Кафедра программной инженерии", "Университетская пл., 1")
    faculty.add_institute(institute)

    lecturer = Lecturer(101, "Иван Петров", "petrov@uni.ru", "Проектирование ПО")
    admin = AdministrativeEmployee(102, "Анна Смирнова", "smirnova@uni.ru", "Методист")

    faculty.set_dean(lecturer)
    institute.add_staff(lecturer)

    course_name = input("Введите название курса: ").strip() or "Проектирование информационных систем"
    raw_hours = input("Введите часов в неделю: ").strip()
    try:
        hours = float(raw_hours)
    except ValueError:
        hours = 4.0

    course = Course(1, course_name, hours)
    lecturer.assign_course(course)

    project = Project("Университетская информационная система", date(2026, 9, 1), date(2027, 5, 31))
    lecturer.join_project(project, 80)

    print("\n--- Результат ---")
    faculty.print_summary()
    print(admin.get_role_summary())
    print(lecturer.get_role_summary())
    print("Курсы:", [str(c) for c in lecturer.courses])
    print("Всего сотрудников:", Employee.get_total_employees())


if __name__ == "__main__":
    main()