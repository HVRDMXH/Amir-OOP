from abc import ABC, abstractmethod
class Course(ABC):
    def __init__(self, title: str, duration: float, description: str = ""):
        self.title = title
        self.duration = duration
        self.description = description

    @abstractmethod  # ← ВНУТРИ класса, с отступом!
    def get_info(self) -> str:
        pass

    def __str__(self) -> str:  # ← ВНУТРИ класса, с отступом!
        return self.get_info()

class ProgrammingCourse(Course):
    def __init__(self, title: str, duration: float, description: str = "",
                 language: str = "", level: str = ""):
        super().__init__(title, duration, description)
        self.language = language
        self.level = level

    def get_info(self) -> str:

            return f"Курс по программированию: {self.title} - Язык: {self.language} - Уровень: {self.level} - {self.duration} - часов"
class DesignCourse(Course):
    def __init__(self, title: str, duration: float, description: str = "",
                 software: str = ""):
        super().__init__(title, duration, description)
        self.software = software

    def get_info(self) -> str:  # ← ровно 4 пробела (один уровень отступа)
        return f"Курс по дизайну: {self.title} - ПО: {self.software} - Длительность {self.duration} часов"


class Catalog:
    def __init__(self):
        self.courses = []  # только инициализация

    def add_course(self, course: Course) -> None:
        if isinstance(course, Course):
            self.courses.append(course)
        else:
            raise TypeError("Можно добавлять только объекты класса Course или его наследников")

    def show_all(self) -> None:  # ← ОТДЕЛЬНЫЙ метод
        for course in self.courses:
            print(course)

    def search(self, title: str) -> list:  # ← ОТДЕЛЬНЫЙ метод
        result = []
        for course in self.courses:
            if title.lower() in course.title.lower():
                result.append(course)
        return result  # ← ПОСЛЕ цикла, а не внутри него


catalog = Catalog()
if __name__ == "__main__":
    catalog = Catalog()

    prog = ProgrammingCourse(
        title="Python с нуля",
        duration=20,
        description="Изучение основ языка Python",
        language="Python",
        level="beginner"
    )

    design = DesignCourse(
        title="Основы дизайна интерфейсов",
        duration=15,
        description="Базовые принципы UI/UX",
        software="Figma"
    )

    # Добавим ещё один курс для демонстрации поиска
    prog_advanced = ProgrammingCourse(
        title="Python для продвинутых",
        duration=30,
        description="Продвинутые темы Python",
        language="Python",
        level="advanced"
    )

    catalog.add_course(prog)
    catalog.add_course(design)
    catalog.add_course(prog_advanced)

    print("Все курсы в каталоге:")
    catalog.show_all()

    print("\nПоиск курсов с 'Python':")
    python_courses = catalog.search("Python")
    for course in python_courses:
        print(course)