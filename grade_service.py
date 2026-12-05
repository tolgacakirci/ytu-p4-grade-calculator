import os

EXAM_WEIGHTS = {
    "Quiz 1": 0.10,
    "Quiz 2": 0.10,
    "Midterm": 0.15,
    "End-of-Term": 0.30,
    "Writing Portfolio": 0.15,
    "Speaking Circle": 0.05,
    "Speaking Exam": 0.10,
    "CPG": 0.05
}


def load_grades():
    """Loads saved grades from 'grades.txt' and returns them as a dictionary."""
    grades = {}
    if os.path.exists("grades.txt"):
        with open("grades.txt", "r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue
                try:
                    exam, score = line.strip().split(":")
                    exam = exam.strip()
                    if exam in EXAM_WEIGHTS:
                        grades[exam] = float(score)
                except ValueError:
                    continue

    return grades


def save_grades(grades):
    """Saves the given grades dictionary to 'grades.txt'."""
    with open("grades.txt", "w", encoding="utf-8") as file:
        for exam, score in grades.items():
            file.write(f"{exam}:{score}\n")


def reset_grades():
    """Clears all saved grades in 'grades.txt' and returns an empty dictionary."""
    grades = {}
    save_grades(grades)
    return grades


def calculate_average(grades):
    """Calculates the cumulative weighted average out of 100 based on entered grades."""
    total_score = 0.0
    for exam, weight in EXAM_WEIGHTS.items():
        if exam in grades:
            total_score += grades[exam] * weight
    return total_score
