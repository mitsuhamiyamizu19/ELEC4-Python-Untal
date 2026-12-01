import csv
from pathlib import Path


DATA_FILE = Path(__file__).with_name("students.txt")
FIELDS = ("student_id", "full_name", "course_section", "average")


def load_students():
    students = []

    try:
        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            for line_number, row in enumerate(csv.reader(file), start=1):
                if len(row) != len(FIELDS):
                    print(f"Skipping malformed record on line {line_number}.")
                    continue

                try:
                    average = float(row[3])
                except ValueError:
                    print(f"Skipping record with an invalid average on line {line_number}.")
                    continue

                if not 0 <= average <= 100:
                    print(f"Skipping record with an out-of-range average on line {line_number}.")
                    continue

                students.append(dict(zip(FIELDS, (row[0], row[1], row[2], average))))
    except FileNotFoundError:
        return []
    except (OSError, csv.Error) as error:
        print(f"Could not load student records: {error}")

    return students


def save_students(students):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for student in students:
            writer.writerow(
                (
                    student["student_id"],
                    student["full_name"],
                    student["course_section"],
                    f"{student['average']:.2f}",
                )
            )


def append_student(student):
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        csv.writer(file).writerow(
            (
                student["student_id"],
                student["full_name"],
                student["course_section"],
                f"{student['average']:.2f}",
            )
        )


def get_required_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank.")


def get_average(prompt, current=None):
    while True:
        value = input(prompt).strip()
        if not value and current is not None:
            return current

        try:
            average = float(value)
        except ValueError:
            print("Enter a number from 0 to 100.")
            continue

        if 0 <= average <= 100:
            return average
        print("Average must be from 0 to 100.")


def add_student(students):
    student_id = get_required_text("Student ID: ")
    if any(student["student_id"].casefold() == student_id.casefold() for student in students):
        print("That student ID already exists.")
        return

    student = {
        "student_id": student_id,
        "full_name": get_required_text("Full name: "),
        "course_section": get_required_text("Course/section: "),
        "average": get_average("General average (0-100): "),
    }

    try:
        append_student(student)
    except (OSError, csv.Error) as error:
        print(f"Could not save the new record: {error}")
        return

    students.append(student)
    print("Student record saved.")


def display_students(students):
    if not students:
        print("No student records found.")
        return

    print("\nStudent Records")
    for student in students:
        print(
            f"ID: {student['student_id']} | Name: {student['full_name']} | "
            f"Course/Section: {student['course_section']} | Average: {student['average']:.2f}"
        )
    print(f"Total records: {len(students)}")


def find_student(students, student_id):
    return next(
        (student for student in students if student["student_id"].casefold() == student_id.casefold()),
        None,
    )


def search_student(students):
    student_id = input("Student ID to search: ").strip()
    student = find_student(students, student_id)
    if student is None:
        print("Student ID not found.")
        return

    display_students([student])


def update_student(students):
    student_id = input("Student ID to update: ").strip()
    student = find_student(students, student_id)
    if student is None:
        print("Student ID not found.")
        return

    print("Press Enter to keep any current value.")
    updated = student.copy()
    updated["full_name"] = input(f"Full name [{student['full_name']}]: ").strip() or student["full_name"]
    updated["course_section"] = (
        input(f"Course/section [{student['course_section']}]: ").strip()
        or student["course_section"]
    )
    updated["average"] = get_average(
        f"General average [{student['average']:.2f}]: ", current=student["average"]
    )

    updated_students = [updated if record is student else record for record in students]
    try:
        save_students(updated_students)
    except (OSError, csv.Error) as error:
        print(f"Could not save the update: {error}")
        return

    students[:] = updated_students
    print("Student record updated.")


def main():
    students = load_students()
    print(f"Loaded {len(students)} student record(s).")

    while True:
        print("\nStudent Information File System")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by student ID")
        print("4. Update student information")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Select 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()