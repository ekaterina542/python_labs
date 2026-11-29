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
