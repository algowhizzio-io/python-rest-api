# Student Management API

A complete beginner-friendly FastAPI project for learning how REST APIs work. The API stores student records in memory, so the data resets whenever the server restarts.

## What Is A REST API?

A REST API is a way for two programs to talk over HTTP. A client, such as a browser, mobile app, or VS Code REST Client, sends a request to a server. The server reads the request, runs code, and sends back a response.

In this project, the client can ask the server to create, read, update, and delete students.

## Project Structure

```text
.
|-- main.py
|-- models.py
|-- schemas.py
|-- database.py
|-- routers/
|   |-- __init__.py
|   `-- students.py
|-- tests/
|   |-- __init__.py
|   `-- test_api.py
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|-- requirements.txt
|-- requirements-dev.txt
|-- README.md
`-- sample_requests.http
```

## HTTP Methods

| Method | Meaning | Example in this API |
| --- | --- | --- |
| GET | Read data | `GET /students` |
| POST | Create new data | `POST /students` |
| PUT | Replace a full record | `PUT /students/1` |
| PATCH | Update part of a record | `PATCH /students/1` |
| DELETE | Remove data | `DELETE /students/1` |

## Request And Response Flow

1. The client sends an HTTP request.
2. FastAPI matches the URL and method to a route.
3. FastAPI validates path parameters, query parameters, and JSON body data.
4. The route function runs.
5. The API returns an HTTP status code and usually a JSON response.

Example request:

```http
GET /students/1
```

Example JSON response:

```json
{
  "id": 1,
  "name": "Asha Kumar",
  "email": "asha@example.com",
  "age": 20,
  "course": "Python",
  "is_active": true
}
```

## Student Fields

| Field | Type | Rule |
| --- | --- | --- |
| `id` | integer | Created by the API |
| `name` | string | Required |
| `email` | email string | Must be a valid email |
| `age` | integer | Must be between 5 and 100 |
| `course` | string | Required |
| `is_active` | boolean | Defaults to `true` |

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install developer and testing dependencies:

```bash
pip install -r requirements-dev.txt
```

## Run The API

```bash
uvicorn main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## Open Swagger UI

FastAPI automatically creates interactive API documentation.

Open this URL in your browser:

```text
http://127.0.0.1:8000/docs
```

You can test every endpoint from Swagger UI without writing curl commands.

## Endpoints

| Endpoint | Method | Status | Description |
| --- | --- | --- | --- |
| `/health` | GET | `200 OK` | Checks if the API is running |
| `/students` | GET | `200 OK` | Gets all students |
| `/students/{student_id}` | GET | `200 OK`, `400 Bad Request`, `404 Not Found` | Gets one student by id |
| `/students` | POST | `201 Created`, `400 Bad Request` | Creates a student |
| `/students/{student_id}` | PUT | `200 OK`, `400 Bad Request`, `404 Not Found` | Replaces a student |
| `/students/{student_id}` | PATCH | `200 OK`, `400 Bad Request`, `404 Not Found` | Updates part of a student |
| `/students/{student_id}` | DELETE | `204 No Content`, `400 Bad Request`, `404 Not Found` | Deletes a student |

## Query Parameters

The `GET /students` route supports optional query parameters.

Filter by course:

```http
GET /students?course=Python
```

Filter by active status:

```http
GET /students?is_active=true
```

Use both:

```http
GET /students?course=Python&is_active=true
```

## Example Curl Commands

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Get all students:

```bash
curl http://127.0.0.1:8000/students
```

Get one student:

```bash
curl http://127.0.0.1:8000/students/1
```

Create a student:

```bash
curl -X POST http://127.0.0.1:8000/students \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Meera Nair\",\"email\":\"meera@example.com\",\"age\":19,\"course\":\"Python\",\"is_active\":true}"
```

Replace a student with PUT:

```bash
curl -X PUT http://127.0.0.1:8000/students/1 \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Asha Kumar\",\"email\":\"asha.kumar@example.com\",\"age\":21,\"course\":\"FastAPI\",\"is_active\":true}"
```

Update part of a student with PATCH:

```bash
curl -X PATCH http://127.0.0.1:8000/students/1 \
  -H "Content-Type: application/json" \
  -d "{\"course\":\"Data Science\"}"
```

Delete a student:

```bash
curl -X DELETE http://127.0.0.1:8000/students/2
```

Trigger a validation error:

```bash
curl -X POST http://127.0.0.1:8000/students \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Test\",\"email\":\"bad-email\",\"age\":3,\"course\":\"Python\"}"
```

## Teaching Notes

### Route

A route connects an HTTP method and URL path to a Python function.

Example:

```python
@router.get("/{student_id}")
def get_student(student_id: int):
    ...
```

This route handles `GET /students/1`.

### Request Body

A request body is JSON data sent by the client. `POST`, `PUT`, and `PATCH` commonly use request bodies.

Example:

```json
{
  "name": "Meera Nair",
  "email": "meera@example.com",
  "age": 19,
  "course": "Python",
  "is_active": true
}
```

FastAPI uses Pydantic schemas to validate this data.

### Path Parameter

A path parameter is a value inside the URL path.

In `/students/1`, the value `1` is the `student_id`.

```python
@router.get("/{student_id}")
def get_student(student_id: int):
    ...
```

### Query Parameter

A query parameter appears after `?` in the URL and is often used for filtering or searching.

Example:

```http
GET /students?course=Python
```

Here, `course` is a query parameter.

### Status Code

A status code tells the client what happened.

| Status code | Meaning |
| --- | --- |
| `200 OK` | The request succeeded |
| `201 Created` | A new record was created |
| `204 No Content` | The request succeeded and there is no response body |
| `400 Bad Request` | The client sent data that the API does not accept |
| `404 Not Found` | The requested resource does not exist |
This project returns `400 Bad Request` for validation errors such as invalid email or age outside the allowed range. FastAPI normally returns `422 Unprocessable Entity` by default, but `main.py` includes a small exception handler so beginners can focus on the common `400` status code first.

### JSON Response

Most REST APIs return JSON because it is easy for programs to read.

Example:

```json
{
  "status": "ok",
  "message": "Student Management API is running"
}
```

### Validation Error

Validation checks whether the request data follows the rules.

This request has two problems: the email is invalid and the age is too low.

```json
{
  "name": "Test Student",
  "email": "not-an-email",
  "age": 3,
  "course": "Python"
}
```

FastAPI and Pydantic return a helpful error response that explains which fields failed.

## Run Tests

This project includes a few beginner-friendly tests in `tests/test_api.py`.

Run them locally:

```bash
pytest -q
```

Check Python syntax:

```bash
python -m compileall .
```

## GitHub Actions Pipeline

The file `.github/workflows/ci.yml` runs automatically on pushes and pull requests to `main` or `master`.

The pipeline does four things:

1. Checks out the code.
2. Sets up Python 3.11.
3. Installs dependencies from `requirements-dev.txt`.
4. Runs syntax checks and API tests.

You can also run it manually from the GitHub Actions tab because the workflow includes `workflow_dispatch`.

## VS Code REST Client

Install the "REST Client" extension in VS Code, open `sample_requests.http`, and click "Send Request" above any example.

## Beginner Exercises

1. Add search by course.
2. Add filter by active students.
3. Add an endpoint to deactivate a student without deleting them.
4. Add a `created_at` field to every student.
5. Convert the in-memory dictionary into a SQLite database.
6. Add a `GET /students/count` endpoint.
7. Prevent duplicate emails when using different letter casing.
8. Add a query parameter to search by part of a student name.

## Optional SQLite Version Idea

After students understand the in-memory version, create a separate folder called `sqlite_version`. Copy the same API structure and replace `database.py` with SQLite code using Python's built-in `sqlite3` module.

Suggested files:

```text
sqlite_version/
|-- main.py
|-- models.py
|-- schemas.py
|-- database.py
`-- routers/
    `-- students.py
```

Keep the endpoints the same so students can see that the API contract stays stable while the storage changes.

## 60-Minute Teaching Plan

| Time | Topic | Activity |
| --- | --- | --- |
| 0-5 min | What is a REST API? | Explain client, server, request, and response |
| 5-10 min | Project tour | Open each file and explain its job |
| 10-15 min | Run the API | Start Uvicorn and open `/docs` |
| 15-25 min | Read endpoints | Test `GET /health`, `GET /students`, and `GET /students/1` |
| 25-35 min | Create data | Use `POST /students` and explain request body validation |
| 35-45 min | Update data | Compare `PUT` and `PATCH` |
| 45-50 min | Delete data | Use `DELETE /students/{student_id}` and explain `204` |
| 50-55 min | Errors | Trigger `404`, `400`, and validation errors |
| 55-60 min | Exercises | Assign one beginner exercise per student or pair |

## Classroom Tips

- Restart the server to show that in-memory data is temporary.
- Change validation rules in `schemas.py` and immediately test the difference.
- Use Swagger UI first, then curl, then `sample_requests.http`.
- Ask students to predict the status code before each request.
