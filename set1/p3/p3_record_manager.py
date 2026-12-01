def add_student(students, student_keys):
    name = input("Student name to add: ").strip()
    if not name:
        print("Name cannot be blank.")
        return

    key = name.casefold()
    if key in student_keys:
        print(f"{name} is already in the records.")
        return

    students.append(name)
    student_keys.add(key)
    print(f"Added {name}.")


def remove_student(students, student_keys):
    name = input("Exact student name to remove: ").strip()
    key = name.casefold()

    if key not in student_keys:
        print(f"{name or 'That name'} was not found.")
        return

    for student in students:
        if student.casefold() == key:
            students.remove(student)
            break

    student_keys.remove(key)
    print(f"Removed {name}.")


def search_students(students):
    query = input("Search name: ").strip().casefold()
    if not query:
        print("Search cannot be blank.")
        return

    matches = [student for student in students if query in student.casefold()]
    if matches:
        print("Matches:")
        for student in sorted(matches, key=str.casefold):
            print(f"- {student}")
    else:
        print("No matching students found.")


def display_students(students):
    ordered_students = sorted(students, key=str.casefold)
    print(f"\nStudents ({len(ordered_students)} total)")
    if not ordered_students:
        print("No students in the records.")
        return

    for number, student in enumerate(ordered_students, start=1):
        print(f"{number}. {student}")


def main():
    students = []
    student_keys = set()

    while True:
        print("\nStudent Record Manager")
        print("1. Add student")
        print("2. Remove student")
        print("3. Search students")
        print("4. Display all students")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students, student_keys)
        elif choice == "2":
            remove_student(students, student_keys)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            display_students(students)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Select 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()