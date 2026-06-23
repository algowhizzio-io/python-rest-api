from dataclasses import dataclass


@dataclass
class Student:
    """A simple Python object that represents one student in our app."""

    id: int
    name: str
    email: str
    age: int
    course: str
    is_active: bool = True
