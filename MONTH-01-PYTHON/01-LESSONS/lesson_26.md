<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_26-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🌐 DAY 26 — APIS, HTTP AND EXTERNAL SERVICES

### REST · JSON · CLIENTS · AUTH · RETRIES · PAGINATION · TESTING

<img src="https://img.shields.io/badge/PYTHON-HTTP_CLIENTS-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-INTEGRATION-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_26-16A34A?style=for-the-badge" />

<br>

**REQUEST · AUTHENTICATE · PARSE · RETRY · VALIDATE · INTEGRATE**

*Moving from isolated programs
to software that talks to the world.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why APIs Matter
3. What Is an API
4. HTTP Fundamentals
5. HTTP Methods
6. Status Codes
7. Headers
8. Request and Response Bodies
9. JSON
10. URLs and Query Parameters
11. The `requests` Library
12. GET Requests
13. POST Requests
14. Headers and Authentication
15. Timeouts
16. Error Handling
17. Retries
18. Sessions and Connection Reuse
19. Pagination
20. Rate Limiting
21. Authentication Patterns
22. Secrets Management
23. `httpx` and Async Requests
24. Building a Client Wrapper
25. Typed Errors
26. Response Validation
27. Mocking in Tests
28. Integration Testing
29. Logging API Calls
30. Common API Failures
31. Idempotency
32. Webhooks
33. REST vs GraphQL
34. Security Considerations
35. Performance
36. Practical Project — Resilient API Client
37. Exercises
38. Assessment
39. Revision Notes
40. Connection to AI Engineering
41. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 26.

Every real AI system talks to something external:

- LLM providers.
- Vector databases.
- Payment services.
- Data sources.

Today we learn to do that **reliably**.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain how HTTP works.
- Use methods and status codes correctly.
- Send and parse JSON.
- Build URLs with query parameters.
- Make GET and POST requests.
- Attach headers and authentication.
- Apply timeouts everywhere.
- Handle HTTP and network errors.
- Add retries with backoff.
- Reuse connections with sessions.
- Paginate through results.
- Respect rate limits.
- Keep secrets out of code.
- Build a typed API client.
- Validate responses.
- Test API code without the network.
- Know the security risks.

## Engineering Objectives

The objective is not to "call an endpoint".

The objective is to build integrations that:

- Fail predictably.
- Never hang forever.
- Never leak credentials.
- Never corrupt data.

APIs are a boundary. Boundaries need discipline.

---

# 02. 🧠 WHY APIS MATTER

An API is how software talks to other software.

## Without API Skill

- Hard-coded links.
- Fragile scripts.
- Silent failures.
- No retries.
- Secrets in source code.

## With API Skill

- Reusable clients.
- Clear error types.
- Controlled retries.
- Timeouts.
- Testable integrations.

Almost every AI feature is an API integration.

---

# 03. 🔌 WHAT IS AN API

API stands for Application Programming Interface.

It is a contract:

```text
You send a request in a defined shape.
You receive a response in a defined shape.
```

## A Typical REST API

```text
GET https://api.example.com/v1/students?limit=10
Authorization: Bearer <token>

200 OK
{"students": [{"id": 1, "name": "Ahmed"}]}
```

## Key Idea

The API defines:

- Endpoints.
- Methods.
- Parameters.
- Authentication.
- Response formats.
- Error formats.

Read the contract before writing code.

---

# 04. 🧱 HTTP FUNDAMENTALS

HTTP is a request-response protocol.

## A Request Contains

| Part | Example |
|---|---|
| Method | `GET` |
| URL | `https://api.example.com/students` |
| Headers | `Accept: application/json` |
| Body | JSON payload (optional) |

## A Response Contains

| Part | Example |
|---|---|
| Status code | `200` |
| Headers | `Content-Type: application/json` |
| Body | JSON or text |

## Statelessness

Each request stands alone.

Servers do not remember previous requests
unless state is stored explicitly.

---

# 05. 🛠️ HTTP METHODS

| Method | Purpose | Body |
|---|---|---|
| `GET` | Read a resource | No |
| `POST` | Create a resource | Yes |
| `PUT` | Replace a resource | Yes |
| `PATCH` | Partially update | Yes |
| `DELETE` | Remove a resource | Usually no |

## Idempotency

| Method | Idempotent |
|---|---|
| `GET` | Yes |
| `PUT` | Yes |
| `DELETE` | Yes |
| `POST` | No |

Idempotent means repeating it gives the same result.

This matters for retries.

---

# 06. 📊 STATUS CODES

| Range | Meaning |
|---|---|
| `2xx` | Success |
| `3xx` | Redirect |
| `4xx` | Client error |
| `5xx` | Server error |

## Important Codes

| Code | Meaning |
|---|---|
| `200` | OK |
| `201` | Created |
| `204` | No content |
| `400` | Bad request |
| `401` | Unauthorized |
| `403` | Forbidden |
| `404` | Not found |
| `409` | Conflict |
| `422` | Validation error |
| `429` | Too many requests |
| `500` | Server error |
| `503` | Service unavailable |

## Rules

- `4xx` means fix the request.
- `5xx` means retry may help.
- `429` means slow down.

Never ignore status codes.

---

# 07. 📋 HEADERS

Headers carry metadata.

## Common Request Headers

```text
Accept: application/json
Content-Type: application/json
Authorization: Bearer <token>
User-Agent: ai-systems-client/1.0
```

## Common Response Headers

```text
Content-Type: application/json
RateLimit-Remaining: 42
Retry-After: 5
```

## Why It Matters

`Retry-After` tells you how long to wait.

`Content-Type` tells you how to parse the body.

Headers are part of the contract.

---

# 08. 📦 REQUEST AND RESPONSE BODIES

## JSON Request Body

```json
{
  "name": "Ahmed",
  "course": "AI"
}
```

## Text Response

```text
OK
```

## Binary Response

Images, PDFs and audio return bytes.

```python
response.content
```

## Rule

Check `Content-Type` before parsing.

Do not assume every response is JSON.

---

# 09. 🧾 JSON

JSON is the default data format for APIs.

```json
{
  "id": 1,
  "name": "Ahmed",
  "active": true,
  "tags": ["ai", "python"],
  "score": 91.5,
  "metadata": null
}
```

## Python Mapping

| JSON | Python |
|---|---|
| object | `dict` |
| array | `list` |
| string | `str` |
| number | `int` / `float` |
| boolean | `bool` |
| null | `None` |

## Parsing

```python
import json

data = json.loads(text)
```

Always handle invalid JSON.

---

# 10. 🔗 URLS AND QUERY PARAMETERS

```text
https://api.example.com/v1/students?limit=10&course=AI
```

| Part | Value |
|---|---|
| Scheme | `https` |
| Host | `api.example.com` |
| Path | `/v1/students` |
| Query | `limit=10&course=AI` |

## Encoding

Always URL-encode parameters.

```python
from urllib.parse import urlencode

query = urlencode({"course": "AI & Data", "limit": 10})
```

Never build query strings by hand.

---

# 11. 📚 THE `REQUESTS` LIBRARY

The most common Python HTTP client.

```bash
pip install requests
```

## Basic Usage

```python
import requests

response = requests.get(
    "https://api.example.com/health",
    timeout=5,
)
```

## Why It Is Popular

- Simple API.
- Session support.
- Automatic JSON decoding.
- Clear exceptions.

For async, use `httpx` or `aiohttp`.

---

# 12. 📥 GET REQUESTS

```python
import requests

response = requests.get(
    "https://api.example.com/students",
    params={"limit": 10},
    timeout=5,
)

response.raise_for_status()

data = response.json()

for student in data["students"]:
    print(student["name"])
```

## Notes

- `params` handles encoding.
- `raise_for_status()` converts `4xx`/`5xx` into exceptions.
- `json()` parses the body.

---

# 13. 📤 POST REQUESTS

```python
payload = {"name": "Ahmed", "course": "AI"}

response = requests.post(
    "https://api.example.com/students",
    json=payload,
    timeout=5,
)

response.raise_for_status()
created = response.json()
```

## `json=` vs `data=`

| Parameter | Sends |
|---|---|
| `json=` | JSON body + correct header |
| `data=` | Form-encoded body |

Prefer `json=` for APIs.

---

# 14. 🔐 HEADERS AND AUTHENTICATION

## API Key

```python
headers = {"X-API-Key": api_key}

requests.get(url, headers=headers, timeout=5)
```

## Bearer Token

```python
headers = {"Authorization": f"Bearer {token}"}
```

## Basic Auth

```python
requests.get(url, auth=("user", "password"), timeout=5)
```

## Rule

Authentication belongs in headers,
never in query strings or source code.

---

# 15. ⏱️ TIMEOUTS

Never make a request without a timeout.

## Without Timeout

```python
requests.get(url)   # can hang forever
```

## With Timeout

```python
requests.get(url, timeout=(3.05, 10))
```

## Meaning

| Value | Applies to |
|---|---|
| Single number | Total |
| Tuple | Connect, read |

## Rule

A hanging request is worse than a failed one.

---

# 16. 🚨 ERROR HANDLING

Different failures need different handling.

```python
import requests

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
except requests.Timeout:
    print("Request timed out.")
except requests.ConnectionError:
    print("Network problem.")
except requests.HTTPError as error:
    print("HTTP error:", error.response.status_code)
except requests.RequestException as error:
    print("Request failed:", error)
```

## Exception Hierarchy

```text
RequestException
├── HTTPError
├── ConnectionError
├── Timeout
└── TooManyRedirects
```

Catch the specific case you can handle.

---

# 17. 🔁 RETRIES

Transient failures deserve retries.

```python
def get_with_retry(url, attempts=3, delay=0.5):
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response
        except (requests.ConnectionError, requests.Timeout):
            if attempt == attempts:
                raise

            time.sleep(delay * attempt)

    raise RuntimeError("Retry loop failed")
```

## Rules

- Retry network errors and `5xx`.
- Retry `429` after `Retry-After`.
- Do not retry `400`, `401`, `403`, `404`.
- Always cap attempts.
- Add backoff to avoid hammering.

Blind retries make outages worse.

---

# 18. 🔌 SESSIONS AND CONNECTION REUSE

```python
with requests.Session() as session:
    session.headers.update({"Accept": "application/json"})

    first = session.get(url_a, timeout=5)
    second = session.get(url_b, timeout=5)
```

## Benefits

- Connection reuse.
- Shared headers.
- Shared authentication.
- Cookie persistence.

Use a session for multiple calls to one service.

---

# 19. 📄 PAGINATION

Large result sets arrive in pages.

## Offset Pagination

```python
def fetch_all(client, page_size=100):
    page = 1
    results = []

    while True:
        data = client.get("/students", {"page": page, "limit": page_size})
        results.extend(data["students"])

        if len(data["students"]) < page_size:
            break

        page += 1

    return results
```

## Cursor Pagination

```python
cursor = None

while True:
    params = {"cursor": cursor} if cursor else {}
    data = client.get("/students", params)

    results.extend(data["items"])
    cursor = data.get("next_cursor")

    if not cursor:
        break
```

## Rules

- Always bound the loop.
- Never assume one page is everything.
- Respect page limits.

---

# 20. 🚦 RATE LIMITING

APIs limit request volume.

## Signals

| Header | Meaning |
|---|---|
| `RateLimit-Limit` | Allowed rate |
| `RateLimit-Remaining` | Left in window |
| `Retry-After` | Wait before retrying |

## Handling

```python
if response.status_code == 429:
    wait = int(response.headers.get("Retry-After", "1"))
    time.sleep(wait)
```

## Strategy

- Respect limits.
- Add delays between batches.
- Use concurrency limits.
- Cache repeated reads.

Rate limiting is a contract, not an obstacle.

---

# 21. 🔑 AUTHENTICATION PATTERNS

| Pattern | Use |
|---|---|
| API key | Simple service access |
| Bearer token | OAuth-style tokens |
| Basic auth | Legacy or internal |
| OAuth 2.0 | User-delegated access |
| Signed requests | High-security services |

## Guidance

- Prefer official client libraries for OAuth.
- Never implement cryptography manually.
- Refresh tokens carefully.
- Log authentication failures, never tokens.

---

# 22. 🔒 SECRETS MANAGEMENT

## Never Do This

```python
API_KEY = "sk-live-abc123"   # hard-coded secret
```

## Do This

```python
import os

api_key = os.environ["API_KEY"]
```

## Rules

- Store secrets in environment variables.
- Keep `.env` files out of Git.
- Provide `.env.example` with placeholder keys.
- Rotate leaked keys immediately.
- Never log credentials.

A leaked key is a security incident.

---

# 23. ⚡ `HTTPX` AND ASYNC REQUESTS

```python
import httpx
import asyncio


async def fetch(client, url):
    response = await client.get(url)
    response.raise_for_status()
    return response.json()


async def main(urls):
    async with httpx.AsyncClient(timeout=5) as client:
        return await asyncio.gather(*(fetch(client, url) for url in urls))


results = asyncio.run(main(["https://api.example.com/a"]))
```

## When to Use

- Many concurrent requests.
- High-throughput systems.
- Async applications.

## Note

Limit concurrency with a semaphore.

---

# 24. 🏗️ BUILDING A CLIENT WRAPPER

Do not scatter HTTP calls across the codebase.

```python
class StudentApiClient:
    def __init__(self, base_url, api_key, timeout=5):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    def _headers(self):
        return {
            "Accept": "application/json",
            "X-API-Key": self.api_key,
        }

    def list_students(self, limit=10):
        ...
```

## Benefits

- One place for authentication.
- One place for errors.
- Easy to test.
- Easy to swap providers.

The client is the boundary object.

---

# 25. 🧷 TYPED ERRORS

Wrap library exceptions in your own.

```python
class ApiError(Exception):
    def __init__(self, message, status=None):
        super().__init__(message)
        self.status = status
```

## Why

- Callers handle your errors, not library internals.
- Providers can change without breaking callers.
- Errors carry useful context.

Strong boundaries use strong types.

---

# 26. ✅ RESPONSE VALIDATION

Never trust a response shape.

```python
def parse_student(data):
    if not isinstance(data, dict):
        raise ValueError("Expected an object")

    if "name" not in data:
        raise ValueError("Missing student name")

    if not isinstance(data["name"], str):
        raise ValueError("Name must be text")

    return data
```

## Validate

- Type.
- Required fields.
- Value ranges.
- Nullability.

APIs change. Validate at the boundary.

---

# 27. 🧪 MOCKING IN TESTS

Tests should not depend on the internet.

```python
from unittest.mock import patch, Mock


def test_list_students():
    response = Mock()
    response.json.return_value = {"students": [{"name": "Ahmed"}]}
    response.raise_for_status.return_value = None

    with patch("requests.get", return_value=response) as mocked:
        result = client.list_students()

    assert result[0]["name"] == "Ahmed"
    mocked.assert_called_once()
```

## What to Test

- Correct URL and parameters.
- Headers.
- Parsing.
- Error handling.
- Retry behaviour.

Mock the network, test your logic.

---

# 28. 🧪 INTEGRATION TESTING

Mocking hides real protocol issues.

Run a local server instead.

```python
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
```

## Benefits

- Real HTTP.
- Real status codes.
- Real headers.
- No internet required.

Use integration tests for the client boundary.

---

# 29. 🪵 LOGGING API CALLS

```python
logger.info(
    "GET %s status=%s duration=%.3fs",
    url,
    response.status_code,
    elapsed,
)
```

## Log

- Method and path.
- Status code.
- Duration.
- Retry count.

## Never Log

- Tokens.
- Passwords.
- Full personal data.

Logs are evidence, not a data dump.

---

# 30. ⚠️ COMMON API FAILURES

| Failure | Cause |
|---|---|
| Hangs | No timeout |
| `401` | Missing or expired token |
| `403` | Insufficient permissions |
| `404` | Wrong path or ID |
| `429` | Rate limit exceeded |
| `500` | Provider problem |
| Parse error | Wrong content type |
| Duplicate records | Retried a non-idempotent `POST` |

Most failures are predictable.

---

# 31. 🔂 IDEMPOTENCY

Retrying a `POST` can create duplicates.

## Solutions

- Idempotency keys.
- Unique request IDs.
- Check-then-create.
- Server-side deduplication.

```python
headers["Idempotency-Key"] = request_id
```

Design retries around idempotency.

---

# 32. 🔔 WEBHOOKS

Webhooks are API calls **to you**.

```text
Provider → POST https://yourapp.com/webhooks/payment
```

## Rules

- Verify signatures.
- Respond quickly.
- Process asynchronously.
- Handle duplicates.
- Never trust the payload blindly.

Webhooks are untrusted input.

---

# 33. ⚖️ REST VS GRAPHQL

| Aspect | REST | GraphQL |
|---|---|---|
| Shape | Fixed endpoints | Client-defined |
| Over-fetching | Common | Reduced |
| Caching | Simple | Harder |
| Complexity | Lower | Higher |
| Tooling | Universal | Specialised |

## Guidance

- REST for straightforward services.
- GraphQL for complex data graphs.
- Do not adopt GraphQL without need.

---

# 34. 🔐 SECURITY CONSIDERATIONS

- Always use HTTPS.
- Never log secrets.
- Validate all responses.
- Restrict redirects.
- Verify webhook signatures.
- Set timeouts.
- Limit response size.
- Sanitise data before display.

## Warning

An API response is untrusted input
until validated.

---

# 35. ⚡ PERFORMANCE

## Improvements

- Reuse sessions.
- Cache stable responses.
- Batch requests.
- Use async for concurrency.
- Compress payloads.
- Avoid oversized responses.

## Measure

Track latency and error rate per endpoint.

Optimise the slowest boundary first.

---

# 36. 🏗️ PRACTICAL PROJECT — RESILIENT API CLIENT

## Goal

Build a client that survives real-world conditions.

## Requirements

1. Configurable base URL and timeout.
2. API key from the environment.
3. GET and POST helpers.
4. Typed `ApiError` with status.
5. Retry on network errors and `5xx`.
6. Respect `Retry-After` on `429`.
7. Pagination helper.
8. Response validation.
9. Integration tests against a local server.
10. No secrets in source code.

## Acceptance Criteria

- Timeouts enforced.
- Retries bounded.
- Errors typed.
- Tests run offline.
- Credentials never printed.

---

# 37. 🏋️ EXERCISES

## Exercise 1

Make a GET request and print the status code.

## Exercise 2

Parse a JSON response into a dictionary.

## Exercise 3

Send a POST request with a JSON body.

## Exercise 4

Add a timeout to every request.

## Exercise 5

Handle `404` and `500` differently.

## Exercise 6

Implement retry with backoff.

## Exercise 7

Use a session for three requests.

## Exercise 8

Paginate through results.

## Exercise 9

Read an API key from an environment variable.

## Exercise 10

Mock a request and assert the call arguments.

---

# 38. 📊 ASSESSMENT

Answer the following.

1. What are the parts of an HTTP request?
2. What does `404` mean?
3. Which status codes are worth retrying?
4. Why is a timeout mandatory?
5. What is the difference between `json=` and `data=`?
6. Why use a session?
7. How does pagination work?
8. What does `429` mean and how do we respond?
9. Why should secrets live in environment variables?
10. Why wrap library errors?
11. Why validate responses?
12. How do we test API code offline?
13. What is idempotency?
14. Why are webhooks untrusted?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| HTTP fundamentals | |
| JSON handling | |
| GET and POST | |
| Authentication | |
| Timeouts | |
| Error handling | |
| Retries | |
| Pagination | |
| Client design | |
| Testing | |

---

# 39. 📝 REVISION NOTES

## Key Ideas

- APIs are contracts.
- Always set timeouts.
- `raise_for_status()` before parsing.
- Retry only transient failures.
- Reuse sessions.
- Paginate fully.
- Respect rate limits.
- Keep secrets out of code.
- Validate responses.
- Mock the network in unit tests.
- Use a local server for integration tests.

## Quick Reference

```text
GET /students?limit=10        → read
POST /students                → create
raise_for_status()            → raise on 4xx/5xx
timeout=(connect, read)       → timeouts
Session()                     → connection reuse
Retry-After                   → wait time
Idempotency-Key               → safe retries
env["API_KEY"]                → secrets
```

---

# 40. 🤖 CONNECTION TO AI ENGINEERING

Almost every AI capability is an API call.

| Capability | Integration |
|---|---|
| LLM chat | Provider API |
| Embeddings | Embedding API |
| Vector search | Vector database API |
| Speech-to-text | Audio API |
| Image generation | Image API |
| Agent tools | External service APIs |
| Evaluation | Batch API calls |
| Monitoring | Observability APIs |

## Key Insight

AI applications fail most often at the boundaries:
timeouts, rate limits, malformed responses, expired tokens.

Strong API engineering is what makes AI systems reliable.

---

# 41. ✅ COMPLETION CHECKLIST

- [ ] I can explain HTTP requests and responses.
- [ ] I can use methods and status codes correctly.
- [ ] I can build URLs with encoded parameters.
- [ ] I can send JSON with GET and POST.
- [ ] I can attach headers and authentication.
- [ ] I always set timeouts.
- [ ] I handle HTTP and network errors.
- [ ] I implement bounded retries.
- [ ] I reuse sessions.
- [ ] I can paginate results.
- [ ] I respect rate limits.
- [ ] I keep secrets in environment variables.
- [ ] I can build a typed client wrapper.
- [ ] I validate responses.
- [ ] I can mock API calls in tests.
- [ ] I can integration-test against a local server.

---

<div align="center">

# REQUEST. AUTHENTICATE. PARSE. RETRY. VALIDATE.

### Day 26 — APIs, HTTP and External Services

*Reliable systems are built
at their boundaries.*

</div>
