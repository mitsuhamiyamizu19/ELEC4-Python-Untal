class Subject:
    def __init__(self, code, name):
        self.code = code
        self.name = name


class Student:
    def __init__(self, student_id, name, subject, grade):
        self.student_id = student_id
        self.name = name
        self.subject = subject
        self.__grade = None
        if not self.update_grade(grade):
            raise ValueError("Grade must be a number from 0 to 100.")

    def get_grade(self):
        return self.__grade

    def update_grade(self, grade):
        try:
            numeric_grade = float(grade)
        except (TypeError, ValueError):
            return False

        if not 0 <= numeric_grade <= 100:
            return False

        self.__grade = numeric_grade
        return True

    def update_information(self, name=None, subject=None, grade=None):
        if name is not None and not name.strip():
            return False
        if subject is not None and not isinstance(subject, Subject):
            return False
        if grade is not None and not self.update_grade(grade):
            return False

        if name is not None:
            self.name = name.strip()
        if subject is not None:
            self.subject = subject
        return True

    def display_information(self):
        print(
            f"{self.student_id}: {self.name} | {self.subject.code} {self.subject.name} "
            f"| Grade: {self.get_grade():.2f}"
        )


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        if not isinstance(student, Student) or student.subject is not self.subject:
            return False
        self.students.append(student)
        return True

    def list_students(self):
        print(f"\nSection {self.section_name} | {self.subject.name}")
        for student in self.students:
            student.display_information()


def main():
    subject = Subject("CS101", "Introduction to Programming")
    section = Section("BSIT-1A", subject)

    students = [
        Student("S1001", "Mika Torres", subject, 86),
        Student("S1002", "Eli Navarro", subject, 91),
        Student("S1003", "Sam Rivera", subject, 78),
    ]
    for student in students:
        section.add_student(student)

    print("Updating Eli Navarro's information...")
    students[1].update_information(name="Eli Navarro-Santos", grade=94)
    section.list_students()


if __name__ == "__main__":
    main()