# YTÜ P4 Grade Calculator (CLI)

A modular command-line grade calculation application built in Python for tracking exam scores and computing weighted course averages for the Yıldız Technical University (YTÜ) School of Foreign Languages (YDYO) P4 preparatory program.

## Overview

Testing different grade scenarios across quizzes, midterms, writing/speaking assessments, and end-of-term exams takes repetitive manual math. This tool provides an interactive command-line interface that saves grades locally in `grades.txt`, validates user input safely, and calculates the weighted average immediately.

## Features

- **Weighted Average Calculation:** Computes the weighted score dynamically using configured YTÜ P4 assessment weights.
- **Bulk & Single-Grade Entry:** Enter all grades in sequence or update a single assessment score independently.
- **Persistent Local Storage (`grades.txt`):** Saves grades across sessions and reloads them safely while skipping empty or malformed lines.
- **Input Validation:** Checks numeric types and valid score ranges so invalid inputs never crash the program.
- **Rapid Reset:** Clears saved grades in one step for fast score-scenario testing.
- **Modular Structure:** Separates CLI interaction, grade calculation/persistence, and input/console utilities across clean files.

## Grading Weights (YTÜ P4)

Weighted averages are calculated using the assessment weights below (matching `EXAM_WEIGHTS` in `grade_service.py`):

| Assessment Component | Weight | Notes |
| :--- | :---: | :--- |
| End-of-Term Exam | 30% | End-of-term comprehensive exam |
| Quizzes | 20% | Combined quiz weight (10% + 10%) |
| Midterm Exam | 15% | Mid-term exam |
| Writing Portfolio | 15% | Writing portfolio grade |
| Speaking Exams | 10% | Speaking exam assessment |
| Speaking Circle | 5% | Speaking circle evaluation |
| CPG | 5% | Course performance grade |
| **Total** | **100%** | **Full weighted scale** |

> If grading weights change, update `EXAM_WEIGHTS` in `grade_service.py` so the calculation logic and documentation stay in sync.

## Project Structure

ytu-p4-grade-calculator/
├── main.py          # CLI menu loop, formatted tables, and user interaction flow
├── grade_service.py # Exam weights, weighted average calculation, and grades.txt read/write/reset
├── utils.py         # Input validation (get_valid_number) and console helpers
├── grades.txt       # Auto-generated local storage file for saved grades (not required in repo)
└── README.md        # Project documentation

## Getting Started

### Requirements

- **Python 3.10+** (uses `match` / `case` in `main.py`).
- No external packages required (uses the Python standard library).

### How to Run

1. Clone or download the repository:
   git clone https://github.com/tolgacakirci/ytu-p4-grade-calculator.git
   cd ytu-p4-grade-calculator

2. Run the application:
   python main.py

`grades.txt` is created or updated automatically when grades are entered or reset.

## Notes

- **No reset confirmation prompt:** Designed for quick, repeated scenario testing where fast resets save time.
- **Future improvements:** Add automated tests (`unittest` or `pytest`), target-score calculation, or object-oriented refactoring as the codebase grows.
-