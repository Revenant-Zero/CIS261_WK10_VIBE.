# Johnathan White
# CIS261
# WK 10 Vibe coding

"""
Student Grade Calculator
Data structure: Option A - list of dictionaries.
File format: name|id|test1|test2|test3|average|grade
"""

import os
from dataclasses import dataclass
from typing import List, Optional

DATA_FILE = "student_grades.txt"
DELIM = "|"


@dataclass
class Student:
    name: str
    id: str
    test1: float
    test2: float
    test3: float

    @property
    def average(self) -> float:
        return round((self.test1 + self.test2 + self.test3) / 3.0, 2)

    @property
    def grade(self) -> str:
        a = self.average
        if a >= 90:
            return "A"
        if a >= 80:
            return "B"
        if a >= 70:
            return "C"
        if a >= 60:
            return "D"
        return "F"

    def to_line(self) -> str:
        return DELIM.join([
            self.name,
            self.id,
            f"{self.test1:.2f}",
            f"{self.test2:.2f}",
            f"{self.test3:.2f}",
            f"{self.average:.2f}",
            self.grade,
        ])


def parse_student_line(line: str) -> Optional[Student]:
    parts = [p.strip() for p in line.split(DELIM)]
    if len(parts) != 7:
        return None
    name, sid, t1, t2, t3, _, _ = parts
    try:
        t1f, t2f, t3f = float(t1), float(t2), float(t3)
    except ValueError:
        return None
    return Student(name=name, id=sid, test1=t1f, test2=t2f, test3=t3f)


def load_records() -> List[Student]:
    if not os.path.exists(DATA_FILE):
        return []
    students: List[Student] = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as fh:
            for raw in fh:
                line = raw.strip()
                if not line:
                    continue
                s = parse_student_line(line)
                if s:
                    students.append(s)
    except OSError as exc:
        print(f"Error loading records from {DATA_FILE}: {exc}")
    return students


def save_records(students: List[Student]) -> None:
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as fh:
            for s in students:
                fh.write(s.to_line() + "\n")
        print(f"Student records saved to {DATA_FILE}.")
    except OSError as exc:
        print(f"Error saving records to {DATA_FILE}: {exc}")


def prompt_float(prompt_text: str) -> Optional[float]:
    while True:
        raw = input(prompt_text).strip()
        if not raw:
            print("Empty input — please enter a value or type ESC to cancel.")
            continue
        if raw.upper() == "ESC":
            return None
        try:
            v = float(raw)
        except ValueError:
            print("Invalid number. Enter a numeric score between 0 and 100.")
            continue
        if not (0 <= v <= 100):
            print("Score must be between 0 and 100.")
            continue
        return v


ROW_FMT = "{name:<20} | {id:<10} | {t1:>6} | {t2:>6} | {t3:>6} | {avg:>7} | {grade:>5}"


def print_header(title: str = "Student Records") -> None:
    print()
    print(title)
    print("=" * 84)
    print(ROW_FMT.format(
        name="Name", id="ID", t1="Test1", t2="Test2", t3="Test3", avg="Average", grade="Grade"
    ))
    print("-" * 84)


def print_student_row(s: Student) -> None:
    print(ROW_FMT.format(
        name=s.name[:20],
        id=s.id[:10],
        t1=f"{s.test1:.2f}",
        t2=f"{s.test2:.2f}",
        t3=f"{s.test3:.2f}",
        avg=f"{s.average:.2f}",
        grade=s.grade,
    ))


def add_student(students: List[Student]) -> None:
    print("\nAdd New Student Record (type ESC at any prompt to cancel)")
    name = input("Student name: ").strip()
    if not name or name.upper() == "ESC":
        print("Student entry canceled.")
        return
    sid = input("Student ID: ").strip()
    if not sid or sid.upper() == "ESC":
        print("Student entry canceled.")
        return
    scores = []
    for lbl in ("Test 1", "Test 2", "Test 3"):
        v = prompt_float(f"{lbl} score: ")
        if v is None:
            print("Student entry canceled.")
            return
        scores.append(v)
    s = Student(name=name, id=sid, test1=scores[0], test2=scores[1], test3=scores[2])
    students.append(s)
    print(f"Record added for {s.name}. Average: {s.average:.2f}, Grade: {s.grade}")


def display_students(students: List[Student]) -> None:
    if not students:
        print("No student records available.")
        return
    print_header("Student Records")
    for s in students:
        print_student_row(s)
    print("=" * 84)


def display_statistics(students: List[Student]) -> None:
    if not students:
        print("No student records available to calculate statistics.")
        return
    averages = [s.average for s in students]
    highest = max(averages)
    lowest = min(averages)
    cls_avg = sum(averages) / len(averages)
    print("\nClass Statistics")
    print("-" * 30)
    print(f"Highest average : {highest:.2f}")
    print(f"Lowest average  : {lowest:.2f}")
    print(f"Class average   : {cls_avg:.2f}")


def search_student(students: List[Student]) -> None:
    if not students:
        print("No student records available to search.")
        return
    q = input("Enter student name to search: ").strip()
    if not q or q.upper() == "ESC":
        print("Search canceled.")
        return
    ql = q.lower()
    matches = [s for s in students if ql in s.name.lower()]
    if not matches:
        print(f"No students found matching '{q}'.")
        return
    print_header(f"Search results for '{q}'")
    for s in matches:
        print_student_row(s)
    print("=" * 84)


def main() -> None:
    students = load_records()
    print("Student Grade Calculator")
    print("Type ESC at the menu prompt at any time to exit.")
    MENU = (
        "\nMenu\n"
        "1. Add new student record\n"
        "2. Display all student records\n"
        "3. Display class statistics\n"
        "4. Search for a student by name\n"
        "5. Save records\n"
        "ESC. Exit program\n"
    )
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        if not choice:
            continue
        if choice.upper() == "ESC":
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_records(students)
        else:
            print("Invalid option. Please choose 1-5 or ESC.")
    save_records(students)
    print("Exiting Student Grade Calculator. Goodbye!")


if __name__ == "__main__":
    main()
    