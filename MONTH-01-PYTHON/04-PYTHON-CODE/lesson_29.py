"""
============================================================
DAY 29 — WEB DEVELOPMENT WITH FLASK
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. The Minimal Application
2. Routes and URL Converters
3. HTTP Methods
4. The Request Object
5. JSON Responses and Status Codes
6. Jinja2 Templates and Inheritance
7. Blueprints
8. The Application Factory
9. Configuration
10. Validation
11. Error Handlers
12. Request Logging
13. REST API Design
14. Testing with test_client

Every example runs offline through Flask's test client.

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import logging
import tempfile
import threading
import unittest
from pathlib import Path

from flask import (
    Flask,
    Blueprint,
    current_app,
    jsonify,
    render_template,
    request,
    url_for,
)

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger("day29")


# ==========================================================
# SECTION 1: TEMPLATES ON DISK
# ==========================================================

BASE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{% block title %}AI Systems{% endblock %}</title>
  <style>
    body { font-family: system-ui, sans-serif; margin: 2rem; }
    nav { border-bottom: 2px solid #2563eb; padding-bottom: .5rem; }
    table { border-collapse: collapse; margin-top: 1rem; }
    th, td { border: 1px solid #ddd; padding: .4rem .8rem; text-align: left; }
  </style>
</head>
<body>
  <nav>AI Systems Engineering — Student Service</nav>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>
"""

INDEX_TEMPLATE = """{% extends "base.html" %}

{% block title %}Students{% endblock %}

{% block content %}
  <h1>{{ title }}</h1>

  {% if students %}
    <table>
      <thead>
        <tr><th>ID</th><th>Name</th><th>Course</th><th>Grade</th></tr>
      </thead>
      <tbody>
      {% for student in students %}
        <tr>
          <td>{{ student.id }}</td>
          <td>{{ student.name }}</td>
          <td>{{ student.course }}</td>
          <td>{{ student.grade }}</td>
        </tr>
      {% endfor %}
      </tbody>
    </table>
  {% else %}
    <p>No students yet.</p>
  {% endif %}
{% endblock %}
"""

NOT_FOUND_TEMPLATE = """{% extends "base.html" %}

{% block title %}Not Found{% endblock %}

{% block content %}
  <h1>404 — Not Found</h1>
  <p>{{ message }}</p>
  <p><a href="{{ url_for('index') }}">Back to students</a></p>
{% endblock %}
"""

TEMPLATE_DIR = Path(tempfile.mkdtemp(prefix="day29_templates_"))
(TEMPLATE_DIR / "base.html").write_text(BASE_TEMPLATE, encoding="utf-8")
(TEMPLATE_DIR / "index.html").write_text(INDEX_TEMPLATE, encoding="utf-8")
(TEMPLATE_DIR / "404.html").write_text(NOT_FOUND_TEMPLATE, encoding="utf-8")

print("\n" + "=" * 65)
print("SECTION 1: TEMPLATES ON DISK")
print("=" * 65)
print("Template folder:", TEMPLATE_DIR)
print("Templates:", sorted(path.name for path in TEMPLATE_DIR.iterdir()))


# ==========================================================
# SECTION 2: THE DATA STORE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: THE DATA STORE")
print("=" * 65)


class StudentStore:
    def __init__(self) -> None:
        self._items: dict[int, dict] = {}
        self._next_id = 1
        self._lock = threading.Lock()

    def all(self) -> list[dict]:
        with self._lock:
            return [dict(item) for item in sorted(
                self._items.values(), key=lambda item: item["id"]
            )]

    def get(self, student_id: int) -> dict | None:
        with self._lock:
            item = self._items.get(student_id)
            return dict(item) if item else None

    def add(self, name: str, grade: float, course: str) -> dict:
        with self._lock:
            student_id = self._next_id
            self._next_id += 1

            record = {
                "id": student_id,
                "name": name,
                "grade": float(grade),
                "course": course,
            }

            self._items[student_id] = record
            return dict(record)

    def replace(self, student_id: int, name: str, grade: float, course: str):
        with self._lock:
            if student_id not in self._items:
                return None

            record = {
                "id": student_id,
                "name": name,
                "grade": float(grade),
                "course": course,
            }

            self._items[student_id] = record
            return dict(record)

    def delete(self, student_id: int) -> bool:
        with self._lock:
            return self._items.pop(student_id, None) is not None

    def filter(self, course: str | None = None, limit: int = 10) -> list[dict]:
        items = self.all()

        if course:
            items = [
                item for item in items
                if item["course"].lower() == course.lower()
            ]

        return items[:limit]


print("StudentStore created: thread-safe in-memory storage.")
print("Methods: all, get, add, replace, delete, filter")


# ==========================================================
# SECTION 3: VALIDATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: VALIDATION")
print("=" * 65)


class ValidationError(Exception):
    """Raised when a request body fails validation."""


def validate_student(payload, partial: bool = False) -> dict:
    if not isinstance(payload, dict):
        raise ValidationError("Body must be a JSON object")

    cleaned: dict = {}

    name = payload.get("name")

    if name is None:
        if not partial:
            raise ValidationError("name is required")
    else:
        if not isinstance(name, str) or not name.strip():
            raise ValidationError("name must be a non-empty string")

        if len(name) > 80:
            raise ValidationError("name must be at most 80 characters")

        cleaned["name"] = name.strip()

    grade = payload.get("grade")

    if grade is None:
        if not partial:
            raise ValidationError("grade is required")
    else:
        if isinstance(grade, bool) or not isinstance(grade, (int, float)):
            raise ValidationError("grade must be a number")

        if not 0 <= grade <= 100:
            raise ValidationError("grade must be between 0 and 100")

        cleaned["grade"] = float(grade)

    course = payload.get("course")

    if course is None:
        if not partial:
            cleaned["course"] = "General"
    else:
        if not isinstance(course, str) or not course.strip():
            raise ValidationError("course must be a non-empty string")

        cleaned["course"] = course.strip()

    return cleaned


print("validate_student accepts name, grade and optional course.")
print("Invalid input raises ValidationError -> HTTP 422.")


# ==========================================================
# SECTION 4: THE API BLUEPRINT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: THE API BLUEPRINT")
print("=" * 65)

api = Blueprint("api", __name__, url_prefix="/api")


def store() -> StudentStore:
    return current_app.extensions["students"]


@api.get("/health")
def health():
    return jsonify({"status": "ok", "service": "student-service"})


@api.get("/students")
def list_students():
    limit = request.args.get("limit", default=10, type=int)
    course = request.args.get("course")

    if limit is None or not 1 <= limit <= 100:
        return jsonify({"error": "limit must be an integer between 1 and 100"}), 400

    students = store().filter(course=course, limit=limit)

    return jsonify({"students": students, "count": len(students)})


@api.get("/students/<int:student_id>")
def get_student(student_id: int):
    student = store().get(student_id)

    if student is None:
        return jsonify({"error": "student not found"}), 404

    return jsonify(student)


@api.post("/students")
def create_student():
    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify({"error": "invalid or missing JSON body"}), 400

    cleaned = validate_student(payload)
    student = store().add(**cleaned)

    return jsonify(student), 201


@api.put("/students/<int:student_id>")
def replace_student(student_id: int):
    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify({"error": "invalid or missing JSON body"}), 400

    cleaned = validate_student(payload)
    student = store().replace(student_id, **cleaned)

    if student is None:
        return jsonify({"error": "student not found"}), 404

    return jsonify(student)


@api.delete("/students/<int:student_id>")
def delete_student(student_id: int):
    if not store().delete(student_id):
        return jsonify({"error": "student not found"}), 404

    return "", 204


print("Blueprint 'api' registered at /api")
print("Routes: /health /students /students/<id> [GET POST PUT DELETE]")


# ==========================================================
# SECTION 5: THE APPLICATION FACTORY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: THE APPLICATION FACTORY")
print("=" * 65)


def create_app(config: dict | None = None,
               template_folder: str | Path = TEMPLATE_DIR) -> Flask:
    app = Flask(__name__, template_folder=str(template_folder))

    app.config.update(
        SECRET_KEY="dev-secret-change-me",
        MAX_CONTENT_LENGTH=1_000_000,
    )

    if config:
        app.config.update(config)

    app.json.sort_keys = False
    app.extensions["students"] = StudentStore()

    app.register_blueprint(api)

    @app.get("/")
    def index():
        title = "Students"

        return render_template(
            "index.html",
            title=title,
            students=store().all(),
        )

    @app.errorhandler(ValidationError)
    def handle_validation(error):
        return jsonify({"error": str(error)}), 422

    @app.errorhandler(404)
    def handle_not_found(error):
        if request.path.startswith("/api/"):
            return jsonify({"error": "resource not found"}), 404

        return render_template(
            "404.html",
            message=f"No page at {request.path}",
        ), 404

    @app.before_request
    def log_request():
        logger.debug("%s %s", request.method, request.path)

    @app.after_request
    def log_response(response):
        logger.debug("%s %s -> %s",
                     request.method, request.path, response.status_code)
        return response

    return app


app = create_app({"TESTING": True})

print("Factory created app:", app.name)
print("Config MAX_CONTENT_LENGTH:", app.config["MAX_CONTENT_LENGTH"])
print("URL map:")
for rule in sorted(app.url_map.iter_rules(), key=lambda r: str(r)):
    print(f"   {str(rule):<34} {','.join(sorted(rule.methods - {'HEAD', 'OPTIONS'}))}")


# ==========================================================
# SECTION 6: URL BUILDING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: URL BUILDING WITH url_for")
print("=" * 65)

with app.test_request_context():
    print("index      ->", url_for("index"))
    print("health     ->", url_for("api.health"))
    print("student 3  ->", url_for("api.get_student", student_id=3))


# ==========================================================
# SECTION 7: LIVE DEMONSTRATION WITH THE TEST CLIENT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: LIVE DEMONSTRATION")
print("=" * 65)

client = app.test_client()

health_response = client.get("/api/health")
print("GET /api/health ->", health_response.status_code, health_response.get_json())

created = client.post("/api/students", json={
    "name": "Ahmed",
    "grade": 88.5,
    "course": "Artificial Intelligence",
})
print("POST /api/students ->", created.status_code, created.get_json())

client.post("/api/students", json={"name": "Fatima", "grade": 91, "course": "Data"})
client.post("/api/students", json={"name": "Samad", "grade": 79.5, "course": "Data"})

listing = client.get("/api/students")
print("GET /api/students ->", listing.status_code, listing.get_json())

filtered = client.get("/api/students?course=data&limit=1")
print("GET /api/students?course=data&limit=1 ->", filtered.status_code,
      filtered.get_json())

single = client.get("/api/students/1")
print("GET /api/students/1 ->", single.status_code, single.get_json())

missing = client.get("/api/students/999")
print("GET /api/students/999 ->", missing.status_code, missing.get_json())

bad_body = client.post("/api/students", data="not json",
                       content_type="application/json")
print("POST malformed JSON ->", bad_body.status_code, bad_body.get_json())

invalid = client.post("/api/students", json={"name": "", "grade": 150})
print("POST invalid fields ->", invalid.status_code, invalid.get_json())

updated = client.put("/api/students/1", json={
    "name": "Ahmed",
    "grade": 95.0,
    "course": "Artificial Intelligence",
})
print("PUT /api/students/1 ->", updated.status_code, updated.get_json())

page = client.get("/")
print("GET / -> ", page.status_code,
      "| contains table:", b"<table>" in page.data,
      "| content-type:", page.content_type)

html_404 = client.get("/nope")
print("GET /nope ->", html_404.status_code, "| HTML:", b"404" in html_404.data)

removed = client.delete("/api/students/3")
print("DELETE /api/students/3 ->", removed.status_code)
print("DELETE again ->", client.delete("/api/students/3").status_code)


# ==========================================================
# SECTION 8: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: UNIT TESTS")
print("=" * 65)


class TestStudentApi(unittest.TestCase):
    def setUp(self) -> None:
        self.app = create_app({"TESTING": True})
        self.client = self.app.test_client()

        self.client.post("/api/students", json={
            "name": "Ahmed", "grade": 88.5, "course": "AI",
        })
        self.client.post("/api/students", json={
            "name": "Fatima", "grade": 91, "course": "Data",
        })

    def test_health(self) -> None:
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_list_students(self) -> None:
        response = self.client.get("/api/students")
        body = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(body["count"], 2)
        self.assertEqual(body["students"][0]["name"], "Ahmed")

    def test_limit_parameter(self) -> None:
        response = self.client.get("/api/students?limit=1")

        self.assertEqual(len(response.get_json()["students"]), 1)

    def test_invalid_limit(self) -> None:
        response = self.client.get("/api/students?limit=0")

        self.assertEqual(response.status_code, 400)

    def test_filter_by_course(self) -> None:
        response = self.client.get("/api/students?course=DATA")
        body = response.get_json()

        self.assertEqual(body["count"], 1)
        self.assertEqual(body["students"][0]["name"], "Fatima")

    def test_get_single_student(self) -> None:
        response = self.client.get("/api/students/1")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["grade"], 88.5)

    def test_missing_student_returns_json_404(self) -> None:
        response = self.client.get("/api/students/999")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json()["error"], "student not found")

    def test_create_student(self) -> None:
        response = self.client.post("/api/students", json={
            "name": "Hassan", "grade": 70, "course": "AI",
        })
        body = response.get_json()

        self.assertEqual(response.status_code, 201)
        self.assertEqual(body["name"], "Hassan")
        self.assertIn("id", body)

    def test_create_with_malformed_json(self) -> None:
        response = self.client.post(
            "/api/students",
            data="not json",
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)

    def test_create_missing_name(self) -> None:
        response = self.client.post("/api/students", json={"grade": 50})

        self.assertEqual(response.status_code, 422)
        self.assertIn("name", response.get_json()["error"])

    def test_create_invalid_grade(self) -> None:
        response = self.client.post(
            "/api/students",
            json={"name": "Bad", "grade": 150},
        )

        self.assertEqual(response.status_code, 422)

    def test_replace_student(self) -> None:
        response = self.client.put("/api/students/1", json={
            "name": "Ahmed", "grade": 99, "course": "AI",
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["grade"], 99.0)

    def test_replace_missing_student(self) -> None:
        response = self.client.put("/api/students/404", json={
            "name": "Ghost", "grade": 10, "course": "AI",
        })

        self.assertEqual(response.status_code, 404)

    def test_delete_student(self) -> None:
        self.assertEqual(
            self.client.delete("/api/students/2").status_code, 204
        )
        self.assertEqual(
            self.client.get("/api/students/2").status_code, 404
        )

    def test_index_renders_html(self) -> None:
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type.split(";")[0], "text/html")
        self.assertIn(b"Ahmed", response.data)

    def test_html_404_page(self) -> None:
        response = self.client.get("/missing-page")

        self.assertEqual(response.status_code, 404)
        self.assertIn(b"404", response.data)

    def test_api_404_returns_json(self) -> None:
        response = self.client.get("/api/unknown")

        self.assertEqual(response.status_code, 404)
        self.assertIsNotNone(response.get_json())


result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestStudentApi)
)

print(f"TestStudentApi: {result.testsRun} tests, "
      f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 9: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is a route?",
        "A mapping from a URL rule to a Python view function."
    ),
    (
        "What does WSGI do?",
        "It translates HTTP requests into calls to the Python application."
    ),
    (
        "Why use url_for instead of literal URLs?",
        "URLs stay correct when routes change, with proper escaping."
    ),
    (
        "What is the difference between request.args and request.json?",
        "args holds query parameters; json holds the parsed body."
    ),
    (
        "When do you return 201 and when 204?",
        "201 after creating a resource; 204 after deleting with no body."
    ),
    (
        "Why does Jinja escaping matter?",
        "It prevents injected HTML and script from executing (XSS)."
    ),
    (
        "What problem do blueprints solve?",
        "They modularise routes and share URL prefixes across files."
    ),
    (
        "Why use an application factory?",
        "Isolated apps per test and per environment, without global state."
    ),
    (
        "Where do secrets belong?",
        "In environment variables or a secret manager, never in source."
    ),
    (
        "Why must error handlers differ for API vs HTML?",
        "API clients need JSON; browsers need rendered pages."
    ),
    (
        "Why validate before writing?",
        "Request data is untrusted and can corrupt state or crash the app."
    ),
    (
        "Why is debug=True dangerous in production?",
        "The interactive debugger allows remote code execution."
    ),
    (
        "What does test_client simulate?",
        "The full request lifecycle without a network or browser."
    ),
    (
        "Why is the dev server unsuitable for production?",
        "It is single-process, unhardened and not built for concurrency."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 10: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 29 — FLASK WEB DEVELOPMENT COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. How the Web Works
2. WSGI and the Request Cycle
3. The Minimal Application
4. Routes and URL Converters
5. HTTP Methods
6. url_for
7. The Request Object
8. Query Parameters
9. JSON Bodies
10. Responses and Status Codes
11. jsonify
12. Jinja2 Templates
13. Template Inheritance
14. Static Files
15. Blueprints
16. The Application Factory
17. Configuration
18. Environments and Secrets
19. Error Handlers
20. Validation
21. REST API Design
22. CRUD Endpoints
23. Sessions and Cookies
24. Request Logging
25. Databases with Flask
26. Testing with test_client
27. Debug Mode
28. Development vs Production
29. Deployment
30. Security Essentials

NEXT:
DAY 30 — MONTH 01 CAPSTONE PROJECT
AND FINAL ASSESSMENT.
""")

print("=" * 65)
