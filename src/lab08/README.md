# ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация

## задание А - реализация модели Student (models.py)

```python
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("fio must be a non-empty string")

    if not isinstance(group, str) or not group.strip():
        raise ValueError("group must be a non-empty string")

    if not isinstance(birthdate, str):
        raise ValueError("birthdate must be a string")

    try:
        birthday = date.fromisoformat(birthdate)

        if birthday.isoformat() != birthdate:
            raise ValueError("birthdate must be a valid date in YYYY-MM-DD format")

    except ValueError:
        raise ValueError("birthdate must be a valid date in YYYY-MM-DD format")

    if birthday > date.today():
        raise ValueError("birthdate cannot be in the future")

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number")

    if not 0 <= gpa <= 5:
        raise ValueError("gpa must be between 0 and 5")

    return {"fio": fio.strip(), "birthdate": birthdate, "group": group.strip(), "gpa": float(gpa)}


def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("student must be a dictionary")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("student must contain exactly the required fields")

    make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])


def student_age(rec, today=None):
    validate_student(rec)

    birthday = date.fromisoformat(rec["birthdate"])
    today = today or date.today()

    age = today.year - birthday.year

    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1

    return age


def format_student(rec):
    validate_student(rec)

    fio_parts = rec["fio"].split()
    surname = fio_parts[0]
    initials = "".join(f"{part[0]}." for part in fio_parts[1:])

    age = student_age(rec)

    name = f"{surname} {initials}" if initials else surname

    return (f"{name} ({rec['group']}), " f"{age} лет, GPA {rec['gpa']:.2f}")


def student_to_dict(rec):
    validate_student(rec)
    return rec.copy()


def student_from_dict(d):
    if not isinstance(d, dict):
        raise ValueError("student data must be a dictionary")

    if set(d) != set(STUDENT_FIELDS):
        raise ValueError("student must contain exactly the required fields")

    if isinstance(d["gpa"], bool):
        raise ValueError("gpa must be a number")

    try:
        gpa = float(d["gpa"])
    except (TypeError, ValueError):
        raise ValueError("gpa must be a number")

    return make_student(d["fio"], d["birthdate"], d["group"], gpa)

```

### `make_student(fio, birthdate, group, gpa)`
сначала функция проверяет, что фио и группа являются строками и не состоят только из пробелов. затем проверяет, что дата рождения передана в виде строки. с помощью date.fromisoformat() преобразует её в дату и проверяет, что она записана строго в формате гггг-мм-дд и действительно существует. после этого проверяет, что дата не находится в будущем. далее проверяет, что средний балл является числом, а не логическим значением, и находится в диапазоне от 0 до 5. если все проверки пройдены, функция возвращает словарь с данными студента, убирая лишние пробелы у фио и группы и переводя средний балл в тип float.

### `validate_student(rec)`
сначала функция проверяет, что передана запись в виде словаря. затем сравнивает набор ключей словаря с STUDENT_FIELDS, чтобы убедиться, что присутствуют все необходимые поля и нет лишних. после этого передаёт значения словаря в make_student(), чтобы проверить правильность каждого поля. если данные некорректны, возникает ошибка.

### `student_age(rec, today=None)`
сначала функция проверяет данные студента с помощью validate_student(). затем преобразует дату рождения в объект даты и определяет текущую дату. возраст вычисляется как разница между годами. после этого функция сравнивает месяц и день рождения с текущими месяцем и днём. если в этом году день рождения ещё не наступил, из полученного возраста вычитается единица. в конце возвращается возраст студента.

### `format_student(rec)`
сначала функция проверяет данные студента. затем разделяет фио на отдельные части с помощью split(): первая часть становится фамилией, а из остальных частей формируются инициалы. после этого функция получает возраст студента с помощью student_age(). в конце собирает все данные в одну строку: фамилию и инициалы, группу, возраст и средний балл, который выводится с двумя знаками после запятой.

### `student_to_dict(rec)`
сначала функция проверяет запись студента с помощью validate_student(). затем создаёт и возвращает копию исходного словаря с помощью copy(). благодаря этому изменения в возвращённом словаре не изменяют исходную запись.

### `student_from_dict(d)`
сначала функция проверяет, что переданные данные являются словарём и содержат только необходимые поля. затем отдельно проверяет, что средний балл не является логическим значением bool. после этого пытается преобразовать средний балл в тип float. если преобразование невозможно, возникает ошибка. в конце все данные передаются в make_student(), которая выполняет остальные проверки и создаёт готовую запись студента.


## задание В - реализация модуля serialize.py


```python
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

```
### `students_to_json(students, path)`
сначала функция проходит по списку студентов и с помощью student_to_dict() проверяет каждую запись и создаёт её копию. затем открывает файл для записи в режиме w с кодировкой utf-8. с помощью json.dump() записывает список студентов в json-файл. параметр ensure_ascii=False позволяет сохранять русские буквы в обычном виде, а indent=2 добавляет отступы для удобного чтения файла.

### `students_from_json(path)`
сначала функция открывает json-файл для чтения с кодировкой utf-8 и загружает данные с помощью json.load(). затем проверяет, что загруженные данные являются списком. после этого с помощью цикла for проходит по всем записям, используя enumerate() для получения номера каждой записи. каждая запись передаётся в student_from_dict(), которая проверяет данные и создаёт словарь студента. если возникает ошибка, функция останавливает загрузку и выводит номер записи и причину ошибки. если все записи корректны, возвращается список студентов.
