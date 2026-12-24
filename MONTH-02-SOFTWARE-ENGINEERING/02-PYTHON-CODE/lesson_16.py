"""
DAY 16 — INTEGRATION AND API TESTING
Real SQLite, a real HTTP server, a real client. No mocks anywhere.

The feature: a tiny study API.

    POST /sessions   {"minutes": 30}  → 201 {"id": 1, "total": 30}
    GET  /sessions                    → 200 {"sessions": [...]}
    GET  /total                       → 200 {"total": 30}

Two things are demonstrated, not just asserted:

    database isolation   the :memory: trap, a shared file leaking between
                         tests, rollback isolation, and a fresh file per test
    the API contract     status codes, JSON bodies and persisted effects,
                         observed through urllib against a live server

Usage
    python lesson_16.py

Exit code
    0  every check passed, including the ones that demonstrate a hazard
    1  the database or the API did not behave as this lesson claims
"""

from __future__ import annotations

import json
import sqlite3
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from contextlib import closing, contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# ---------------------------------------------------------------------------
# The repository: one connection per caller, schema applied on construction
# ---------------------------------------------------------------------------


class SqliteRepository:
    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS sessions (id INTEGER PRIMARY KEY, minutes INTEGER NOT NULL)"
        )

    def add(self, minutes: int) -> int:
        cursor = self.connection.execute("INSERT INTO sessions (minutes) VALUES (?)", (minutes,))
        self.connection.commit()
        return int(cursor.lastrowid)

    def all(self) -> list[dict]:
        rows = self.connection.execute("SELECT id, minutes FROM sessions ORDER BY id").fetchall()
        return [{"id": row[0], "minutes": row[1]} for row in rows]

    def total(self) -> int:
        return sum(session["minutes"] for session in self.all())

    def count(self) -> int:
        return int(self.connection.execute("SELECT COUNT(*) FROM sessions").fetchone()[0])


# ---------------------------------------------------------------------------
# The HTTP layer: a connection per request, which is why :memory: cannot work
# ---------------------------------------------------------------------------
def make_handler(db_path: Path):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args) -> None:
            pass  # keep test output readable

        def respond(self, status: int, payload: dict) -> None:
            body = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self) -> None:
            if self.path != "/sessions":
                self.respond(404, {"error": "not found"})
                return
            length = int(self.headers.get("Content-Length", 0))
            raw = self.rfile.read(length)
            try:
                payload = json.loads(raw)
            except (json.JSONDecodeError, UnicodeDecodeError):
                self.respond(400, {"error": "invalid json"})
                return
            minutes = payload.get("minutes") if isinstance(payload, dict) else None
            if not isinstance(minutes, int) or isinstance(minutes, bool) or minutes <= 0:
                self.respond(422, {"error": "minutes must be a positive integer"})
                return
            with closing(sqlite3.connect(db_path)) as connection:
                repo = SqliteRepository(connection)
                session_id = repo.add(minutes)
                total = repo.total()
            self.respond(201, {"id": session_id, "total": total})

        def do_GET(self) -> None:
            if self.path not in ("/sessions", "/total"):
                self.respond(404, {"error": "not found"})
                return
            with closing(sqlite3.connect(db_path)) as connection:
                repo = SqliteRepository(connection)
                if self.path == "/sessions":
                    self.respond(200, {"sessions": repo.all()})
                else:
                    self.respond(200, {"total": repo.total()})

        def do_DELETE(self) -> None:
            self.respond(405, {"error": "method not allowed"})

    return Handler


@contextmanager
def running_server(db_path: Path):
    """Start on an ephemeral port, and always shut down cleanly."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(db_path))
    thread = threading.Thread(target=lambda: server.serve_forever(poll_interval=0.05), daemon=True)
    thread.start()
    stats["servers"] += 1
    try:
        yield server.server_address[1]
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


# ---------------------------------------------------------------------------
# A real client. The empty ProxyHandler matters: a developer machine may have
# HTTP_PROXY set, and a test of localhost must not go through a proxy.
# ---------------------------------------------------------------------------
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
stats = {"servers": 0, "requests": 0}


def request(port: int, method: str, path: str, body: bytes | None = None) -> tuple[int, dict]:
    stats["requests"] += 1
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=body, method=method)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with OPENER.open(req, timeout=10) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def post_json(port: int, payload) -> tuple[int, dict]:
    return request(port, "POST", "/sessions", json.dumps(payload).encode())


# ---------------------------------------------------------------------------
# A tiny harness, in the same shape as Days 13-15
# ---------------------------------------------------------------------------
Check = tuple[str, Callable[[], None]]


def failures(checks: list[Check]) -> list[str]:
    messages: list[str] = []
    for name, check in checks:
        try:
            check()
        except AssertionError as error:
            messages.append(f"{name}: {error}")
    return messages


# ---- part one: database isolation -----------------------------------------
def isolation_suite() -> list[Check]:
    def memory_databases_are_per_connection():
        first = sqlite3.connect(":memory:")
        SqliteRepository(first).add(30)
        second = sqlite3.connect(":memory:")
        try:
            second.execute("SELECT COUNT(*) FROM sessions").fetchone()
        except sqlite3.OperationalError as error:
            assert "no such table" in str(error), error
        else:
            raise AssertionError("the second connection saw the first one's schema")
        # And even after the schema is created here, the other database's rows
        # are nowhere to be seen: this is a different database, not an empty view.
        assert SqliteRepository(second).count() == 0
        first.close()
        second.close()

    def a_shared_file_leaks_between_tests():
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "shared.db"
            with closing(sqlite3.connect(path)) as connection:
                SqliteRepository(connection).add(30)  # "test one" writes and commits
            with closing(sqlite3.connect(path)) as connection:
                count = SqliteRepository(connection).count()  # "test two" inherits the row
            assert count == 1, f"expected the leak to be visible, saw {count}"

    def rollback_undoes_a_tests_writes():
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "rollback.db"
            with closing(sqlite3.connect(path)) as connection:
                repo = SqliteRepository(connection)
                repo.connection.execute("INSERT INTO sessions (minutes) VALUES (30)")
                # No commit: this is how a test leaves the database when it rolls back.
                connection.rollback()
                assert repo.count() == 0, "the rolled-back row survived"

    def a_fresh_database_per_test_starts_empty():
        with tempfile.TemporaryDirectory() as folder:
            for index in range(2):
                path = Path(folder) / f"test_{index}.db"
                with closing(sqlite3.connect(path)) as connection:
                    repo = SqliteRepository(connection)
                    assert repo.count() == 0, f"test {index} did not start empty"
                    repo.add(30)

    return [
        ("memory databases are per connection", memory_databases_are_per_connection),
        ("a shared file leaks between tests", a_shared_file_leaks_between_tests),
        ("rollback undoes a test's writes", rollback_undoes_a_tests_writes),
        ("a fresh database per test starts empty", a_fresh_database_per_test_starts_empty),
    ]


# ---- part two: the API, through a real client ------------------------------
def api_suite() -> list[Check]:
    def post_creates_and_returns_the_total():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            status, body = post_json(port, {"minutes": 30})
            assert status == 201, status
            assert body == {"id": 1, "total": 30}, body

    def two_posts_persist_across_requests():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            post_json(port, {"minutes": 30})
            post_json(port, {"minutes": 45})
            status, body = request(port, "GET", "/total")
            assert status == 200
            assert body == {"total": 75}, body
            _, listing = request(port, "GET", "/sessions")
            assert len(listing["sessions"]) == 2, listing

    def malformed_json_is_a_400():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            status, body = request(port, "POST", "/sessions", b"{not json")
            assert status == 400, status
            assert body["error"] == "invalid json", body

    def negative_minutes_is_a_422():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            status, _ = post_json(port, {"minutes": -5})
            assert status == 422, status
            _, body = request(port, "GET", "/total")
            assert body == {"total": 0}, "a rejected write must not persist"

    def wrong_types_are_a_422():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            for payload in ({"minutes": True}, {"minutes": 30.5}, {"minutes": "30"}):
                status, _ = post_json(port, payload)
                assert status == 422, (payload, status)

    def unknown_paths_are_a_404():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            status, _ = request(port, "GET", "/nope")
            assert status == 404, status

    def the_wrong_method_is_a_405():
        with tempfile.TemporaryDirectory() as folder, running_server(Path(folder) / "api.db") as port:
            status, _ = request(port, "DELETE", "/sessions")
            assert status == 405, status

    def data_survives_a_server_restart():
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "api.db"
            with running_server(path) as port:
                post_json(port, {"minutes": 30})
                post_json(port, {"minutes": 45})
            with running_server(path) as port:
                status, body = request(port, "GET", "/total")
                assert status == 200
                assert body == {"total": 75}, "the restart lost committed data"

    return [
        ("post creates and returns the total", post_creates_and_returns_the_total),
        ("two posts persist across requests", two_posts_persist_across_requests),
        ("malformed json is a 400", malformed_json_is_a_400),
        ("negative minutes is a 422", negative_minutes_is_a_422),
        ("wrong types are a 422", wrong_types_are_a_422),
        ("unknown paths are a 404", unknown_paths_are_a_404),
        ("the wrong method is a 405", the_wrong_method_is_a_405),
        ("data survives a server restart", data_survives_a_server_restart),
    ]


def main() -> int:
    started = time.perf_counter()
    suites = {"DATABASE ISOLATION": isolation_suite(), "API, THROUGH A REAL CLIENT": api_suite()}

    all_failures: list[str] = []
    total = 0
    for title, checks in suites.items():
        print(f"{title}\n")
        for name, check in checks:
            total += 1
            try:
                check()
                print(f"  PASS  {name}")
            except AssertionError as error:
                all_failures.append(f"{name}: {error}")
                print(f"  FAIL  {name}  →  {error}")
        print()

    elapsed = (time.perf_counter() - started) * 1000
    checks = [
        ("every check passed", not all_failures),
        ("the API was exercised through real HTTP", stats["requests"] >= 15),
        ("the server really restarted", stats["servers"] >= 9),
    ]

    print("-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    print(
        f"{total - len(all_failures)}/{total} checks, "
        f"{stats['requests']} real HTTP requests, "
        f"{stats['servers']} server starts, {elapsed:.0f} ms"
    )
    print("-" * 66)

    if all(ok for _, ok in checks):
        print("Real database, real server, real client — and the hazards are on the record.")
        return 0

    print("The integration story is not what this lesson claims.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
