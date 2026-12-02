class Student:
    def __init__(self, name: str, student_id) -> None:
        self.name = name
        self.student_id = student_id
        self.grades: list[int] = []

    def add_grade(self, grade_int: int):
        self.grades.append(grade_int)

    def get_average(self):
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        return f'ID: {self.student_id} - {self.name} has a grade average of {self.get_average()}'


student_1 = Student('Lewis', 1 )
student_1.add_grade(86)
student_1.add_grade(76)
student_1.add_grade(46)
student_1.add_grade(98)
print(student_1.display_info())
