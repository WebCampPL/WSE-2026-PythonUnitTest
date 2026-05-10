class Student:
    def __init__(self, id: int, first_name: str, last_name: str, birth_year: int):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.birth_year = birth_year
        self.grades = []
    def add_grade(self, grade: float):
        if 2.0 <= grade <= 5.0:
            self.grades.append(grade)
    def get_avg_grade(self) -> float:
        if len(self.grades) > 0:
            return round(sum(self.grades) / len(self.grades), 2)
        else:
            return 0.0
    def to_string(self) -> str:
        return (f"{self.first_name} {self.last_name} "
                f"Rok urodzenia: {self.birth_year} Średnia ocen: {self.get_avg_grade()}")
