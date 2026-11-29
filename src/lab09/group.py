import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student


HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADER)


def load_students(path):
    ensure_storage(path)
    students = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if tuple(reader.fieldnames or ()) != HEADER:
            raise ValueError("неверный заголовок CSV")

        for row in reader:
            if None in row:
                raise ValueError("в CSV есть лишние колонки")

            student = student_from_dict(row)
            students.append(student)

    return students


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    for student in students:
        validate_student(student)

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    validate_student(student)

    students = load_students(path)
    students.append(student.copy())
    save_students(path, students)


def list_students(path, sort_by=None):
    students = load_students(path)

    if sort_by is None:
        return students

    if sort_by == "fio":
        return sorted(students, key=lambda student: student["fio"].lower())

    if sort_by == "gpa":
        return sorted(students, key=lambda student: student["gpa"])

    raise ValueError("сортировка должна быть fio или gpa")


def find_students(path, substr):
    students = load_students(path)
    substr = substr.lower()

    return [student for student in students if substr in student["fio"].lower()]


def remove_student(path, fio):
    students = load_students(path)

    remaining = [
        student for student in students
        if student["fio"] != fio
    ]

    removed = len(students) - len(remaining)

    save_students(path, remaining)

    return removed


def update_student(path, fio, **fields):
    unknown_fields = set(fields) - set(STUDENT_FIELDS)

    if unknown_fields:
        raise KeyError(f"неизвестные поля: {unknown_fields}")

    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated = student.copy()
            updated.update(fields)

            updated = student_from_dict(updated)
            students[i] = updated

            save_students(path, students)
            return True

    return False
