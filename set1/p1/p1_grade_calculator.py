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


def calculate_average(grades):
    return sum(grades) / len(grades) if grades else None


def get_highest_grade(grades):
    return max(grades) if grades else None


def get_lowest_grade(grades):
    return min(grades) if grades else None


def get_pass_fail_status(grades):
    average = calculate_average(grades)
    if average is None:
        return None
    return "PASS" if average >= 75 else "FAIL"


def display_results(grades):
    if not grades:
        print("No grades entered yet.")
        return

    print(f"Average: {calculate_average(grades):.2f}")
    print(f"Highest: {get_highest_grade(grades):.2f}")
    print(f"Lowest: {get_lowest_grade(grades):.2f}")
    print(f"Status: {get_pass_fail_status(grades)}")


def main():
    grades = []

    while True:
        print("\nStudent Grade Calculator")
        print("1. Enter grades")
        print("2. View results")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            grades = enter_grades()
            print(f"Saved {len(grades)} grade(s).")
        elif choice == "2":
            display_results(grades)
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Select 1, 2, or 3.")


if __name__ == "__main__":
    main()
