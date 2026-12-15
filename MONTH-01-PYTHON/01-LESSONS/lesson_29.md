<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_29-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🌍 DAY 29 — WEB DEVELOPMENT WITH FLASK

### ROUTES · TEMPLATES · JSON APIS · BLUEPRINTS · VALIDATION · TESTING

<img src="https://img.shields.io/badge/FLASK-3.1-000000?style=for-the-badge&logo=flask&logoColor=white" />
<img src="https://img.shields.io/badge/PYTHON-BACKEND-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_29-16A34A?style=for-the-badge" />

<br>

**ROUTE · RENDER · VALIDATE · RESPOND · TEST · DEPLOY**

*Moving from programs that only you can run
to services anyone can call.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Web Development Matters
3. How the Web Works
4. What Flask Is
5. WSGI and the Request Cycle
6. Installation and Project Setup
7. The Minimal Application
8. Routes and URL Rules
9. URL Variables and Converters
10. HTTP Methods
11. The `url_for` Helper
12. The Request Object
13. Query Parameters
14. JSON Bodies
15. Responses and Status Codes
16. `jsonify`
17. Templates and Jinja2
18. Template Inheritance
19. Static Files
20. Blueprints
21. The Application Factory
22. Configuration
23. Environments and Secrets
24. Error Handlers
25. Validation
26. REST API Design
27. CRUD Endpoints
28. Sessions and Cookies
29. Logging Requests
30. Databases with Flask
31. Testing with `test_client`
32. Debug Mode
33. Development vs Production
34. Deployment
35. Security Essentials
36. Project Structure
37. Common Mistakes
38. Best Practices
39. Practical Project — Student Service
40. Exercises
41. Assessment
42. Revision Notes
43. Connection to AI Engineering
44. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 29.

Every AI system eventually needs a door.

That door is usually a web API:

- A chat interface.
- A retrieval endpoint.
- An agent webhook.
- An admin dashboard.

Flask is the smallest, clearest way to build that door in Python.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain the request-response cycle.
- Create a Flask application.
- Define routes and URL variables.
- Handle GET, POST, PUT and DELETE.
- Read query parameters and JSON bodies.
- Return HTML and JSON.
- Use Jinja2 templates with inheritance.
- Organise code with blueprints.
- Use the application factory pattern.
- Manage configuration and secrets.
- Register error handlers.
- Validate input properly.
- Design a small REST API.
- Test endpoints with `test_client`.
- Distinguish development from production.
- Deploy safely.

## Engineering Objectives

The objective is not to "make a website".

The objective is a service that is:

- Predictable in its responses.
- Validated at its boundaries.
- Testable without a browser.
- Configurable per environment.
- Safe to expose.

An API is a contract. Flask makes writing that contract easy
and getting it right your responsibility.

---

# 02. 🧠 WHY WEB DEVELOPMENT MATTERS

## Before

A script runs on your machine, for you.

## After

A service runs on a server, for anyone.

## What Changes

| Concern | Script | Web Service |
|---|---|---|
| Input | CLI arguments | HTTP requests |
| Output | Print/log | Responses |
| Users | One | Many, concurrent |
| Failures | You see them | Users see them |
| Security | Low risk | Public attack surface |
| Testing | Run it | Automated endpoint tests |

## Where It Appears in AI

- Chat backends.
- RAG query endpoints.
- Agent tool servers.
- Model inference APIs.
- Admin and evaluation dashboards.

Backend skill is what turns a notebook into a product.

---

# 03. 🌐 HOW THE WEB WORKS

```text
Browser / Client
      │  HTTP request
      ▼
   Web server  ──►  Application (Flask)
      ▲                  │
      │  HTTP response   │
      └──────────────────┘
```

## A Request

```http
GET /api/students?limit=2 HTTP/1.1
Host: localhost:5000
Accept: application/json
```

## A Response

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"students": [{"id": 1, "name": "Ahmed"}]}
```

## Key Idea

The server receives a request, decides what to do,
and returns a response with a status code.

---

# 04. 🧪 WHAT FLASK IS

Flask is a **micro** web framework.

## Micro Means

- Small core.
- You choose the database, forms and auth libraries.
- No enforced project layout.

## What It Gives You

| Feature | Purpose |
|---|---|
| Routing | Map URLs to functions |
| Request object | Read input |
| Responses | HTML, JSON, files |
| Jinja2 | Templates |
| Blueprints | Modular structure |
| Test client | Test without a browser |

## What It Does Not Give You

- An ORM.
- User authentication.
- Admin panels.

Those are choices you make deliberately.

---

# 05. ⚙️ WSGI AND THE REQUEST CYCLE

Flask is a WSGI application.

```text
Client → WSGI server (waitress/gunicorn) → Flask app → Response
```

## The Cycle

1. Server receives HTTP request.
2. WSGI converts it into a Python call.
3. Flask matches the URL to a route.
4. The view function runs.
5. A response is returned.
6. The server sends HTTP back.

## Why It Matters

- The dev server is not for production.
- Production uses a WSGI server.
- Flask itself does not manage sockets.

---

# 06. 📦 INSTALLATION AND PROJECT SETUP

```bash
python -m pip install flask
```

## Verify

```python
import flask
from importlib.metadata import version

print(version("flask"))
```

## Recommended Layout

```text
project/
├── app/
│   ├── __init__.py        # create_app()
│   ├── routes.py
│   ├── templates/
│   └── static/
├── tests/
├── requirements.txt
└── run.py
```

Small lessons can use a single file.
Real projects use packages.

---

# 07. 🚀 THE MINIMAL APPLICATION

```python
from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return "Hello, AI Systems Engineering"


if __name__ == "__main__":
    app.run(debug=True)
```

## Run It

```bash
python app.py
```

Then open `http://127.0.0.1:5000`.

## Note

`app.run()` starts the **development** server.
It is single-process and not hardened.

---

# 08. 🛣️ ROUTES AND URL RULES

```python
@app.get("/")
def home():
    return "Home"


@app.get("/about")
def about():
    return "About"
```

## Equivalent Forms

```python
@app.route("/health", methods=["GET"])
def health():
    ...
```

`@app.get`, `@app.post`, `@app.put`, `@app.delete`
are shorter and clearer.

## Rules

- One function per route.
- Function names must be unique per blueprint.
- Trailing slashes matter: `/students` ≠ `/students/`.

---

# 09. 🔢 URL VARIABLES AND CONVERTERS

```python
@app.get("/students/<int:student_id>")
def get_student(student_id: int):
    return {"id": student_id}
```

## Converters

| Converter | Matches |
|---|---|
| `string` | Any text without `/` (default) |
| `int` | Integers |
| `float` | Decimals |
| `path` | Text including `/` |
| `uuid` | UUID strings |

## Benefits

- Type conversion for free.
- `404` automatically for non-matching types.
- Self-documenting URLs.

---

# 10. 🔁 HTTP METHODS

```python
@app.get("/students")
def list_students():
    ...


@app.post("/students")
def create_student():
    ...
```

## Typical Mapping

| Method | Purpose | Success |
|---|---|---|
| `GET` | Read | 200 |
| `POST` | Create | 201 |
| `PUT` | Replace | 200 |
| `PATCH` | Partial update | 200 |
| `DELETE` | Remove | 204 |

## Rule

A route should serve one purpose.
Do not overload `GET /students` with side effects.

---

# 11. 🔗 THE `URL_FOR` HELPER

```python
from flask import url_for

url_for("get_student", student_id=3)
# /students/3
```

## Why

- URLs change; names do not.
- Correct escaping.
- Works in templates too.

```html
<a href="{{ url_for('get_student', student_id=s.id) }}">View</a>
```

Never hard-code URLs in templates.

---

# 12. 📥 THE REQUEST OBJECT

```python
from flask import request

request.method      # "POST"
request.path        # "/students"
request.args        # query string
request.json        # parsed JSON body
request.form        # form fields
request.headers     # headers
request.remote_addr # client address
```

## Rule

`request` is only valid **inside** a request context.

Do not store it globally.

---

# 13. 🔎 QUERY PARAMETERS

```python
@app.get("/students")
def list_students():
    limit = request.args.get("limit", default=10, type=int)
    course = request.args.get("course")

    ...
```

## Notes

- `args` is a `MultiDict`.
- `get(..., type=int)` converts safely.
- Missing parameters fall back to defaults.

## Validation

```python
if limit < 1 or limit > 100:
    return {"error": "limit must be 1-100"}, 400
```

---

# 14. 📤 JSON BODIES

```python
payload = request.get_json(silent=True)

if payload is None:
    return {"error": "Invalid or missing JSON"}, 400
```

## Why `silent=True`

Without it, malformed JSON raises a `400` with an HTML body.
With it, you control the error response.

## Rule

Always validate the shape before using values.

---

# 15. 📨 RESPONSES AND STATUS CODES

```python
@app.get("/health")
def health():
    return {"status": "ok"}, 200
```

## Tuples

| Return | Meaning |
|---|---|
| `"text"` | 200, `text/html` |
| `("text", 201)` | Custom status |
| `(body, 201, {"X-Token": "1"})` | Status + headers |

## Common Codes

| Code | Meaning |
|---|---|
| `200` | OK |
| `201` | Created |
| `204` | No content |
| `400` | Bad request |
| `401` | Unauthorized |
| `404` | Not found |
| `409` | Conflict |
| `422` | Validation error |
| `500` | Server error |

Status codes are part of the API contract.

---

# 16. 🧾 `JSONIFY`

```python
from flask import jsonify


@app.get("/api/students")
def students():
    return jsonify({"students": [], "count": 0})
```

## Why Use It

- Sets `Content-Type: application/json`.
- Serialises safely.
- Can add status codes.

```python
return jsonify({"error": "not found"}), 404
```

Returning a `dict` also works in modern Flask,
but `jsonify` is explicit.

---

# 17. 🖼️ TEMPLATES AND JINJA2

```python
from flask import render_template


@app.get("/")
def index():
    return render_template("index.html", students=students, title="Students")
```

```html
<!-- templates/index.html -->
<h1>{{ title }}</h1>

<ul>
  {% for student in students %}
    <li>{{ student.name }} — {{ student.grade }}</li>
  {% else %}
    <li>No students yet.</li>
  {% endfor %}
</ul>
```

## Jinja Syntax

| Syntax | Purpose |
|---|---|
| `{{ value }}` | Output (escaped) |
| `{% ... %}` | Logic |
| `{# ... #}` | Comment |
| `{% if %}` | Condition |
| `{% for %}` | Loop |

Jinja escapes HTML by default.
That prevents most XSS when used correctly.

---

# 18. 🧬 TEMPLATE INHERITANCE

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html>
<head>
  <title>{% block title %}AI Systems{% endblock %}</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
  <nav>AI Systems Engineering</nav>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>
```

```html
<!-- templates/index.html -->
{% extends "base.html" %}

{% block title %}Students{% endblock %}

{% block content %}
  <h1>Students</h1>
{% endblock %}
```

## Benefits

- One layout, many pages.
- No duplicated HTML.
- Changing the nav changes every page.

Inheritance is the template equivalent of a base class.

---

# 19. 📁 STATIC FILES

```text
app/static/
├── style.css
└── logo.png
```

```html
<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
<img src="{{ url_for('static', filename='logo.png') }}" alt="Logo">
```

## Rules

- Never serve user uploads from `static/`.
- Static assets are public.
- Use a CDN in production for scale.

---

# 20. 🧩 BLUEPRINTS

Blueprints group routes.

```python
from flask import Blueprint

api = Blueprint("api", __name__, url_prefix="/api")


@api.get("/students")
def list_students():
    return {"students": []}
```

```python
app.register_blueprint(api)
```

## Result

`GET /api/students`

## Why

- Modular files.
- Shared URL prefixes.
- Independent testing.
- Clear separation: web UI vs API.

Blueprints prevent `app.py` becoming 2,000 lines.

---

# 21. 🏭 THE APPLICATION FACTORY

```python
def create_app(config=None):
    app = Flask(__name__)

    if config:
        app.config.update(config)

    app.register_blueprint(api)

    return app
```

## Why

| Benefit | Explanation |
|---|---|
| Testing | Create isolated apps per test |
| Config | Different settings per environment |
| Imports | Avoid circular imports |
| Multiple instances | Run several configurations |

## Rule

Use a factory once the project has tests
or more than one environment.

---

# 22. ⚙️ CONFIGURATION

```python
app.config.update(
    SECRET_KEY="change-me",
    JSON_SORT_KEYS=False,
    MAX_CONTENT_LENGTH=1_000_000,
)
```

## Loading from a Class

```python
class Config:
    SECRET_KEY = "..."
    DEBUG = False


class TestConfig(Config):
    TESTING = True
```

## Rule

Configuration lives in config objects or environment variables.
Never scattered through view functions.

---

# 23. 🔐 ENVIRONMENTS AND SECRETS

```python
import os

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
```

## Environments

| Environment | Debug | Database |
|---|---|---|
| Development | On | Local |
| Test | Off | In-memory |
| Production | Off | Real |

## Rules

- Secrets from environment variables.
- Different secrets per environment.
- Provide `.env.example` without real values.
- Never commit `.env`.

A leaked `SECRET_KEY` compromises sessions.

---

# 24. 🚨 ERROR HANDLERS

```python
@app.errorhandler(404)
def not_found(error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "not found"}), 404

    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "internal server error"}), 500
```

## Notes

- One handler serves both HTML and JSON callers.
- Do not leak tracebacks to users.
- Log the real error server-side.

## Custom Errors

```python
class ValidationError(Exception):
    ...


@app.errorhandler(ValidationError)
def handle_validation(error):
    return jsonify({"error": str(error)}), 422
```

---

# 25. ✅ VALIDATION

```python
def validate_student(payload, partial=False):
    errors = []

    if not isinstance(payload, dict):
        raise ValidationError("Body must be a JSON object")

    name = payload.get("name")

    if name is None and not partial:
        errors.append("name is required")

    if name is not None:
        if not isinstance(name, str) or not name.strip():
            errors.append("name must be a non-empty string")
        elif len(name) > 80:
            errors.append("name must be at most 80 characters")

    grade = payload.get("grade")

    if grade is None and not partial:
        errors.append("grade is required")

    if grade is not None:
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            errors.append("grade must be a number")
        elif not 0 <= grade <= 100:
            errors.append("grade must be between 0 and 100")

    if errors:
        raise ValidationError("; ".join(errors))

    return payload
```

## Why

`request.json` gives you **untrusted data**.

Never trust it. Validate type, presence, range and length.

---

# 26. 🧭 REST API DESIGN

## Rules

1. Nouns in URLs: `/students`, not `/getStudents`.
2. HTTP methods carry the verb.
3. Plural collections: `/students`.
4. IDs in the path: `/students/3`.
5. Consistent error shape.
6. Correct status codes.
7. Version when breaking: `/api/v1/...`.

## Example

| Action | Request | Status |
|---|---|---|
| List | `GET /api/students` | 200 |
| Read | `GET /api/students/3` | 200 / 404 |
| Create | `POST /api/students` | 201 / 400 |
| Update | `PUT /api/students/3` | 200 / 404 |
| Delete | `DELETE /api/students/3` | 204 / 404 |

Predictability is the whole point.

---

# 27. 🔄 CRUD ENDPOINTS

```python
@api.get("/students")
def list_students():
    return jsonify({"students": store.all()})


@api.get("/students/<int:student_id>")
def get_student(student_id):
    student = store.get(student_id)

    if student is None:
        return jsonify({"error": "student not found"}), 404

    return jsonify(student)


@api.post("/students")
def create_student():
    payload = request.get_json(silent=True)

    if payload is None:
        return jsonify({"error": "invalid json"}), 400

    student = store.add(payload)

    return jsonify(student), 201


@api.delete("/students/<int:student_id>")
def delete_student(student_id):
    if not store.delete(student_id):
        return jsonify({"error": "student not found"}), 404

    return "", 204
```

## Pattern

Validate → act → return status and body.

Every endpoint follows the same three steps.

---

# 28. 🍪 SESSIONS AND COOKIES

```python
from flask import session

app.config["SECRET_KEY"] = "dev-only"


@app.post("/login")
def login():
    session["user"] = "ahmed"
    return {"ok": True}


@app.get("/me")
def me():
    return {"user": session.get("user")}
```

## Notes

- Sessions are signed cookies.
- The `SECRET_KEY` protects them.
- Do not store secrets in the session.
- Use server-side sessions for sensitive data.

Sessions are convenience, not authentication.

---

# 29. 🪵 LOGGING REQUESTS

```python
import logging

logger = logging.getLogger(__name__)


@app.before_request
def log_request():
    logger.info("%s %s", request.method, request.path)


@app.after_request
def log_response(response):
    logger.info("%s %s -> %s",
                request.method, request.path, response.status_code)
    return response
```

## Why

- Visibility in production.
- Request tracing.
- Detecting abuse.

Log paths and status codes.
Never log tokens or passwords.

---

# 30. 🗄️ DATABASES WITH FLASK

```python
import sqlite3
from flask import g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row

    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()
```

## Pattern

| Concern | Solution |
|---|---|
| One connection per request | `g` |
| Close after request | `teardown_appcontext` |
| Production | Connection pool or ORM |

Day 27's SQL skills apply directly here.

---

# 31. 🧪 TESTING WITH `TEST_CLIENT`

```python
import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    return app.test_client()


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_create_student(client):
    response = client.post("/api/students", json={"name": "Ahmed", "grade": 88})

    assert response.status_code == 201
    assert response.get_json()["name"] == "Ahmed"
```

## Why It Matters

- No browser.
- No network.
- Fast and deterministic.
- Full request lifecycle.

Test every status code path, not just the happy path.

---

# 32. 🐞 DEBUG MODE

```python
app.run(debug=True)
```

## What It Gives

- Auto-reload on file change.
- Interactive debugger in the browser.
- Detailed tracebacks.

## Danger

The debugger allows **arbitrary code execution**
through the browser.

## Rule

`debug=True` in development only.
Never in production, never on a public interface.

---

# 33. 🚦 DEVELOPMENT VS PRODUCTION

| Aspect | Development | Production |
|---|---|---|
| Server | `app.run()` | gunicorn / waitress |
| Debug | On | Off |
| Reload | On | Off |
| Workers | 1 | Many |
| Logs | Console | Structured files |
| Secrets | `.env` | Secret manager |
| HTTPS | No | Required |

The development server exists to help you.
It is not built to face the internet.

---

# 34. 🚢 DEPLOYMENT

## WSGI Server

```bash
pip install waitress
waitress-serve --port=8080 run:app
```

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

## Deployment Checklist

- [ ] `debug=False`
- [ ] Secrets from environment
- [ ] WSGI server, multiple workers
- [ ] Reverse proxy with HTTPS
- [ ] Logging configured
- [ ] Health endpoint
- [ ] Database migrations applied
- [ ] Backups scheduled

Deployment is a checklist, not a feeling.

---

# 35. 🔐 SECURITY ESSENTIALS

| Risk | Defence |
|---|---|
| XSS | Jinja auto-escaping |
| SQL injection | Parameterised queries |
| CSRF | Tokens on state-changing forms |
| Secrets leaks | Environment variables |
| Debug RCE | Never `debug=True` in prod |
| Oversized requests | `MAX_CONTENT_LENGTH` |
| Information leaks | Generic error messages |
| Brute force | Rate limiting |

## Rule

Every input is hostile until validated.
Every error message is public until proven otherwise.

---

# 36. 📂 PROJECT STRUCTURE

```text
project/
├── app/
│   ├── __init__.py         # create_app()
│   ├── config.py
│   ├── api/
│   │   ├── __init__.py     # blueprint
│   │   ├── routes.py
│   │   └── schemas.py
│   ├── web/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   └── index.html
│   └── static/
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── requirements.txt
└── run.py
```

## Rule

Structure follows responsibility:
web UI, API, templates, tests.

---

# 37. ⚠️ COMMON MISTAKES

| Mistake | Consequence |
|---|---|
| Business logic in routes | Untestable code |
| No input validation | Crashes and bad data |
| `debug=True` in production | Remote code execution |
| Hard-coded secrets | Credential leaks |
| Ignoring status codes | Broken clients |
| HTML errors for API callers | Parser failures |
| No error handlers | Tracebacks exposed |
| Global mutable state | Cross-request bugs |

Every one of these is a design decision, not bad luck.

---

# 38. ✅ BEST PRACTICES

- Use the application factory.
- Split routes into blueprints.
- Validate every input.
- Return consistent error shapes.
- Use correct status codes.
- Keep view functions thin: validate → call service → respond.
- Test with `test_client`.
- Configure per environment.
- Log requests and errors.
- Deploy behind a WSGI server.

Thin views, thick services.

---

# 39. 🏗️ PRACTICAL PROJECT — STUDENT SERVICE

## Goal

A Flask service with both an HTML page and a JSON API.

## Requirements

1. Application factory.
2. HTML route rendering a template with inheritance.
3. API blueprint under `/api`.
4. `GET /api/students` with `limit` and `course` filters.
5. `GET /api/students/<id>` with `404` handling.
6. `POST /api/students` with validation → `201`.
7. `PUT /api/students/<id>` with validation.
8. `DELETE /api/students/<id>` → `204`.
9. `404` handler returning JSON for API paths, HTML otherwise.
10. Request logging hooks.
11. Health endpoint.
12. `test_client` tests for all status paths.

## Acceptance Criteria

- All endpoints behave per the contract.
- Malformed JSON returns `400`; invalid fields return `422`.
- Missing resources return `404`.
- Tests pass without network access.
- No secrets in source.

---

# 40. 🏋️ EXERCISES

## Exercise 1

Create an app with a `/health` route.

## Exercise 2

Add a route with an `<int:id>` converter.

## Exercise 3

Read a query parameter with a default and type.

## Exercise 4

Return JSON with the correct status code.

## Exercise 5

Build `base.html` and one child template.

## Exercise 6

Create a blueprint with a URL prefix.

## Exercise 7

Convert a global `app` into a factory.

## Exercise 8

Add a JSON `404` handler for `/api/*`.

## Exercise 9

Validate a POST body and return `422` on error.

## Exercise 10

Write five tests covering success and failure paths.

---

# 41. 📊 ASSESSMENT

Answer the following.

1. What is a route?
2. What does WSGI do?
3. Why use `url_for` instead of literal URLs?
4. What is the difference between `args` and `json`?
5. When do you return `201` and when `204`?
6. Why does Jinja escaping matter?
7. What problem do blueprints solve?
8. Why use an application factory?
9. Where do secrets belong?
10. Why must error handlers differ for API vs HTML?
11. Why validate before writing?
12. Why is `debug=True` dangerous in production?
13. What does `test_client` simulate?
14. Why is the dev server unsuitable for production?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Routing | |
| Request handling | |
| JSON APIs | |
| Templates | |
| Blueprints | |
| Factory and config | |
| Validation | |
| Error handling | |
| Testing | |
| Deployment awareness | |

---

# 42. 📝 REVISION NOTES

## Key Ideas

- Flask maps URLs to functions.
- `request` holds input; responses hold output.
- Status codes are part of the contract.
- Jinja escapes by default.
- Blueprints modularise.
- Factories make apps testable.
- Config and secrets per environment.
- Validate everything from the outside.
- `test_client` is the fastest test path.
- Dev server ≠ production server.

## Quick Reference

```text
@app.get("/path")            → route
@app.post("/path")           → create
<int:id>                     → URL converter
request.args.get(..., type=int) → query param
request.get_json(silent=True)   → JSON body
jsonify({...}), 201          → JSON response
render_template("x.html")    → HTML
Blueprint("api", __name__, url_prefix="/api")
create_app(config)           → factory
app.test_client()            → testing
app.run(debug=True)          → development only
```

---

# 43. 🤖 CONNECTION TO AI ENGINEERING

Flask (or FastAPI) is the standard front door for AI.

| AI Feature | Endpoint |
|---|---|
| Chat | `POST /api/chat` |
| RAG query | `POST /api/search` |
| Embedding | `POST /api/embed` |
| Agent tool | `POST /api/tools/<name>` |
| Evaluation | `GET /api/evaluations` |
| Health | `GET /health` |
| Webhooks | `POST /webhooks/provider` |

## Key Insight

Day 26's HTTP client skills and Day 29's server skills
are two sides of the same contract.

The LLM API you called on Day 26
is exactly the kind of service you now know how to build.

---

# 44. ✅ COMPLETION CHECKLIST

- [ ] I can create and run a Flask app.
- [ ] I can define routes with variables.
- [ ] I can handle GET, POST, PUT and DELETE.
- [ ] I can read query parameters safely.
- [ ] I can parse and validate JSON bodies.
- [ ] I can return HTML and JSON with correct status codes.
- [ ] I can build templates with inheritance.
- [ ] I can organise routes with blueprints.
- [ ] I can use the application factory.
- [ ] I manage configuration and secrets.
- [ ] I can register error handlers.
- [ ] I can design a small REST API.
- [ ] I can test endpoints with `test_client`.
- [ ] I never enable debug in production.
- [ ] I can deploy behind a WSGI server.

---

<div align="center">

# ROUTE. VALIDATE. RESPOND. TEST. DEPLOY.

### Day 29 — Web Development with Flask

*A model is an experiment.
An endpoint is a product.*

</div>
