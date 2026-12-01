class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, I am {self.name}, age {self.age}.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(
            f"I am student {self.name} (ID: {self.student_id}), "
            f"studying {self.course}."
        )


class Teacher(Person):
    def __init__(self, name, age, subject, room):
        super().__init__(name, age)
        self.subject = subject
        self.room = room

    def introduce(self):
        print(f"I am teacher {self.name}; I teach {self.subject} in room {self.room}.")


def main():
    people = [
        Student("Mika Torres", 19, "S1001", "Computer Science"),
        Teacher("Alex Morgan", 36, "Programming", "B204"),
        Student("Eli Navarro", 20, "S1002", "Information Technology"),
    ]

    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Student and Teacher inherit the shared name and age attributes from Person by calling super().__init__().
# Each child class overrides introduce() to describe its own role and additional information.
# The people list contains different object types, but the same introduce() call works for every object.
# This is polymorphism: the method behavior depends on the object's class.