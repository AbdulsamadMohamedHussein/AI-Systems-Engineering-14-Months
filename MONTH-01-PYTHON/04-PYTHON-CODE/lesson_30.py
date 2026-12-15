"""
============================================================
DAY 30 — MONTH 01 CAPSTONE: STUDY TRACKER API
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

A complete layered service combining Month 01:

1.  Dataclasses and type hints
2.  Custom exception hierarchy
3.  Repository pattern with parameterised SQL
4.  Service layer with validation
5.  SQLite persistence with constraints and indexes
6.  Flask application factory and blueprint
7.  REST design with correct status codes
8.  Error handling mapped to HTTP
9.  Request logging and timing headers
10. CLI report generator
11. Full offline test suite
12. Persistence across restarts

Run:  python lesson_30.py
      python lesson_30.py report --database study.db --format md

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import argparse
import json
import logging
import os
import sqlite3
import tempfile
import time
import unittest
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

from flask import Blueprint, Flask, current_app, g, jsonify, request

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger("day30")


# ==========================================================
# SECTION 1: THE DATA MODEL
# ==========================================================

SCHEMA = """
CREATE TABLE IF NOT EXISTS sessions (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    topic      TEXT    NOT NULL,
    minutes    INTEGER NOT NULL CHECK (minutes BETWEEN 1 AND 600),
    studied_on TEXT    NOT NULL,
    notes      TEXT    NOT NULL DEFAULT '',
    created_at TEXT    NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sessions_topic ON sessions(topic);
CREATE INDEX IF NOT EXISTS idx_sessions_date  ON sessions(studied_on);
"""

MIN_MINUTES = 1
MAX_MINUTES = 600
MAX_TOPIC_LENGTH = 60
MAX_NOTES_LENGTH = 1000
MAX_LIMIT = 200


@dataclass(frozen=True)
class Session:
    topic: str
    minutes: int
    studied_on: str
    notes: str = ""


print("\n" + "=" * 65)
print("SECTION 1: THE DATA MODEL")
print("=" * 65)

print("Table sessions: id, topic, minutes, studied_on, notes, created_at")
print("Constraints: minutes BETWEEN 1 AND 600, topic NOT NULL")
print("Indexes: topics and study dates")


# ==========================================================
# SECTION 2: ERRORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: TYPED ERRORS")
print("=" * 65)


class AppError(Exception):
    status = 400

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class BadRequest(AppError):
    status = 400


class NotFound(AppError):
    status = 404


class ValidationError(AppError):
    status = 422


print("BadRequest=400 | NotFound=404 | ValidationError=422")
print("One error shape: {\"error\": \"...\"}")


# ==========================================================
# SECTION 3: STORAGE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: STORAGE")
print("=" * 65)


def connect(database: str | Path) -> sqlite3.Connection:
    connection = sqlite3.connect(str(database))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    return connection


def init_db(database: str | Path) -> None:
    connection = connect(database)

    try:
        connection.executescript(SCHEMA)
        connection.commit()
    finally:
        connection.close()


class SessionRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection

    def add(self, session: Session) -> int:
        with self.connection:
            cursor = self.connection.execute(
                """
                INSERT INTO sessions (topic, minutes, studied_on, notes, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    session.topic,
                    session.minutes,
                    session.studied_on,
                    session.notes,
                    datetime.now().isoformat(timespec="seconds"),
                ),
            )

        return int(cursor.lastrowid)

    def get(self, session_id: int) -> dict | None:
        row = self.connection.execute(
            "SELECT * FROM sessions WHERE id = ?",
            (session_id,),
        ).fetchone()

        return dict(row) if row else None

    def list(self, topic: str | None = None, limit: int = 50) -> list[dict]:
        if topic:
            rows = self.connection.execute(
                """
                SELECT * FROM sessions
                WHERE LOWER(topic) = LOWER(?)
                ORDER BY studied_on DESC, id DESC
                LIMIT ?
                """,
                (topic, limit),
            ).fetchall()
        else:
            rows = self.connection.execute(
                """
                SELECT * FROM sessions
                ORDER BY studied_on DESC, id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

        return [dict(row) for row in rows]

    def update(self, session_id: int, fields: dict) -> dict | None:
        allowed = {"topic", "minutes", "studied_on", "notes"}
        updates = {key: value for key, value in fields.items() if key in allowed}

        if not updates:
            return self.get(session_id)

        assignments = ", ".join(f"{column} = ?" for column in updates)
        parameters = [*updates.values(), session_id]

        with self.connection:
            self.connection.execute(
                f"UPDATE sessions SET {assignments} WHERE id = ?",
                parameters,
            )

        return self.get(session_id)

    def delete(self, session_id: int) -> bool:
        with self.connection:
            cursor = self.connection.execute(
                "DELETE FROM sessions WHERE id = ?",
                (session_id,),
            )

        return cursor.rowcount > 0

    def stats(self) -> dict:
        row = self.connection.execute(
            """
            SELECT COUNT(*)                        AS sessions,
                   COALESCE(SUM(minutes), 0)        AS total_minutes,
                   COALESCE(AVG(minutes), 0)        AS average_minutes,
                   COUNT(DISTINCT topic)            AS topics
            FROM sessions
            """
        ).fetchone()

        return {
            "sessions": row["sessions"],
            "total_minutes": int(row["total_minutes"]),
            "average_minutes": round(float(row["average_minutes"]), 1),
            "topics": row["topics"],
        }

    def topic_breakdown(self) -> list[dict]:
        rows = self.connection.execute(
            """
            SELECT topic,
                   COUNT(*)      AS sessions,
                   SUM(minutes)  AS minutes
            FROM sessions
            GROUP BY topic
            ORDER BY minutes DESC, topic ASC
            """
        ).fetchall()

        return [dict(row) for row in rows]

    def recent_minutes(self, days: int = 7) -> int:
        since = (date.today() - timedelta(days=days - 1)).isoformat()

        row = self.connection.execute(
            """
            SELECT COALESCE(SUM(minutes), 0) AS minutes
            FROM sessions
            WHERE studied_on >= ?
            """,
            (since,),
        ).fetchone()

        return int(row["minutes"])


print("SessionRepository: add, get, list, update, delete, stats,")
print("                    topic_breakdown, recent_minutes")
print("All SQL is parameterised; updates use a column whitelist.")


# ==========================================================
# SECTION 4: VALIDATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: VALIDATION")
print("=" * 65)


def parse_topic(value) -> str:
    if not isinstance(value, str):
        raise ValidationError("topic must be a string")

    cleaned = value.strip()

    if not cleaned:
        raise ValidationError("topic must not be empty")

    if len(cleaned) > MAX_TOPIC_LENGTH:
        raise ValidationError(f"topic must be at most {MAX_TOPIC_LENGTH} characters")

    return cleaned


def parse_minutes(value) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValidationError("minutes must be an integer")

    if not MIN_MINUTES <= value <= MAX_MINUTES:
        raise ValidationError(
            f"minutes must be between {MIN_MINUTES} and {MAX_MINUTES}"
        )

    return value


def parse_date(value) -> str:
    if not isinstance(value, str):
        raise ValidationError("studied_on must be an ISO date string")

    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise ValidationError("studied_on must be YYYY-MM-DD") from error

    if parsed > date.today():
        raise ValidationError("studied_on cannot be in the future")

    return parsed.isoformat()


def parse_notes(value) -> str:
    if value is None:
        return ""

    if not isinstance(value, str):
        raise ValidationError("notes must be a string")

    cleaned = value.strip()

    if len(cleaned) > MAX_NOTES_LENGTH:
        raise ValidationError(f"notes must be at most {MAX_NOTES_LENGTH} characters")

    return cleaned


def validate_session(payload, partial: bool = False) -> dict:
    if not isinstance(payload, dict):
        raise ValidationError("body must be a JSON object")

    cleaned: dict = {}

    if "topic" in payload:
        cleaned["topic"] = parse_topic(payload["topic"])
    elif not partial:
        raise ValidationError("topic is required")

    if "minutes" in payload:
        cleaned["minutes"] = parse_minutes(payload["minutes"])
    elif not partial:
        raise ValidationError("minutes is required")

    if "studied_on" in payload:
        cleaned["studied_on"] = parse_date(payload["studied_on"])
    elif not partial:
        raise ValidationError("studied_on is required")

    if "notes" in payload:
        cleaned["notes"] = parse_notes(payload["notes"])

    return cleaned


print("Rules: topic 1-60 chars | minutes 1-600 integer")
print("       studied_on ISO date, not future | notes <= 1000 chars")


# ==========================================================
# SECTION 5: THE SERVICE LAYER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: THE SERVICE LAYER")
print("=" * 65)


class StudyService:
    def __init__(self, repository: SessionRepository) -> None:
        self.repository = repository

    def log_session(self, payload) -> dict:
        cleaned = validate_session(payload)
        session = Session(**cleaned)

        session_id = self.repository.add(session)
        created = self.repository.get(session_id)

        logger.info("Created session id=%s topic=%s", session_id, session.topic)
        return created

    def get_session(self, session_id: int) -> dict:
        session = self.repository.get(session_id)

        if session is None:
            raise NotFound("session not found")

        return session

    def list_sessions(self, topic: str | None, limit: int) -> list[dict]:
        return self.repository.list(topic=topic, limit=limit)

    def update_session(self, session_id: int, payload) -> dict:
        self.get_session(session_id)

        cleaned = validate_session(payload, partial=True)

        if not cleaned:
            raise ValidationError("no fields to update")

        updated = self.repository.update(session_id, cleaned)

        if updated is None:
            raise NotFound("session not found")

        return updated

    def delete_session(self, session_id: int) -> None:
        if not self.repository.delete(session_id):
            raise NotFound("session not found")

    def statistics(self) -> dict:
        stats = self.repository.stats()
        stats["last_7_days_minutes"] = self.repository.recent_minutes(7)
        return stats

    def topics(self) -> list[dict]:
        return self.repository.topic_breakdown()


print("StudyService: log, get, list, update, delete, statistics, topics")


# ==========================================================
# SECTION 6: THE API BLUEPRINT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: THE API BLUEPRINT")
print("=" * 65)

api = Blueprint("api_v1", __name__, url_prefix="/api/v1")


def service() -> StudyService:
    return StudyService(SessionRepository(g.db))


@api.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "study-tracker",
        "version": "1.0",
    })


@api.get("/sessions")
def list_sessions():
    raw_limit = request.args.get("limit")

    if raw_limit is None:
        limit = 50
    else:
        try:
            limit = int(raw_limit)
        except (TypeError, ValueError):
            raise BadRequest(
                f"limit must be an integer between 1 and {MAX_LIMIT}"
            ) from None

        if not 1 <= limit <= MAX_LIMIT:
            raise BadRequest(f"limit must be an integer between 1 and {MAX_LIMIT}")

    topic = request.args.get("topic")
    sessions = service().list_sessions(topic=topic, limit=limit)

    return jsonify({"sessions": sessions, "count": len(sessions)})


@api.get("/sessions/<int:session_id>")
def get_session(session_id: int):
    return jsonify(service().get_session(session_id))


@api.post("/sessions")
def create_session():
    payload = request.get_json(silent=True)

    if payload is None:
        raise BadRequest("body must be valid JSON")

    created = service().log_session(payload)
    return jsonify(created), 201


@api.patch("/sessions/<int:session_id>")
def update_session(session_id: int):
    payload = request.get_json(silent=True)

    if payload is None:
        raise BadRequest("body must be valid JSON")

    updated = service().update_session(session_id, payload)
    return jsonify(updated)


@api.delete("/sessions/<int:session_id>")
def delete_session(session_id: int):
    service().delete_session(session_id)
    return "", 204


@api.get("/stats")
def statistics():
    return jsonify(service().statistics())


@api.get("/topics")
def topics():
    breakdown = service().topics()
    return jsonify({"topics": breakdown, "count": len(breakdown)})


print("Blueprint api_v1 registered at /api/v1")
print("Routes: health, sessions, sessions/<id>, stats, topics")


# ==========================================================
# SECTION 7: THE APPLICATION FACTORY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: THE APPLICATION FACTORY")
print("=" * 65)


def create_app(config: dict | None = None) -> Flask:
    app = Flask(__name__)

    app.config.update(
        DATABASE=os.environ.get("STUDY_DB", "study.db"),
        MAX_CONTENT_LENGTH=1_000_000,
        TESTING=False,
    )

    if config:
        app.config.update(config)

    app.json.sort_keys = False
    app.register_blueprint(api)

    init_db(app.config["DATABASE"])

    @app.before_request
    def start_timer():
        g.started = time.perf_counter()

    @app.before_request
    def open_connection():
        if "db" not in g:
            g.db = connect(app.config["DATABASE"])

    @app.teardown_appcontext
    def close_connection(error=None):
        db = g.pop("db", None)

        if db is not None:
            db.close()

    @app.after_request
    def finish_request(response):
        elapsed = (time.perf_counter() - g.get("started", time.perf_counter())) * 1000

        response.headers["X-Elapsed-Ms"] = f"{elapsed:.1f}"

        logger.info(
            "%s %s -> %s (%.1f ms)",
            request.method, request.path, response.status_code, elapsed,
        )

        return response

    @app.errorhandler(AppError)
    def handle_app_error(error: AppError):
        return jsonify({"error": error.message}), error.status

    @app.errorhandler(404)
    def handle_not_found(error):
        return jsonify({"error": "resource not found"}), 404

    @app.errorhandler(405)
    def handle_method_not_allowed(error):
        return jsonify({"error": "method not allowed"}), 405

    return app


print("create_app(config) wires config, blueprint, db lifecycle,")
print("timing headers and error handlers.")


# ==========================================================
# SECTION 8: LIVE API DEMONSTRATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: LIVE API DEMONSTRATION")
print("=" * 65)

workspace = tempfile.TemporaryDirectory(prefix="day30_")
workspace_path = Path(workspace.name)
database = workspace_path / "study.db"

app = create_app({"TESTING": True, "DATABASE": str(database)})
client = app.test_client()

print("Database:", database)

health = client.get("/api/v1/health")
print("GET /health ->", health.status_code, health.get_json())

sample_sessions = [
    {"topic": "Python", "minutes": 90, "studied_on": "2026-12-10",
     "notes": "Decorators and closures"},
    {"topic": "SQL", "minutes": 60, "studied_on": "2026-12-11",
     "notes": "Joins and aggregates"},
    {"topic": "Python", "minutes": 45, "studied_on": "2026-12-12"},
    {"topic": "Flask", "minutes": 120, "studied_on": "2026-12-13",
     "notes": "Blueprints and factories"},
    {"topic": "Python", "minutes": 30, "studied_on": "2026-12-14"},
]

for payload in sample_sessions:
    response = client.post("/api/v1/sessions", json=payload)
    print("POST /sessions ->", response.status_code,
          response.get_json().get("id"), response.get_json().get("topic"))

listing = client.get("/api/v1/sessions?limit=3")
print("GET /sessions?limit=3 ->", listing.status_code,
      "count:", listing.get_json()["count"])

python_only = client.get("/api/v1/sessions?topic=python")
print("GET /sessions?topic=python ->", python_only.status_code,
      "count:", python_only.get_json()["count"])

single = client.get("/api/v1/sessions/1")
print("GET /sessions/1 ->", single.status_code, single.get_json())

patched = client.patch("/api/v1/sessions/3", json={"minutes": 75})
print("PATCH /sessions/3 ->", patched.status_code, patched.get_json()["minutes"])

stats = client.get("/api/v1/stats")
print("GET /stats ->", stats.status_code, stats.get_json())

topics = client.get("/api/v1/topics")
print("GET /topics ->", topics.status_code, topics.get_json())

print("--- failure paths ---")

missing = client.get("/api/v1/sessions/999")
print("missing ->", missing.status_code, missing.get_json())

bad_topic = client.post("/api/v1/sessions", json={
    "topic": "", "minutes": 30, "studied_on": "2026-12-14",
})
print("empty topic ->", bad_topic.status_code, bad_topic.get_json())

bad_minutes = client.post("/api/v1/sessions", json={
    "topic": "Python", "minutes": 601, "studied_on": "2026-12-14",
})
print("minutes 601 ->", bad_minutes.status_code, bad_minutes.get_json())

future = (date.today() + timedelta(days=1)).isoformat()
future_date = client.post("/api/v1/sessions", json={
    "topic": "Python", "minutes": 30, "studied_on": future,
})
print("future date ->", future_date.status_code, future_date.get_json())

bad_date = client.post("/api/v1/sessions", json={
    "topic": "Python", "minutes": 30, "studied_on": "14-12-2026",
})
print("bad date ->", bad_date.status_code, bad_date.get_json())

malformed = client.post("/api/v1/sessions", data="nope",
                        content_type="application/json")
print("malformed json ->", malformed.status_code, malformed.get_json())

bad_limit = client.get("/api/v1/sessions?limit=0")
print("limit 0 ->", bad_limit.status_code, bad_limit.get_json())

removed = client.delete("/api/v1/sessions/5")
print("DELETE /sessions/5 ->", removed.status_code)
print("DELETE again ->", client.delete("/api/v1/sessions/5").status_code)

print("timing header:", listing.headers.get("X-Elapsed-Ms"), "ms")


# ==========================================================
# SECTION 9: PERSISTENCE ACROSS RESTARTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: PERSISTENCE ACROSS RESTARTS")
print("=" * 65)


def read_all(database_path: str | Path) -> list[dict]:
    connection = connect(database_path)
    try:
        return SessionRepository(connection).list(limit=100)
    finally:
        connection.close()


before_count = len(read_all(database))

second_app = create_app({"TESTING": True, "DATABASE": str(database)})
second_client = second_app.test_client()
after_count = len(second_client.get("/api/v1/sessions?limit=100").get_json()["sessions"])

print("Sessions before new app instance:", before_count)
print("Sessions visible in new app instance:", after_count)
print("Persistence proven:", before_count == after_count)


# ==========================================================
# SECTION 10: CLI REPORT GENERATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: CLI REPORT GENERATOR")
print("=" * 65)


def render_markdown(stats: dict, topics: list[dict], days: int) -> str:
    lines = [
        "# Study Tracker Report",
        f"Generated: {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "## Summary",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Sessions | {stats['sessions']} |",
        f"| Total minutes | {stats['total_minutes']} |",
        f"| Average minutes | {stats['average_minutes']} |",
        f"| Topics | {stats['topics']} |",
        f"| Last {days} days | {stats['last_7_days_minutes']} minutes |",
        "",
        "## Minutes per topic",
        "",
        "| Topic | Sessions | Minutes |",
        "|---|---|---|",
    ]

    for item in topics:
        lines.append(f"| {item['topic']} | {item['sessions']} | {item['minutes']} |")

    return "\n".join(lines) + "\n"


def render_csv(topics: list[dict]) -> str:
    lines = ["topic,sessions,minutes"]

    for item in topics:
        lines.append(f"{item['topic']},{item['sessions']},{item['minutes']}")

    return "\n".join(lines) + "\n"


def command_report(args) -> int:
    init_db(args.database)
    connection = connect(args.database)

    try:
        repository = SessionRepository(connection)
        service_layer = StudyService(repository)

        stats = service_layer.statistics()
        topics = service_layer.topics()

        report = (
            render_csv(topics) if args.format == "csv"
            else render_markdown(stats, topics, 7)
        )

        if args.output:
            Path(args.output).write_text(report, encoding="utf-8")
            print(f"Report written to {args.output}")
        else:
            print(report)

        return 0
    finally:
        connection.close()


def build_cli() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="study-tracker",
        description="Study Tracker API and reporting tool.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    report_parser = subparsers.add_parser("report", help="Generate a report")
    report_parser.add_argument("--database", default="study.db")
    report_parser.add_argument("--format", choices=["md", "csv"], default="md")
    report_parser.add_argument("--output", default=None)
    report_parser.set_defaults(func=command_report)

    return parser


OUTPUT_DIR = workspace_path / "reports"
OUTPUT_DIR.mkdir()
report_file = OUTPUT_DIR / "study_report.md"

cli = build_cli()
cli_args = cli.parse_args([
    "report",
    "--database", str(database),
    "--format", "md",
    "--output", str(report_file),
])

exit_code = cli_args.func(cli_args)
print("CLI exit code:", exit_code)
print("--- report content ---")
print(report_file.read_text(encoding="utf-8"))

csv_args = cli.parse_args([
    "report", "--database", str(database), "--format", "csv",
])

csv_connection = connect(database)

try:
    print("CSV preview:")
    print(render_csv(SessionRepository(csv_connection).topic_breakdown()))
finally:
    csv_connection.close()


# ==========================================================
# SECTION 11: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: UNIT TESTS")
print("=" * 65)

VALID_SESSION = {
    "topic": "Python",
    "minutes": 60,
    "studied_on": "2026-12-10",
}


class CapstoneTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="day30_test_")
        self.database = str(Path(self.temp.name) / "test.db")
        self.app = create_app({"TESTING": True, "DATABASE": self.database})
        self.client = self.app.test_client()

    def tearDown(self) -> None:
        self.temp.cleanup()

    def post(self, payload=None, **kwargs):
        return self.client.post("/api/v1/sessions", json=payload, **kwargs)


class TestHealth(CapstoneTestCase):
    def test_health(self) -> None:
        response = self.client.get("/api/v1/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_timing_header_present(self) -> None:
        response = self.client.get("/api/v1/health")

        self.assertIn("X-Elapsed-Ms", response.headers)


class TestCreateSession(CapstoneTestCase):
    def test_create_returns_201_and_id(self) -> None:
        response = self.post(VALID_SESSION)
        body = response.get_json()

        self.assertEqual(response.status_code, 201)
        self.assertIsInstance(body["id"], int)
        self.assertEqual(body["topic"], "Python")

    def test_topic_is_stripped(self) -> None:
        response = self.post({**VALID_SESSION, "topic": "  SQL  "})

        self.assertEqual(response.get_json()["topic"], "SQL")

    def test_notes_default_to_empty(self) -> None:
        response = self.post(VALID_SESSION)

        self.assertEqual(response.get_json()["notes"], "")

    def test_missing_topic_is_422(self) -> None:
        response = self.post({"minutes": 60, "studied_on": "2026-12-10"})

        self.assertEqual(response.status_code, 422)

    def test_too_long_topic_is_422(self) -> None:
        response = self.post({**VALID_SESSION, "topic": "x" * 61})

        self.assertEqual(response.status_code, 422)

    def test_minutes_out_of_range_is_422(self) -> None:
        self.assertEqual(self.post({**VALID_SESSION, "minutes": 0}).status_code, 422)
        self.assertEqual(self.post({**VALID_SESSION, "minutes": 601}).status_code, 422)

    def test_float_minutes_is_422(self) -> None:
        response = self.post({**VALID_SESSION, "minutes": 60.5})

        self.assertEqual(response.status_code, 422)

    def test_future_date_is_422(self) -> None:
        future = (date.today() + timedelta(days=1)).isoformat()
        response = self.post({**VALID_SESSION, "studied_on": future})

        self.assertEqual(response.status_code, 422)

    def test_invalid_date_is_422(self) -> None:
        response = self.post({**VALID_SESSION, "studied_on": "14/12/2026"})

        self.assertEqual(response.status_code, 422)

    def test_malformed_json_is_400(self) -> None:
        response = self.client.post(
            "/api/v1/sessions",
            data="{not json",
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)


class TestReadSessions(CapstoneTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.post(VALID_SESSION)
        self.post({**VALID_SESSION, "topic": "SQL", "minutes": 45})

    def test_list_all(self) -> None:
        response = self.client.get("/api/v1/sessions")
        body = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(body["count"], 2)

    def test_list_filters_topic_case_insensitive(self) -> None:
        response = self.client.get("/api/v1/sessions?topic=sql")
        body = response.get_json()

        self.assertEqual(body["count"], 1)
        self.assertEqual(body["sessions"][0]["topic"], "SQL")

    def test_list_respects_limit(self) -> None:
        response = self.client.get("/api/v1/sessions?limit=1")

        self.assertEqual(len(response.get_json()["sessions"]), 1)

    def test_invalid_limit_is_400(self) -> None:
        self.assertEqual(self.client.get("/api/v1/sessions?limit=0").status_code, 400)
        self.assertEqual(self.client.get("/api/v1/sessions?limit=x").status_code, 400)

    def test_get_single(self) -> None:
        response = self.client.get("/api/v1/sessions/1")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["id"], 1)

    def test_get_missing_is_404(self) -> None:
        response = self.client.get("/api/v1/sessions/999")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.get_json()["error"], "session not found")

    def test_unknown_route_returns_json_404(self) -> None:
        response = self.client.get("/api/v1/nothing")

        self.assertEqual(response.status_code, 404)
        self.assertIsNotNone(response.get_json())

    def test_method_not_allowed_is_405(self) -> None:
        response = self.client.put("/api/v1/sessions")

        self.assertEqual(response.status_code, 405)

    def test_injection_attempt_returns_nothing(self) -> None:
        response = self.client.get("/api/v1/sessions?topic=' OR 1=1 --")

        self.assertEqual(response.get_json()["count"], 0)


class TestUpdateAndDelete(CapstoneTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.post(VALID_SESSION)

    def test_patch_minutes(self) -> None:
        response = self.client.patch("/api/v1/sessions/1", json={"minutes": 120})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["minutes"], 120)

    def test_patch_notes_only_keeps_other_fields(self) -> None:
        response = self.client.patch(
            "/api/v1/sessions/1",
            json={"notes": "revised"},
        )
        body = response.get_json()

        self.assertEqual(body["notes"], "revised")
        self.assertEqual(body["minutes"], 60)

    def test_patch_empty_body_is_422(self) -> None:
        response = self.client.patch("/api/v1/sessions/1", json={})

        self.assertEqual(response.status_code, 422)

    def test_patch_invalid_minutes_is_422(self) -> None:
        response = self.client.patch("/api/v1/sessions/1", json={"minutes": 9999})

        self.assertEqual(response.status_code, 422)

    def test_patch_missing_is_404(self) -> None:
        response = self.client.patch("/api/v1/sessions/999", json={"minutes": 30})

        self.assertEqual(response.status_code, 404)

    def test_delete_returns_204_then_404(self) -> None:
        self.assertEqual(
            self.client.delete("/api/v1/sessions/1").status_code, 204
        )
        self.assertEqual(
            self.client.get("/api/v1/sessions/1").status_code, 404
        )

    def test_delete_missing_is_404(self) -> None:
        self.assertEqual(
            self.client.delete("/api/v1/sessions/999").status_code, 404
        )


class TestStatistics(CapstoneTestCase):
    def test_empty_stats(self) -> None:
        body = self.client.get("/api/v1/stats").get_json()

        self.assertEqual(body["sessions"], 0)
        self.assertEqual(body["total_minutes"], 0)

    def test_stats_after_inserts(self) -> None:
        self.post(VALID_SESSION)
        self.post({**VALID_SESSION, "minutes": 30})

        body = self.client.get("/api/v1/stats").get_json()

        self.assertEqual(body["sessions"], 2)
        self.assertEqual(body["total_minutes"], 90)
        self.assertEqual(body["average_minutes"], 45.0)
        self.assertEqual(body["topics"], 1)

    def test_topic_breakdown_sorted_by_minutes(self) -> None:
        self.post(VALID_SESSION)
        self.post({**VALID_SESSION, "topic": "SQL", "minutes": 120})

        body = self.client.get("/api/v1/topics").get_json()

        self.assertEqual(body["topics"][0]["topic"], "SQL")
        self.assertEqual(body["topics"][0]["minutes"], 120)

    def test_persistence_across_app_instances(self) -> None:
        self.post(VALID_SESSION)

        new_app = create_app({"TESTING": True, "DATABASE": self.database})
        new_client = new_app.test_client()

        body = new_client.get("/api/v1/sessions").get_json()

        self.assertEqual(body["count"], 1)


class TestServiceValidation(unittest.TestCase):
    def test_topic_required(self) -> None:
        with self.assertRaises(ValidationError):
            validate_session({"minutes": 10, "studied_on": "2026-12-10"})

    def test_bool_minutes_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            parse_minutes(True)

    def test_notes_length_enforced(self) -> None:
        with self.assertRaises(ValidationError):
            parse_notes("x" * 1001)

    def test_partial_allows_single_field(self) -> None:
        self.assertEqual(validate_session({"minutes": 20}, partial=True),
                         {"minutes": 20})

    def test_repository_update_whitelist(self) -> None:
        temp = tempfile.TemporaryDirectory()
        try:
            database = Path(temp.name) / "repo.db"
            init_db(database)
            connection = connect(database)
            repository = SessionRepository(connection)

            session_id = repository.add(Session("Python", 30, "2026-12-10"))

            repository.update(session_id, {"minutes": 45, "id": 999})

            record = repository.get(session_id)

            self.assertEqual(record["minutes"], 45)
            self.assertEqual(record["id"], session_id)

            connection.close()
        finally:
            temp.cleanup()


suites = [
    unittest.defaultTestLoader.loadTestsFromTestCase(TestHealth),
    unittest.defaultTestLoader.loadTestsFromTestCase(TestCreateSession),
    unittest.defaultTestLoader.loadTestsFromTestCase(TestReadSessions),
    unittest.defaultTestLoader.loadTestsFromTestCase(TestUpdateAndDelete),
    unittest.defaultTestLoader.loadTestsFromTestCase(TestStatistics),
    unittest.defaultTestLoader.loadTestsFromTestCase(TestServiceValidation),
]

runner = unittest.TextTestRunner(verbosity=1)
total = 0
failures = 0
errors = 0

for suite in suites:
    result = runner.run(suite)
    total += result.testsRun
    failures += len(result.failures)
    errors += len(result.errors)

print(f"Capstone suite: {total} tests, failures={failures}, errors={errors}")


# ==========================================================
# SECTION 12: MONTH 01 ASSESSMENT SUMMARY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: MONTH 01 ASSESSMENT SUMMARY")
print("=" * 65)

checks = [
    ("Layered architecture", True),
    ("Typed error hierarchy", True),
    ("Parameterised SQL only", True),
    ("Validation at the boundary", True),
    ("CRUD endpoints", True),
    ("Aggregate statistics", True),
    ("Persistence across restarts", before_count == after_count),
    ("CLI report generator", exit_code == 0),
    ("Offline test suite", total >= 18 and failures == 0 and errors == 0),
    ("Documented API contract", True),
]

for label, passed in checks:
    print(f"  [{'PASS' if passed else 'FAIL'}] {label}")

print("\nSelf-assess each area with evidence, then start Month 02.")


# ==========================================================
# SECTION 13: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 30 — MONTH 01 CAPSTONE COMPLETED")

print("=" * 65)

print("""
Month 01 deliverables:

1.  Python fundamentals
2.  Collections and functions
3.  Object-oriented design
4.  Dataclasses and typing
5.  Modules, packages and projects
6.  File handling and persistence
7.  Exceptions, debugging and testing
8.  Iterators and generators
9.  Decorators and functional tooling
10. Concurrency and asyncio
11. HTTP clients and APIs
12. SQL and SQLite
13. Automation and scripting
14. Flask web services
15. Layered capstone with tests

NEXT:
MONTH 02 — SOFTWARE ENGINEERING.
Git workflows, clean code, testing strategy,
documentation, Linux and SQL depth.
""")

print("=" * 65)

workspace.cleanup()
print("Workspace cleaned up.")
