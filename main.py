from utils import draw_line, get_valid_number, clear_screen, pause
from grade_service import EXAM_WEIGHTS, load_grades, save_grades, reset_grades, calculate_average


def display_grades(grades):
    """Displays all exams, their weights, and current grades in a formatted table."""
    draw_line(length=70)
    print(f"{"Exam":<25} {"Weight":<15} {"Grade":<20}")
    draw_line(length=70)

    for exam, weight in EXAM_WEIGHTS.items():
        weight_str = f"%{round(weight * 100)}"
        grade_str = f"{grades[exam]}" if exam in grades else "Not entered"
        print(f"{exam:<25} {weight_str:<15} {grade_str:<20}")

    draw_line(length=70)
    total_score = calculate_average(grades)
    print(f"Current Score: {total_score:.2f}")
    draw_line(length=70)


def enter_grades(grades):
    """Allows the user to enter grades either in bulk or for a single exam."""
    draw_line(length=70)
    print("Please select one of the modes specified below:")
    print("1. Enter all grades (Bulk)")
    print("2. Enter / Update a single grade")
    draw_line(length=70)
    mode = get_valid_number("Select Mode: ", 1, 2, True)
    draw_line(length=70)

    if mode == 1:
        for exam in EXAM_WEIGHTS:
            score = get_valid_number(f"Enter grade for {exam}: ", 0, 100, False)
            grades[exam] = score
    else:
        exams = list(EXAM_WEIGHTS.keys())
        for sequence_number, exam in enumerate(exams, start=1):
            print(f"{sequence_number}. {exam}")
        draw_line(length=70)
        choice = get_valid_number("Select exam: ", 1, len(exams), True)
        selected_exam = exams[choice - 1]
        draw_line(length=70)
        score = get_valid_number(f"Enter grade for {selected_exam}: ", 0, 100, False)
        grades[selected_exam] = score

    save_grades(grades)
    draw_line(length=70)
    print("Grades saved successfully!")
    draw_line(length=70)


def main():
    """Main entry point of the YTÜ P4 Grade Calculator CLI application."""
    grades = load_grades()

    while True:
        clear_screen()
        draw_line(length=70)
        print(f"{"YTÜ P4 GRADE CALCULATOR":^70}")
        draw_line(length=70)
        print("1. View Grades & Average")
        print("2. Enter / Update Grades")
        print("3. Reset All Grades")
        print("4. Exit")
        draw_line(length=70)

        choice = get_valid_number("Select option: ", 1, 4, True)

        match choice:
            case 1:
                clear_screen()
                display_grades(grades)
                pause()
            case 2:
                clear_screen()
                enter_grades(grades)
                pause()
            case 3:
                grades = reset_grades()
                draw_line(length=70)
                print("All grades have been reset.")
                draw_line(length=70)
                pause()
            case 4:
                draw_line(length=70)
                print("Exiting...")
                draw_line(length=70)
                break


if __name__ == "__main__":
    main()
