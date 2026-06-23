from models import Student


# This dictionary is our simple in-memory database.
# The key is the student id and the value is a Student object.
students_db: dict[int, Student] = {
    1: Student(
        id=1,
        name="Asha Kumar",
        email="asha@example.com",
        age=20,
        course="Python",
        is_active=True,
    ),
    2: Student(
        id=2,
        name="Rahul Singh",
        email="rahul@example.com",
        age=22,
        course="FastAPI",
        is_active=True,
    ),
}


# This number helps us create a new unique id for each new student.
next_student_id = 3


def get_next_student_id() -> int:
    """Return the next available student id and prepare the next one."""

    global next_student_id
    student_id = next_student_id
    next_student_id += 1
    return student_id
