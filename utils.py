import os


def draw_line(char="-", length=100):
    print(char * length)


def get_valid_number(prompt, min_val, max_val, is_int=True):
    """Prompts the user for a number within [min_val, max_val] until valid input is given."""
    while True:
        number = input(prompt)
        number = number.strip()
        if is_int:
            if (number.startswith("-") and number.removeprefix("-").isdigit()) or number.isdigit():
                number = int(number)
                if min_val <= number <= max_val:
                    return number
                else:
                    print(f"Error: Please enter an integer between {min_val} and {max_val}!")
            else:
                print("Error: Invalid input! Please enter a valid number.")

        else:
            if (number.startswith("-") and number.removeprefix("-").replace(".", "", 1).isdigit()) or number.replace(
                    ".", "", 1).isdigit():
                number = float(number)
                if min_val <= number <= max_val:
                    return number
                else:
                    print(f"Error: Please enter a number between {min_val} and {max_val}!")
            else:
                print("Error: Invalid input! Please enter a valid number.")


def clear_screen():
    """Clears the terminal screen based on the operating system."""
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    """Pauses execution until the user presses 'Enter'."""
    input("Press 'Enter' to continue...")
