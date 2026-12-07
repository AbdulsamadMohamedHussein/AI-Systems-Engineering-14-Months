"""
====================================================================
AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME
MONTH 01: PYTHON PROGRAMMING
DAY 15: APIs, HTTP REQUESTS AND REST COMMUNICATION
====================================================================

Student: Abdulsamad Mohamed Hussein

TOPIC:
Application Programming Interfaces (APIs)

LEARNING AREAS:
1. API fundamentals
2. Client-server architecture
3. HTTP communication
4. REST architecture
5. HTTP methods
6. HTTP status codes
7. Request headers
8. Query parameters
9. JSON responses
10. API authentication concepts
11. GET requests
12. POST requests
13. PUT requests
14. PATCH requests
15. DELETE requests
16. Error handling
17. Timeouts
18. API testing
19. Reusable API clients
20. Practical API integration

Python standard library is used for the core examples.

====================================================================
"""

# ================================================================
# SECTION 01 — IMPORTS
# ================================================================

import json
import urllib.request
import urllib.error
import urllib.parse

import logging
import time
import uuid

from datetime import datetime, timezone
from typing import Any, Optional


# ================================================================
# SECTION 02 — APPLICATION CONFIGURATION
# ================================================================

PROGRAM_NAME = "AI Systems Engineering"

LESSON_NUMBER = 15

LESSON_TITLE = "APIs and HTTP Communication"

APPLICATION_VERSION = "1.0.0"

DEFAULT_TIMEOUT = 10

MAX_RETRIES = 3

RETRY_DELAY = 1

BASE_URL = "https://jsonplaceholder.typicode.com"

USER_AGENT = "AI-Systems-Engineering-Day15/1.0"


# ================================================================
# SECTION 03 — LOGGING CONFIGURATION
# ================================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ================================================================
# SECTION 04 — INTRODUCTION
# ================================================================

def display_introduction():

    print("=" * 70)

    print("DAY 15: PYTHON APIs AND HTTP COMMUNICATION")

    print("=" * 70)

    print("Programme:", PROGRAM_NAME)

    print("Lesson:", LESSON_NUMBER)

    print("Topic:", LESSON_TITLE)

    print("Version:", APPLICATION_VERSION)

    print("=" * 70)


# ================================================================
# SECTION 05 — WHAT IS AN API?
# ================================================================

def explain_api():

    print("""
WHAT IS AN API?

API means Application Programming Interface.

An API allows different software applications
to communicate with one another.

Examples:

1. Weather applications
2. Banking applications
3. Payment systems
4. Social media platforms
5. AI services
6. E-commerce applications
7. Mapping applications

Example:

A weather application requests weather information
from a weather service through an API.

The service processes the request and returns data.

The application then displays the information.
    """)


# ================================================================
# SECTION 06 — CLIENT-SERVER ARCHITECTURE
# ================================================================

def explain_client_server():

    print("""
CLIENT-SERVER ARCHITECTURE

CLIENT:
The application making a request.

SERVER:
The system receiving and processing the request.

REQUEST:
Information sent from the client.

RESPONSE:
Information returned by the server.

COMMUNICATION FLOW:

Client
  |
  | HTTP Request
  v
Server
  |
  | Process Request
  v
Server Response
  |
  v
Client Receives Data
    """)


# ================================================================
# SECTION 07 — API COMMUNICATION FLOW
# ================================================================

def api_communication_steps():

    steps = [
        "Client prepares a request.",
        "Client identifies the API endpoint.",
        "Client selects an HTTP method.",
        "Client sends request headers.",
        "Server receives the request.",
        "Server processes the request.",
        "Server generates a response.",
        "Client receives the response.",
        "Client checks the status code.",
        "Client processes the returned data."
    ]

    print("\nAPI COMMUNICATION STEPS")

    for number, step in enumerate(steps, start=1):

        print(f"{number}. {step}")

    return steps


# ================================================================
# SECTION 08 — WHAT IS REST?
# ================================================================

def explain_rest():

    print("""
REST means Representational State Transfer.

REST is an architectural style for designing
network-based applications.

REST APIs commonly use HTTP.

Important concepts:

1. Resources
2. Endpoints
3. HTTP methods
4. Stateless communication
5. Representations
6. Standard HTTP responses

Example resource:

/users

Individual user:

/users/1

Posts belonging to a user:

/users/1/posts
    """)


# ================================================================
# SECTION 09 — API ENDPOINTS
# ================================================================

def explain_endpoints():

    endpoints = {
        "users": "/users",
        "posts": "/posts",
        "comments": "/comments",
        "albums": "/albums",
        "photos": "/photos",
        "todos": "/todos"
    }

    print("\nAPI ENDPOINTS")

    for resource, endpoint in endpoints.items():

        print(f"{resource}: {endpoint}")

    return endpoints


# ================================================================
# SECTION 10 — HTTP METHODS
# ================================================================

HTTP_METHODS = {
    "GET": "Retrieve information.",
    "POST": "Create a resource.",
    "PUT": "Replace a resource.",
    "PATCH": "Partially update a resource.",
    "DELETE": "Delete a resource."
}


def explain_http_methods():

    print("\nHTTP METHODS")

    for method, description in HTTP_METHODS.items():

        print(f"{method}: {description}")


# ================================================================
# SECTION 11 — HTTP STATUS CODES
# ================================================================

HTTP_STATUS_CODES = {

    200: "OK",

    201: "Created",

    202: "Accepted",

    204: "No Content",

    301: "Moved Permanently",

    302: "Found",

    304: "Not Modified",

    400: "Bad Request",

    401: "Unauthorized",

    403: "Forbidden",

    404: "Not Found",

    405: "Method Not Allowed",

    408: "Request Timeout",

    409: "Conflict",

    422: "Unprocessable Content",

    429: "Too Many Requests",

    500: "Internal Server Error",

    502: "Bad Gateway",

    503: "Service Unavailable",

    504: "Gateway Timeout"

}


def explain_status_codes():

    print("\nHTTP STATUS CODES")

    for code, description in HTTP_STATUS_CODES.items():

        print(f"{code}: {description}")


# ================================================================
# SECTION 12 — STATUS CODE CATEGORIES
# ================================================================

def classify_status_code(code):

    if 100 <= code < 200:

        return "Informational"

    elif 200 <= code < 300:

        return "Successful"

    elif 300 <= code < 400:

        return "Redirection"

    elif 400 <= code < 500:

        return "Client Error"

    elif 500 <= code < 600:

        return "Server Error"

    return "Unknown Status"


# ================================================================
# SECTION 13 — DISPLAY STATUS INFORMATION
# ================================================================

def display_status_information(code):

    category = classify_status_code(code)

    description = HTTP_STATUS_CODES.get(
        code,
        "Unknown status code"
    )

    print("\nSTATUS INFORMATION")

    print("Code:", code)

    print("Description:", description)

    print("Category:", category)

    return category


# ================================================================
# SECTION 14 — REQUEST HEADERS
# ================================================================

def explain_headers():

    headers = {

        "Content-Type": "application/json",

        "Accept": "application/json",

        "User-Agent": USER_AGENT

    }

    print("\nHTTP REQUEST HEADERS")

    for key, value in headers.items():

        print(f"{key}: {value}")

    return headers


# ================================================================
# SECTION 15 — QUERY PARAMETERS
# ================================================================

def build_query_parameters(parameters):

    encoded = urllib.parse.urlencode(parameters)

    return encoded


def demonstrate_query_parameters():

    parameters = {

        "userId": 1,

        "_limit": 5,

        "_sort": "id"

    }

    result = build_query_parameters(parameters)

    print("\nQUERY PARAMETERS")

    print(result)

    return result


# ================================================================
# SECTION 16 — JSON REQUEST BODY
# ================================================================

def create_json_body(data):

    return json.dumps(data).encode("utf-8")


# ================================================================
# SECTION 17 — REQUEST HEADER BUILDER
# ================================================================

def create_request_headers(
    content_type="application/json",
    accept="application/json"
):

    return {

        "Content-Type": content_type,

        "Accept": accept,

        "User-Agent": USER_AGENT

    }


# ================================================================
# SECTION 18 — API RESPONSE MODEL
# ================================================================

class APIResponse:

    def __init__(
        self,
        status_code,
        data=None,
        headers=None,
        error=None
    ):

        self.status_code = status_code

        self.data = data

        self.headers = headers or {}

        self.error = error

        self.timestamp = datetime.now(
            timezone.utc
        )

    @property
    def successful(self):

        return 200 <= self.status_code < 300

    @property
    def status_category(self):

        return classify_status_code(
            self.status_code
        )

    def to_dict(self):

        return {

            "status_code": self.status_code,

            "data": self.data,

            "headers": self.headers,

            "error": self.error,

            "successful": self.successful,

            "timestamp": self.timestamp.isoformat()

        }

    def display(self):

        print("\nAPI RESPONSE")

        print("Status:", self.status_code)

        print("Category:", self.status_category)

        print("Successful:", self.successful)

        print("Error:", self.error)


# ================================================================
# SECTION 19 — API ERROR MODEL
# ================================================================

class APIError(Exception):

    def __init__(
        self,
        message,
        status_code=None
    ):

        super().__init__(message)

        self.message = message

        self.status_code = status_code

    def __str__(self):

        if self.status_code is not None:

            return (
                f"API Error {self.status_code}: "
                f"{self.message}"
            )

        return f"API Error: {self.message}"


# ================================================================
# SECTION 20 — VALIDATE API URL
# ================================================================

def validate_api_url(url):

    if not isinstance(url, str):

        return False

    try:

        parsed = urllib.parse.urlparse(url)

        return (

            parsed.scheme in ("http", "https")

            and bool(parsed.netloc)

        )

    except ValueError:

        return False


# ================================================================
# SECTION 21 — BUILD API URL
# ================================================================

def build_api_url(
    base_url,
    endpoint,
    parameters=None
):

    base_url = base_url.rstrip("/")

    endpoint = endpoint.lstrip("/")

    url = f"{base_url}/{endpoint}"

    if parameters:

        query = urllib.parse.urlencode(parameters)

        url = f"{url}?{query}"

    if not validate_api_url(url):

        raise ValueError("Invalid API URL.")

    return url


# ================================================================
# SECTION 22 — DECODE JSON RESPONSE
# ================================================================

def decode_json_response(response_bytes):

    try:

        text = response_bytes.decode("utf-8")

        return json.loads(text)

    except UnicodeDecodeError as error:

        raise APIError(
            f"Unable to decode response: {error}"
        )

    except json.JSONDecodeError as error:

        raise APIError(
            f"Invalid JSON response: {error}"
        )


# ================================================================
# SECTION 23 — BASIC HTTP REQUEST
# ================================================================

def send_http_request(
    url,
    method="GET",
    data=None,
    headers=None,
    timeout=DEFAULT_TIMEOUT
):

    if not validate_api_url(url):

        raise ValueError("Invalid API URL.")

    method = method.upper()

    if method not in HTTP_METHODS:

        raise ValueError("Unsupported HTTP method.")

    request_data = None

    if data is not None:

        request_data = create_json_body(data)

    request_headers = create_request_headers()

    if headers:

        request_headers.update(headers)

    request = urllib.request.Request(

        url=url,

        data=request_data,

        headers=request_headers,

        method=method

    )

    try:

        with urllib.request.urlopen(
            request,
            timeout=timeout
        ) as response:

            body = response.read()

            if body:

                try:

                    response_data = decode_json_response(
                        body
                    )

                except APIError:

                    response_data = body.decode(
                        "utf-8",
                        errors="replace"
                    )

            else:

                response_data = None

            return APIResponse(

                status_code=response.status,

                data=response_data,

                headers=dict(response.headers)

            )

    except urllib.error.HTTPError as error:

        body = error.read()

        try:

            error_data = decode_json_response(body)

        except APIError:

            error_data = body.decode(
                "utf-8",
                errors="replace"
            )

        return APIResponse(

            status_code=error.code,

            data=error_data,

            headers=dict(error.headers),

            error=str(error)

        )

    except urllib.error.URLError as error:

        raise APIError(
            f"Connection failed: {error.reason}"
        )

    except TimeoutError:

        raise APIError("The request timed out.")

    except OSError as error:

        raise APIError(
            f"Network error: {error}"
        )


# ================================================================
# SECTION 24 — GET REQUEST
# ================================================================

def get_request(endpoint):

    url = build_api_url(
        BASE_URL,
        endpoint
    )

    return send_http_request(
        url,
        method="GET"
    )


# ================================================================
# SECTION 25 — GET REQUEST WITH PARAMETERS
# ================================================================

def get_with_parameters(
    endpoint,
    parameters
):

    url = build_api_url(
        BASE_URL,
        endpoint,
        parameters
    )

    return send_http_request(
        url,
        method="GET"
    )


# ================================================================
# SECTION 26 — POST REQUEST
# ================================================================

def post_request(
    endpoint,
    payload
):

    url = build_api_url(
        BASE_URL,
        endpoint
    )

    return send_http_request(

        url,

        method="POST",

        data=payload

    )


# ================================================================
# SECTION 27 — PUT REQUEST
# ================================================================

def put_request(
    endpoint,
    payload
):

    url = build_api_url(
        BASE_URL,
        endpoint
    )

    return send_http_request(

        url,

        method="PUT",

        data=payload

    )


# ================================================================
# SECTION 28 — PATCH REQUEST
# ================================================================

def patch_request(
    endpoint,
    payload
):

    url = build_api_url(
        BASE_URL,
        endpoint
    )

    return send_http_request(

        url,

        method="PATCH",

        data=payload

    )


# ================================================================
# SECTION 29 — DELETE REQUEST
# ================================================================

def delete_request(endpoint):

    url = build_api_url(
        BASE_URL,
        endpoint
    )

    return send_http_request(

        url,

        method="DELETE"

    )


# ================================================================
# SECTION 30 — API RETRY MECHANISM
# ================================================================

def request_with_retries(
    url,
    method="GET",
    data=None,
    retries=MAX_RETRIES,
    delay=RETRY_DELAY
):

    last_error = None

    for attempt in range(1, retries + 1):

        try:

            logger.info(
                "API attempt %s of %s",
                attempt,
                retries
            )

            return send_http_request(

                url,

                method=method,

                data=data

            )

        except APIError as error:

            last_error = error

            logger.warning(
                "Request failed: %s",
                error
            )

            if attempt < retries:

                time.sleep(delay * attempt)

    raise APIError(
        f"All retry attempts failed: {last_error}"
    )


# ================================================================
# SECTION 31 — RESPONSE VALIDATION
# ================================================================

def validate_api_response(response):

    if not isinstance(response, APIResponse):

        raise TypeError(
            "Expected an APIResponse object."
        )

    if not response.successful:

        raise APIError(
            "API returned an unsuccessful response.",
            response.status_code
        )

    return True


# ================================================================
# SECTION 32 — EXTRACT RESPONSE DATA
# ================================================================

def extract_response_data(response):

    validate_api_response(response)

    return response.data


# ================================================================
# SECTION 33 — USER DATA VALIDATION
# ================================================================

def validate_user(user):

    required_fields = [
        "id",
        "name",
        "username",
        "email"
    ]

    errors = []

    if not isinstance(user, dict):

        return ["User must be a dictionary."]

    for field in required_fields:

        if field not in user:

            errors.append(
                f"Missing field: {field}"
            )

    if "name" in user:

        if not isinstance(user["name"], str):

            errors.append(
                "Name must be a string."
            )

    if "email" in user:

        if not isinstance(user["email"], str):

            errors.append(
                "Email must be a string."
            )

    return errors


# ================================================================
# SECTION 34 — DISPLAY API DATA
# ================================================================

def display_api_data(data):

    print("\nAPI DATA")

    print("=" * 60)

    if isinstance(data, list):

        for index, item in enumerate(data, start=1):

            print(f"\nRecord {index}")

            print(json.dumps(item, indent=4))

    elif isinstance(data, dict):

        print(json.dumps(data, indent=4))

    else:

        print(data)


# ================================================================
# SECTION 35 — USER API SERVICE
# ================================================================

class UserAPIService:

    def __init__(self, base_url=BASE_URL):

        self.base_url = base_url.rstrip("/")

    def get_users(self):

        url = build_api_url(
            self.base_url,
            "users"
        )

        return send_http_request(url)

    def get_user(self, user_id):

        url = build_api_url(
            self.base_url,
            f"users/{user_id}"
        )

        return send_http_request(url)

    def create_user(self, user_data):

        url = build_api_url(
            self.base_url,
            "users"
        )

        return send_http_request(

            url,

            method="POST",

            data=user_data

        )

    def update_user(
        self,
        user_id,
        user_data
    ):

        url = build_api_url(
            self.base_url,
            f"users/{user_id}"
        )

        return send_http_request(

            url,

            method="PUT",

            data=user_data

        )

    def delete_user(self, user_id):

        url = build_api_url(
            self.base_url,
            f"users/{user_id}"
        )

        return send_http_request(

            url,

            method="DELETE"

        )


# ================================================================
# SECTION 36 — POSTS API SERVICE
# ================================================================

class PostsAPIService:

    def __init__(self, base_url=BASE_URL):

        self.base_url = base_url.rstrip("/")

    def get_posts(self):

        return send_http_request(
            f"{self.base_url}/posts"
        )

    def get_post(self, post_id):

        return send_http_request(
            f"{self.base_url}/posts/{post_id}"
        )

    def get_user_posts(self, user_id):

        url = build_api_url(

            self.base_url,

            "posts",

            {"userId": user_id}

        )

        return send_http_request(url)

    def create_post(self, post_data):

        return send_http_request(

            f"{self.base_url}/posts",

            method="POST",

            data=post_data

        )


# ================================================================
# SECTION 37 — COMMENTS API SERVICE
# ================================================================

class CommentsAPIService:

    def __init__(self, base_url=BASE_URL):

        self.base_url = base_url.rstrip("/")

    def get_comments(self):

        return send_http_request(
            f"{self.base_url}/comments"
        )

    def get_post_comments(self, post_id):

        url = build_api_url(

            self.base_url,

            "comments",

            {"postId": post_id}

        )

        return send_http_request(url)


# ================================================================
# SECTION 38 — API RESPONSE STATISTICS
# ================================================================

class APIStatistics:

    def __init__(self):

        self.total_requests = 0

        self.successful_requests = 0

        self.failed_requests = 0

        self.status_codes = {}

        self.total_response_time = 0.0

    def record(
        self,
        response,
        duration
    ):

        self.total_requests += 1

        self.total_response_time += duration

        code = response.status_code

        self.status_codes[code] = (
            self.status_codes.get(code, 0) + 1
        )

        if response.successful:

            self.successful_requests += 1

        else:

            self.failed_requests += 1

    def average_response_time(self):

        if self.total_requests == 0:

            return 0

        return (
            self.total_response_time
            / self.total_requests
        )

    def summary(self):

        return {

            "total_requests": self.total_requests,

            "successful_requests": self.successful_requests,

            "failed_requests": self.failed_requests,

            "average_response_time": (
                self.average_response_time()
            ),

            "status_codes": self.status_codes

        }


# ================================================================
# SECTION 39 — TIMED API REQUEST
# ================================================================

def timed_request(url):

    start = time.perf_counter()

    response = send_http_request(url)

    duration = time.perf_counter() - start

    print("\nREQUEST PERFORMANCE")

    print(f"Duration: {duration:.4f} seconds")

    return response, duration


# ================================================================
# SECTION 40 — SAFE API REQUEST
# ================================================================

def safe_api_request(url):

    try:

        response = send_http_request(url)

        if not response.successful:

            logger.warning(
                "Unsuccessful response: %s",
                response.status_code
            )

            return None

        return response.data

    except APIError as error:

        logger.error(
            "API request failed: %s",
            error
        )

        return None


# ================================================================
# SECTION 41 — API DATA FILTERING
# ================================================================

def filter_users_by_city(users, city):

    city = city.strip().lower()

    results = []

    for user in users:

        address = user.get("address", {})

        user_city = address.get(
            "city",
            ""
        ).lower()

        if user_city == city:

            results.append(user)

    return results


# ================================================================
# SECTION 42 — SEARCH API DATA
# ================================================================

def search_records(
    records,
    field,
    keyword
):

    keyword = str(keyword).lower()

    results = []

    for record in records:

        value = str(
            record.get(field, "")
        ).lower()

        if keyword in value:

            results.append(record)

    return results


# ================================================================
# SECTION 43 — SORT API RECORDS
# ================================================================

def sort_records(
    records,
    field,
    reverse=False
):

    return sorted(

        records,

        key=lambda record: str(
            record.get(field, "")
        ).lower(),

        reverse=reverse

    )


# ================================================================
# SECTION 44 — SAVE API RESPONSE TO JSON
# ================================================================

def save_api_data(filename, data):

    try:

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(
            "API data saved to %s",
            filename
        )

        return True

    except (OSError, TypeError, ValueError) as error:

        logger.error(
            "Could not save API data: %s",
            error
        )

        return False


# ================================================================
# SECTION 45 — LOAD SAVED API DATA
# ================================================================

def load_api_data(filename):

    try:

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except FileNotFoundError:

        logger.error("Saved data file not found.")

    except json.JSONDecodeError:

        logger.error("Saved data contains invalid JSON.")

    except OSError as error:

        logger.error(
            "Could not read saved data: %s",
            error
        )

    return None


# ================================================================
# SECTION 46 — API REQUEST IDENTIFIER
# ================================================================

def generate_request_id():

    return str(uuid.uuid4())


# ================================================================
# SECTION 47 — AUTHENTICATION CONCEPTS
# ================================================================

def explain_authentication():

    print("""
API AUTHENTICATION

Authentication helps an API verify the identity
of the application or user making a request.

Common approaches:

1. API keys
2. Bearer tokens
3. OAuth 2.0
4. Session-based authentication

IMPORTANT:

Never publish private API keys.

Never hardcode real credentials into public
GitHub repositories.

Use environment variables or secure secret storage.
    """)


# ================================================================
# SECTION 48 — BEARER TOKEN HEADER EXAMPLE
# ================================================================

def create_bearer_headers(token):

    if not token:

        raise ValueError(
            "A non-empty token is required."
        )

    return {

        "Authorization": f"Bearer {token}",

        "Accept": "application/json"

    }


# ================================================================
# SECTION 49 — PAGINATION CONCEPT
# ================================================================

def explain_pagination():

    print("""
API PAGINATION

Pagination divides a large dataset into smaller
groups called pages.

Example:

GET /posts?_page=1&_limit=10

This requests the first page containing up to
ten records on an API that supports these parameters.

Advantages:

1. Reduces response sizes.
2. Improves application responsiveness.
3. Helps manage large datasets.
4. Reduces unnecessary data transfer.
    """)


# ================================================================
# SECTION 50 — MAIN API DEMONSTRATION
# ================================================================

def run_api_demonstration():

    display_introduction()

    explain_api()

    explain_client_server()

    api_communication_steps()

    explain_rest()

    explain_endpoints()

    explain_http_methods()

    explain_status_codes()

    explain_headers()

    demonstrate_query_parameters()

    explain_authentication()

    explain_pagination()


# ================================================================
# SECTION 51 — API CLIENT DEMONSTRATION
# ================================================================

def demonstrate_user_api():

    service = UserAPIService()

    try:

        response = service.get_user(1)

        response.display()

        if response.successful:

            display_api_data(response.data)

        else:

            logger.warning(
                "Unable to retrieve user."
            )

    except APIError as error:

        logger.error(
            "User API demonstration failed: %s",
            error
        )


# ================================================================
# SECTION 52 — POSTS API DEMONSTRATION
# ================================================================

def demonstrate_posts_api():

    service = PostsAPIService()

    try:

        response = service.get_post(1)

        if response.successful:

            display_api_data(response.data)

        else:

            logger.warning(
                "Could not retrieve post."
            )

    except APIError as error:

        logger.error(
            "Posts API error: %s",
            error
        )


# ================================================================
# SECTION 53 — REQUEST VALIDATION EXERCISE
# ================================================================

def request_validation_exercise():

    test_urls = [

        "https://example.com",

        "http://localhost:8000",

        "invalid-url",

        "ftp://example.com",

        ""

    ]

    print("\nURL VALIDATION EXERCISE")

    for url in test_urls:

        print(
            url,
            "=>",
            validate_api_url(url)
        )


# ================================================================
# SECTION 54 — STATUS CODE EXERCISE
# ================================================================

def status_code_exercise():

    test_codes = [

        200,

        201,

        204,

        301,

        400,

        401,

        403,

        404,

        429,

        500,

        503

    ]

    for code in test_codes:

        display_status_information(code)


# ================================================================
# SECTION 55 — TEST JSON SERIALIZATION
# ================================================================

def test_json_serialization():

    data = {

        "name": "Abdulsamad",

        "lesson": 15,

        "topic": "APIs",

        "completed": True

    }

    serialized = json.dumps(data)

    recovered = json.loads(serialized)

    assert recovered == data

    print("JSON serialization test passed.")


# ================================================================
# SECTION 56 — TEST API RESPONSE MODEL
# ================================================================

def test_api_response_model():

    response = APIResponse(

        status_code=200,

        data={"message": "Success"}

    )

    assert response.successful is True

    assert response.status_category == "Successful"

    print("API response model test passed.")


# ================================================================
# SECTION 57 — TEST URL VALIDATION
# ================================================================

def test_url_validation():

    assert validate_api_url(
        "https://example.com"
    )

    assert not validate_api_url(
        "invalid-url"
    )

    assert not validate_api_url(
        "ftp://example.com"
    )

    print("URL validation tests passed.")


# ================================================================
# SECTION 58 — TEST USER VALIDATION
# ================================================================

def test_user_validation():

    user = {

        "id": 1,

        "name": "Abdulsamad",

        "username": "abdulsamad",

        "email": "example@example.com"

    }

    errors = validate_user(user)

    assert errors == []

    print("User validation test passed.")


# ================================================================
# SECTION 59 — RUN LOCAL TESTS
# ================================================================

def run_local_tests():

    print("\nRUNNING LOCAL TESTS")

    test_json_serialization()

    test_api_response_model()

    test_url_validation()

    test_user_validation()

    print("\nALL LOCAL TESTS COMPLETED.")


# ================================================================
# SECTION 60 — APPLICATION MENU
# ================================================================

def display_menu():

    print("\nDAY 15 API LEARNING MENU")

    print("1. Introduction")

    print("2. HTTP methods")

    print("3. HTTP status codes")

    print("4. URL validation")

    print("5. JSON serialization test")

    print("6. Run local tests")

    print("7. User API demonstration")

    print("8. Posts API demonstration")

    print("0. Exit")


# ================================================================
# SECTION 61 — INTERACTIVE APPLICATION
# ================================================================

def interactive_application():

    while True:

        display_menu()

        choice = input(
            "\nSelect an option: "
        ).strip()

        if choice == "1":

            run_api_demonstration()

        elif choice == "2":

            explain_http_methods()

        elif choice == "3":

            status_code_exercise()

        elif choice == "4":

            request_validation_exercise()

        elif choice == "5":

            test_json_serialization()

        elif choice == "6":

            run_local_tests()

        elif choice == "7":

            demonstrate_user_api()

        elif choice == "8":

            demonstrate_posts_api()

        elif choice == "0":

            print("Exiting Day 15 application.")

            break

        else:

            print("Invalid selection. Try again.")


# ================================================================
# SECTION 62 — PROGRAM ENTRY POINT
# ================================================================

if __name__ == "__main__":

    interactive_application()


# ================================================================
# END OF PART 1
# ================================================================
