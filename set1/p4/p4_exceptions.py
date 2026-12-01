def divide_numbers():
    try:
        first_number = float(input("First number: "))
        second_number = float(input("Second number: "))
        result = first_number / second_number
    except EOFError:
        print("Input ended during division.")
    except ValueError:
        print("Invalid number. Enter numeric values, such as 12 or 3.5.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print(f"Result: {result}")
    finally:
        print("Division operation finished.")


def open_file():
    try:
        filename = input("File name to open: ").strip()
        with open(filename, "r", encoding="utf-8") as file:
            contents = file.read()
    except EOFError:
        print("Input ended before a file name was provided.")
    except FileNotFoundError:
        print("File not found.")
    except PermissionError:
        print("Permission denied while opening the file.")
    except UnicodeDecodeError:
        print("The file is not readable as UTF-8 text.")
    except (OSError, ValueError) as error:
        print(f"Could not open that file: {error}")
    else:
        print("\nFile contents:")
        print(contents if contents else "(The file is empty.)")
    finally:
        print("File operation finished.")


def main():
    while True:
        print("\nSafe Menu Program")
        print("1. Divide two numbers")
        print("2. Open and display a text file")
        print("3. Exit")

        try:
            choice = input("Choose an option: ").strip()
        except EOFError:
            print("\nInput ended. Goodbye.")
            break

        if choice == "1":
            divide_numbers()
        elif choice == "2":
            open_file()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid menu choice. Select 1, 2, or 3.")


if __name__ == "__main__":
    main()