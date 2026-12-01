from datetime import datetime

import student_utils
from student_utils import calculate_average


def enter_grades():
    grades = []
    print("Enter grades from 0 to 100. Press Enter on a blank line when finished.")

    while True:
        value = input("Grade: ").strip()
        if not value:
            break

        try:
            grade = float(value)
            if not 0 <= grade <= 100:
                print("Grade must be between 0 and 100. Try again.")
                continue
        except ValueError:
            print("Please enter a valid number. Try again.")
            continue

        grades.append(grade)

    return grades


def main():
    grades = enter_grades()
    if not grades:
        print("No grades entered; no report to display.")
        return

    print("\nStudent Grade Report")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Average: {calculate_average(grades):.2f}")
    print(f"Highest: {student_utils.get_highest_grade(grades):.2f}")
    print(f"Lowest: {student_utils.get_lowest_grade(grades):.2f}")
    print(f"Status: {student_utils.get_pass_fail_status(grades)}")


if __name__ == "__main__":
    main()