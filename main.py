from fastapi import FastAPI, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from routers.students import router as students_router


# FastAPI creates the web application object.
app = FastAPI(
    title="Student Management API",
    description="A beginner-friendly REST API for learning CRUD with FastAPI.",
    version="1.0.0",
)


@app.exception_handler(RequestValidationError)
def validation_exception_handler(request, exc):
    """Return 400 Bad Request when request data fails validation."""

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "detail": exc.errors(),
            "message": "Please check the request data and try again",
        },
    )


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    """A small endpoint to confirm that the API is running."""

    return {"status": "ok", "message": "Student Management API is running"}


# This connects the student routes from routers/students.py to the app.
app.include_router(students_router)
