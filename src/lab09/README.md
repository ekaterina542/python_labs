# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

## задание A - реализация функции хранилища и CRUD (group.py)
```python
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

```

### `ensure_storage(path)` — преобразует путь в объект Path с помощью pathlib. метод mkdir() создаёт необходимые папки, а exist_ok=True позволяет не выдавать ошибку, если они уже существуют. если файл отсутствует, он открывается в режиме записи, после чего с помощью csv.writer записывается строка заголовка.
load_students(path) — сначала вызывает ensure_storage(), затем открывает CSV-файл и создаёт csv.DictReader, который читает строки в виде словарей, где ключами являются названия столбцов. проверяет заголовок и наличие лишних колонок. каждую строку передаёт в student_from_dict(), которая преобразует GPA в float и проверяет данные. полученные записи добавляются в список, который возвращается в конце функции.

### `save_students(path, students)` — преобразует путь в Path, при необходимости создаёт папки и проверяет все записи с помощью validate_student(). затем открывает файл в режиме записи и создаёт csv.DictWriter с полями STUDENT_FIELDS. метод writeheader() записывает заголовок, а writerows() записывает весь список студентов.
add_student(path, student) — проверяет новую запись с помощью validate_student(), загружает существующих студентов через load_students(), добавляет копию словаря методом append() и сохраняет обновлённый список через save_students().

### `list_students(path, sort_by=None)` — загружает студентов и проверяет параметр сортировки. для сортировки использует встроенную функцию sorted() с параметром key и lambda. при сортировке по ФИО используется lower() для сравнения без учёта регистра, а при сортировке по GPA сравниваются числовые значения. функция возвращает новый отсортированный список, не изменяя исходный.
find_students(path, substr) — загружает список студентов, приводит поисковую строку к нижнему регистру с помощью lower() и проверяет, содержится ли она в ФИО каждого студента. для поиска используется list comprehension, который создаёт новый список только из подходящих записей.

### `remove_student(path, fio)` — загружает список и с помощью list comprehension создаёт новый список без студентов с указанным ФИО. количество удалённых записей вычисляется как разница между длинами исходного и нового списков. затем обновлённый список сохраняется, а количество удалений возвращается.
update_student(path, fio, **fields) — с помощью **fields принимает изменяемые поля в виде именованных аргументов. множество set() используется для проверки, нет ли неизвестных полей. после загрузки списка функция перебирает студентов через enumerate(), чтобы получить индекс и запись. найденный словарь копируется методом copy(), обновляется через update(), затем проверяется и преобразуется с помощью student_from_dict(). обновлённая запись заменяет старую по индексу, после чего весь список сохраняется. возвращает True, если студент найден, и False, если такого ФИО нет.

## задание B - реализация CLI (cli_students.py)
```python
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

```

### `create_parser()` 
создаёт объект `ArgumentParser` из библиотеки `argparse`, который отвечает за обработку аргументов командной строки. с помощью `add_argument()` добавляет параметр `--db`, а через `add_subparsers()` создаёт отдельные подкоманды. для каждой команды создаётся свой парсер и добавляются необходимые аргументы. параметр `required=True` заставляет пользователя указать подкоманду, а `choices` ограничивает возможные значения сортировки. для подкоманд также добавляется параметр `--db`, чтобы его можно было указывать после названия команды. функция возвращает готовый парсер.

### `main()` 
вызывает `parse_args()` для получения аргументов командной строки и проверяет значение `args.command`. с помощью условных конструкций `if/elif` определяет, какую операцию выполнять. при добавлении создаёт словарь и преобразует его в запись студента через `student_from_dict()`. при обновлении с помощью словаря и list comprehension собирает только те поля, которые были переданы пользователем. функции CRUD импортируются из `group.py` и вызываются с указанным путём к базе. вывод студентов форматируется через `format_student()`. блок `try/except` перехватывает ошибки, выводит сообщение в stderr через `print()` с параметром `file=sys.stderr` и возвращает код `1`. при успешном выполнении возвращается `0`.

## результаты лабораторной работы
в ходе выполнения лабораторной работы была создана простая база данных студентов на основе CSV-файла.
реализованы функции для добавления, просмотра, поиска, обновления и удаления записей. также добавлена возможность сортировки студентов по ФИО и GPA.
для работы с базой данных создана консольная утилита на основе `argparse` с командами `add`, `list`, `find`, `remove` и `update`.
проверена обработка некорректных данных: при попытке добавить студента с GPA выше 5 программа выводит ошибку и не сохраняет запись в файл.
все основные операции CRUD успешно протестированы.

## проверки
### 1. просмотр судентов с помощью команды `python3 -m src.lab09.cli_students list`


<img width="514" height="25" alt="вывод списка" src="https://github.com/user-attachments/assets/7ce7a7c6-c019-4862-8464-ab81679a6be4" />


csv файл
```
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
```
### 2. добавление студента с помощью команды `python3 -m src.lab09.cli_students add --fio "Петров Петр" --birthdate 2007-05-15 --group "БИВТ-26-6-1" --gpa 4.7`


<img width="965" height="24" alt="добавление студента" src="https://github.com/user-attachments/assets/0af73a4e-8579-4529-84cb-507392a2a1ec" />


csv файл
```
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
Петров Петр, 2007-05-15, БИВТ-26-6-1,4.7
```

### 3. сортировка по GPA с помощью команды `python3 -m src.lab09.cli_students list --sort gpa`


<img width="597" height="38" alt="сортировка гпа" src="https://github.com/user-attachments/assets/5c43f554-f0df-4999-bf45-f0eebac9e037" />


### 4. поиск студента с помощью команды `python3 -m src.lab09.cli_students find --q "Петр"`


<img width="580" height="25" alt="поиск" src="https://github.com/user-attachments/assets/90fca571-c3bf-45c0-904d-45d12844a649" />


### 5. обновление GPA с помощью команды `python3 -m src.lab09.cli_students update --fio "Петров Петр" --gpa 4.9`


<img width="704" height="26" alt="обновление" src="https://github.com/user-attachments/assets/4b3552b1-0297-4ef0-8d4f-c5c0a240a182" />


csv файл
```
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
Петров Петр, 2007-05-15, БИВТ-26-6-1,4.7
```

### 6. удаление студента с помощью команды `python3 -m src.lab09.cli_students remove --fio "Петров Петр"`


<img width="670" height="26" alt="удаление" src="https://github.com/user-attachments/assets/c97cf6f3-53eb-4eb1-84e9-1668b89f4b36" />


csv файл
```
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
```

### итоговый csv
```
fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
```


