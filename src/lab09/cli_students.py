import argparse
import csv
import sys

from src.lab08.models import student_from_dict, format_student
from src.lab09.group import add_student, list_students, find_students, remove_student, update_student


def create_parser():
    parser = argparse.ArgumentParser(description="база данных студентов")
    parser.add_argument("--db", default="data/lab09/students.csv", help="путь к CSV-файлу",)

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="добавить студента")
    add_parser.add_argument("--fio", required=True)
    add_parser.add_argument("--birthdate", required=True)
    add_parser.add_argument("--group", required=True)
    add_parser.add_argument("--gpa", required=True)

    list_parser = subparsers.add_parser("list", help="показать студентов")
    list_parser.add_argument("--sort", choices=["fio", "gpa"])

    find_parser = subparsers.add_parser("find", help="найти студента")
    find_parser.add_argument("--q", required=True)

    remove_parser = subparsers.add_parser("remove", help="удалить студента")
    remove_parser.add_argument("--fio", required=True)

    update_parser = subparsers.add_parser("update", help="изменить данные студента")
    update_parser.add_argument("--fio", required=True)
    update_parser.add_argument("--gpa")
    update_parser.add_argument("--group")
    update_parser.add_argument("--birthdate")

    for command_parser in (add_parser, list_parser, find_parser, remove_parser,update_parser):
        command_parser.add_argument( "--db", default=argparse.SUPPRESS, help="путь к CSV-файлу")
    return parser

def main():
    parser = create_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            student = student_from_dict({"fio": args.fio, "birthdate": args.birthdate, "group": args.group, "gpa": args.gpa})
            add_student(args.db, student)
            print("студент добавлен")

        elif args.command == "list":
            students = list_students(args.db, args.sort)

            for student in students:
                print(format_student(student))

        elif args.command == "find":
            students = find_students(args.db, args.q)

            for student in students:
                print(format_student(student))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"удалено студентов: {count}")

        elif args.command == "update":
            fields = {key: value for key, value in {"gpa": args.gpa, "group": args.group, "birthdate": args.birthdate}.items() if value is not None}
            updated = update_student(args.db, args.fio, **fields)

            if updated:
                print("данные студента обновлены")
            else:
                print("студент не найден")

    except (ValueError, KeyError, OSError, csv.Error) as error:
        print(f"ошибка: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
