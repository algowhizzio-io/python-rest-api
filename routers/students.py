from fastapi import APIRouter, HTTPException, Response, status

from database import get_next_student_id, students_db
from models import Student
from schemas import StudentCreate, StudentPatch, StudentResponse, StudentUpdate


# APIRouter lets us group related endpoints in one file.
router = APIRouter(prefix="/students", tags=["Students"])


def student_to_response(student: Student) -> StudentResponse:
    """Convert our internal Student object into an API response model."""

    return StudentResponse(
        id=student.id,
        name=student.name,
        email=student.email,
        age=student.age,
        course=student.course,
        is_active=student.is_active,
    )


@router.get("", response_model=list[StudentResponse], status_code=status.HTTP_200_OK)
def get_students(course: str | None = None, is_active: bool | None = None):
    """
    Return all students.

    Optional query parameters:
    - course: only show students in one course
    - is_active: only show active or inactive students
    """

    students = list(students_db.values())

    if course is not None:
        students = [
            student
            for student in students
            if student.course.lower() == course.lower()
        ]

    if is_active is not None:
        students = [
            student
            for student in students
            if student.is_active == is_active
        ]

    return [student_to_response(student) for student in students]


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
)
def get_student(student_id: int):
    """Return one student using the id from the URL path."""

    student = students_db.get(student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )

    return student_to_response(student)


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_student(student_data: StudentCreate):
    """Create a new student using data from the request body."""

    for student in students_db.values():
        if student.email == student_data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A student with this email already exists",
            )

    student_id = get_next_student_id()
    student = Student(id=student_id, **student_data.model_dump())
    students_db[student_id] = student

    return student_to_response(student)


@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
)
def replace_student(student_id: int, student_data: StudentUpdate):
    """Replace all fields for an existing student."""

    if student_id not in students_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )

    for existing_id, student in students_db.items():
        if existing_id != student_id and student.email == student_data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="A student with this email already exists",
            )

    updated_student = Student(id=student_id, **student_data.model_dump())
    students_db[student_id] = updated_student

    return student_to_response(updated_student)


@router.patch(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
)
def update_student(student_id: int, student_data: StudentPatch):
    """Update only the fields that were sent in the request body."""

    student = students_db.get(student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )

    update_data = student_data.model_dump(exclude_unset=True)

    if "email" in update_data:
        for existing_id, existing_student in students_db.items():
            if existing_id != student_id and existing_student.email == update_data["email"]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="A student with this email already exists",
                )

    for field_name, field_value in update_data.items():
        setattr(student, field_name, field_value)

    return student_to_response(student)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    """Delete a student. A 204 response has no JSON body."""

    if student_id not in students_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found",
        )

    del students_db[student_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)
