import json

from src.lab08.models import student_to_dict, student_from_dict


def students_to_json(students, path):
    data = [student_to_dict(student) for student in students]

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def students_from_json(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of students")

    students = []

    for i, student in enumerate(data, 1):
        try:
            students.append(student_from_dict(student))
        except (ValueError, TypeError, KeyError) as error:
            raise ValueError(f"record {i}: {error}") from error

    return students
