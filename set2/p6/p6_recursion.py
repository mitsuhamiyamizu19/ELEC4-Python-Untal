from functools import lru_cache


# Base case: 0! and 1! are 1. Recursive call: n * factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base cases: Fibonacci(0) is 0 and Fibonacci(1) is 1. Recursive call: add the two prior terms.
@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: the sum through 0 is 0. Recursive call: n + sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: an empty remainder has no match. Recursive call: search the remainder of the list.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_non_negative_integer(prompt, maximum=900):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Enter a whole number.")
            continue

        if 0 <= value <= maximum:
            return value
        print(f"Enter a number from 0 to {maximum}.")


def main():
    while True:
        print("\nRecursion Toolkit")
        print("1. Factorial")
        print("2. Fibonacci and first n terms")
        print("3. Sum from 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            number = read_non_negative_integer("Enter n (0-900): ")
            print(f"{number}! = {factorial(number)}")
        elif choice == "2":
            count = read_non_negative_integer("How many terms (0-900): ")
            terms = [fibonacci(index) for index in range(count)]
            print(f"Fibonacci({count}) = {fibonacci(count)}")
            print(f"First {count} term(s): {terms}")
        elif choice == "3":
            number = read_non_negative_integer("Enter n (0-900): ")
            print(f"Sum from 1 to {number} = {sum_numbers(number)}")
        elif choice == "4":
            items = [item.strip() for item in input("Enter comma-separated items: ").split(",")]
            target = input("Value to search for: ").strip()
            print(f"Found: {search(items, target)}")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Select 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()