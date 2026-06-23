from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    """Data the client must send when creating a new student."""

    name: str = Field(..., min_length=1, description="Student name is required")
    email: EmailStr
    age: int = Field(..., ge=5, le=100, description="Age must be between 5 and 100")
    course: str = Field(..., min_length=1, description="Course is required")
    is_active: bool = True


class StudentUpdate(BaseModel):
    """Data the client sends when replacing a full student record with PUT."""

    name: str = Field(..., min_length=1)
    email: EmailStr
    age: int = Field(..., ge=5, le=100)
    course: str = Field(..., min_length=1)
    is_active: bool = True


class StudentPatch(BaseModel):
    """Data the client can send when updating only some fields with PATCH."""

    name: Optional[str] = Field(default=None, min_length=1)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(default=None, ge=5, le=100)
    course: Optional[str] = Field(default=None, min_length=1)
    is_active: Optional[bool] = None


class StudentResponse(BaseModel):
    """Data our API sends back to the client."""

    id: int
    name: str
    email: EmailStr
    age: int
    course: str
    is_active: bool
