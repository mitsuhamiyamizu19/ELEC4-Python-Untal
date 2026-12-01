def calculate_average(grades):
    return sum(grades) / len(grades) if grades else None


def get_pass_fail_status(grades):
    average = calculate_average(grades)
    if average is None:
        return None
    return "PASS" if average >= 75 else "FAIL"


def get_highest_grade(grades):
    return max(grades) if grades else None


def get_lowest_grade(grades):
    return min(grades) if grades else None