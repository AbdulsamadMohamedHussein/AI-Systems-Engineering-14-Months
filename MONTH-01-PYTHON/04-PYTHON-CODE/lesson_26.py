"""
============================================================
DAY 26 — APIS, HTTP AND EXTERNAL SERVICES
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. HTTP Fundamentals
2. Status Codes
3. JSON Parsing
4. Query Parameters
5. GET Requests
6. POST Requests
7. Authentication Headers
8. Timeouts
9. Error Handling
10. Retries
11. Typed API Client
12. Integration Tests with a Local Server

This lesson runs completely offline by starting
a small HTTP API on localhost.

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import json
import threading
import time
import unittest
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlparse


# ==========================================================
# SECTION 1: A LOCAL TEST API
# ==========================================================

SECRET_KEY = "test-secret-key"

STUDENTS = [
    {"id": 1, "name": "Ahmed", "course": "Artificial Intelligence"},
    {"id": 2, "name": "Fatima", "course": "Data Engineering"},
    {"id": 3, "name": "Samad", "course": "Python Engineering"},
]


class ApiHandler(BaseHTTPRequestHandler):
    flaky_count = 0

    def log_message(self, format: str, *args) -> None:
        pass

    def _send_json(self, payload, status: int = 200) -> None:
        body = json.dumps(payload).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            # The client disconnected first (for example after a timeout).
            pass

    def do_GET(self) -> None:
        parsed = urlparse(self.path)

        if parsed.path == "/health":
            self._send_json({"status": "ok", "service": "students-api"})
            return

        if parsed.path == "/students":
            query = parse_qs(parsed.query)
            limit = int(query.get("limit", ["10"])[0])
            selected = STUDENTS[:limit]

            self._send_json({
                "students": selected,
                "count": len(selected),
            })
            return

        if parsed.path.startswith("/students/"):
            student_id = parsed.path.rsplit("/", 1)[-1]

            for student in STUDENTS:
                if str(student["id"]) == student_id:
                    self._send_json(student)
                    return

            self._send_json({"error": "student not found"}, status=404)
            return

        if parsed.path == "/protected":
            if self.headers.get("X-API-Key") != SECRET_KEY:
                self._send_json({"error": "unauthorized"}, status=401)
                return

            self._send_json({"message": "secret data"})
            return

        if parsed.path == "/slow":
            time.sleep(0.5)
            self._send_json({"message": "finally finished"})
            return

        if parsed.path == "/flaky":
            ApiHandler.flaky_count += 1

            if ApiHandler.flaky_count <= 2:
                self._send_json({"error": "temporary failure"}, status=500)
                return

            self._send_json({"message": "recovered"})
            return

        self._send_json({"error": "not found"}, status=404)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)

        if parsed.path != "/students":
            self._send_json({"error": "not found"}, status=404)
            return

        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            self._send_json({"error": "invalid json"}, status=400)
            return

        if "name" not in data:
            self._send_json({"error": "name is required"}, status=422)
            return

        created = {"id": len(STUDENTS) + 1, **data}
        self._send_json(created, status=201)


server = ThreadingHTTPServer(("127.0.0.1", 0), ApiHandler)
PORT = server.server_address[1]
BASE_URL = f"http://127.0.0.1:{PORT}"

server_thread = threading.Thread(target=server.serve_forever, daemon=True)
server_thread.start()

print("\n" + "=" * 65)
print("SECTION 1: LOCAL TEST API")
print("=" * 65)
print("API running at:", BASE_URL)
print("Endpoints: /health /students /students/1 /protected /slow /flaky")


# ==========================================================
# SECTION 2: HTTP FUNDAMENTALS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: HTTP FUNDAMENTALS")
print("=" * 65)

print("""
Request  = method + URL + headers + optional body
Response = status code + headers + body

2xx success   | 3xx redirect | 4xx client error | 5xx server error
200 OK        | 201 Created  | 400 Bad Request  | 500 Server Error
404 Not Found | 401 Unauthorized | 429 Too Many Requests
""")


# ==========================================================
# SECTION 3: TYPED ERRORS AND API CLIENT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: BUILDING A TYPED API CLIENT")
print("=" * 65)


class ApiError(Exception):
    def __init__(self, message: str, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


class ApiClient:
    def __init__(
        self,
        base_url: str,
        api_key: str | None = None,
        timeout: float = 2.0,
        retries: int = 1,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self.retries = retries

        # Ignore system proxy settings so localhost calls stay direct.
        self._opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({})
        )

    def _request(
        self,
        method: str,
        path: str,
        params: dict | None = None,
        payload: dict | None = None,
    ):
        url = self.base_url + path

        if params:
            url = f"{url}?{urlencode(params)}"

        headers = {"Accept": "application/json"}

        if self.api_key:
            headers["X-API-Key"] = self.api_key

        data = None

        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"

        for attempt in range(1, self.retries + 1):
            request = urllib.request.Request(
                url,
                data=data,
                headers=headers,
                method=method,
            )

            try:
                with self._opener.open(
                    request,
                    timeout=self.timeout,
                ) as response:
                    raw = response.read()

                    return json.loads(raw) if raw else None

            except HTTPError as error:
                body = error.read().decode("utf-8", errors="replace")

                if error.code >= 500 and attempt < self.retries:
                    time.sleep(0.01 * attempt)
                    continue

                raise ApiError(
                    f"HTTP {error.code}: {body}",
                    status=error.code,
                ) from error

            except (URLError, TimeoutError) as error:
                if attempt < self.retries:
                    time.sleep(0.01 * attempt)
                    continue

                raise ApiError(f"Network error: {error}") from error

        raise ApiError("Request failed after retries")

    def get(self, path: str, **params):
        return self._request("GET", path, params=params)

    def post(self, path: str, payload: dict):
        return self._request("POST", path, payload=payload)

    def list_students(self, limit: int = 10) -> list:
        data = self.get("/students", limit=limit)

        if not isinstance(data, dict) or "students" not in data:
            raise ApiError("Unexpected response shape")

        return data["students"]

    def create_student(self, name: str, course: str) -> dict:
        if not name.strip():
            raise ValueError("Name must not be empty")

        return self.post("/students", {"name": name, "course": course})


client = ApiClient(BASE_URL, api_key=SECRET_KEY)

print("Client created for:", client.base_url)


# ==========================================================
# SECTION 4: GET REQUESTS AND JSON PARSING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: GET REQUESTS AND JSON PARSING")
print("=" * 65)

health = client.get("/health")
print("Health:", health)

students = client.list_students(limit=2)
print("Students (limit 2):")

for student in students:
    print(" -", student)


# ==========================================================
# SECTION 5: QUERY PARAMETERS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: QUERY PARAMETERS")
print("=" * 65)

print("Encoded query:", urlencode({"limit": 2, "course": "AI & Data"}))
print("All students:", len(client.list_students(limit=10)))


# ==========================================================
# SECTION 6: POST REQUESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: POST REQUESTS")
print("=" * 65)

created = client.create_student("Hassan", "Machine Learning")
print("Created:", created)


# ==========================================================
# SECTION 7: AUTHENTICATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: AUTHENTICATION")
print("=" * 65)

anonymous = ApiClient(BASE_URL, api_key=None)

try:
    anonymous.get("/protected")
except ApiError as error:
    print("Unauthorized client rejected:", error.status)

print("Authorized response:", client.get("/protected"))


# ==========================================================
# SECTION 8: ERROR HANDLING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: ERROR HANDLING")
print("=" * 65)

try:
    client.get("/missing")
except ApiError as error:
    print("Handled 404:", error.status, "|", str(error)[:40])

try:
    client.post("/students", {"course": "AI"})
except ApiError as error:
    print("Handled validation error:", error.status)


# ==========================================================
# SECTION 9: TIMEOUTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: TIMEOUTS")
print("=" * 65)

impatient = ApiClient(BASE_URL, timeout=0.1)

try:
    impatient.get("/slow")
except ApiError as error:
    print("Timed out as expected:", str(error)[:60])


# ==========================================================
# SECTION 10: RETRIES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: RETRIES")
print("=" * 65)

ApiHandler.flaky_count = 0

retrying_client = ApiClient(BASE_URL, retries=3)

print("Flaky endpoint result:", retrying_client.get("/flaky"))
print("Server attempts used:", ApiHandler.flaky_count)


# ==========================================================
# SECTION 11: RESPONSE VALIDATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: RESPONSE VALIDATION")
print("=" * 65)


def validate_student(data) -> dict:
    if not isinstance(data, dict):
        raise ValueError("Expected a dictionary")

    if "name" not in data:
        raise ValueError("Missing name")

    if not isinstance(data["name"], str):
        raise ValueError("Name must be text")

    return data


print("Valid student:", validate_student({"name": "Ahmed"}))

try:
    validate_student({"course": "AI"})
except ValueError as error:
    print("Rejected invalid payload:", error)


# ==========================================================
# SECTION 12: INTEGRATION TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: INTEGRATION TESTS")
print("=" * 65)


class TestApiClient(unittest.TestCase):
    def setUp(self) -> None:
        self.client = ApiClient(BASE_URL, api_key=SECRET_KEY, timeout=2.0)
        ApiHandler.flaky_count = 0

    def test_health(self) -> None:
        self.assertEqual(self.client.get("/health")["status"], "ok")

    def test_list_students(self) -> None:
        students = self.client.list_students(limit=2)

        self.assertEqual(len(students), 2)
        self.assertEqual(students[0]["name"], "Ahmed")

    def test_create_student(self) -> None:
        created = self.client.create_student("Yusuf", "AI")

        self.assertEqual(created["name"], "Yusuf")
        self.assertIn("id", created)

    def test_missing_resource_raises(self) -> None:
        with self.assertRaises(ApiError) as context:
            self.client.get("/missing")

        self.assertEqual(context.exception.status, 404)

    def test_auth_required(self) -> None:
        anonymous = ApiClient(BASE_URL, api_key=None)

        with self.assertRaises(ApiError) as context:
            anonymous.get("/protected")

        self.assertEqual(context.exception.status, 401)

    def test_auth_success(self) -> None:
        self.assertEqual(
            self.client.get("/protected")["message"],
            "secret data",
        )

    def test_timeout_raises(self) -> None:
        impatient = ApiClient(BASE_URL, timeout=0.05)

        with self.assertRaises(ApiError):
            impatient.get("/slow")

    def test_retry_recovers(self) -> None:
        retrying = ApiClient(BASE_URL, retries=3)

        self.assertEqual(retrying.get("/flaky")["message"], "recovered")

    def test_validation_error(self) -> None:
        with self.assertRaises(ApiError) as context:
            self.client.post("/students", {"course": "AI"})

        self.assertEqual(context.exception.status, 422)

    def test_empty_name_rejected_locally(self) -> None:
        with self.assertRaises(ValueError):
            self.client.create_student("   ", "AI")


result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestApiClient)
)

print(f"TestApiClient: {result.testsRun} tests, "
      f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 13: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What are the parts of an HTTP request?",
        "Method, URL, headers and an optional body."
    ),
    (
        "Which status codes are worth retrying?",
        "5xx, 429 and transient network errors."
    ),
    (
        "Why is a timeout mandatory?",
        "Without one a request can hang indefinitely."
    ),
    (
        "What is the difference between json= and data=?",
        "json= sends JSON and sets the header; data= sends form data."
    ),
    (
        "Why use a session?",
        "To reuse connections, headers and authentication."
    ),
    (
        "What does 429 mean?",
        "Too many requests; wait and retry with backoff."
    ),
    (
        "Where should secrets live?",
        "In environment variables, never in source code."
    ),
    (
        "Why wrap library errors?",
        "So callers depend on your API, not a third-party library."
    ),
    (
        "Why validate responses?",
        "APIs change; untrusted shapes break assumptions."
    ),
    (
        "How do we test API code offline?",
        "Mock the network or run a local test server."
    ),
    (
        "What is idempotency?",
        "Repeating an operation produces the same result."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 14: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 26 — APIS AND HTTP COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. HTTP Fundamentals
2. Methods and Status Codes
3. Headers
4. JSON Parsing
5. URLs and Query Parameters
6. GET Requests
7. POST Requests
8. Authentication
9. Timeouts
10. Error Handling
11. Retries
12. Sessions
13. Pagination
14. Rate Limiting
15. Secrets Management
16. Typed API Clients
17. Response Validation
18. Mocking and Integration Testing

NEXT:
DAY 27 — DATABASES AND SQL WITH PYTHON.
""")

print("=" * 65)

# Stop the local test server.
server.shutdown()
server.server_close()
print("Local test API stopped.")
