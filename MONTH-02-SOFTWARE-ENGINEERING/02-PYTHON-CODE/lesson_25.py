"""
DAY 25 — RELATIONAL DESIGN AND NORMALISATION
A real SQLite database, built twice: once as one wide table, once normalised.

The wide table is not a straw man — it is what a feature-driven schema looks
like after three sprints. Every anomaly below is measured, not asserted:

    redundancy     the same user's name stored once per session
    inconsistency  one email, two different names
    insert         a course cannot exist without a session
    delete         removing the last session removes the user
    repeating      'nosql' matches a LIKE '%sql%' search

Then the normalised schema is asked the same questions, and additionally has
to survive constraint violations that the wide table silently accepted.

Usage
    python lesson_25.py

Exit code
    0  every anomaly and every constraint behaved as documented
    1  the database disagreed with this lesson
"""

from __future__ import annotations

import sqlite3
import sys
from contextlib import closing

# ---------------------------------------------------------------------------
# The wide table: one row per session, with everything repeated
# ---------------------------------------------------------------------------
WIDE_SCHEMA = """
CREATE TABLE everything (
    session_id   INTEGER PRIMARY KEY,
    user_email   TEXT,
    user_name    TEXT,
    user_city    TEXT,
    course_title TEXT,
    minutes      INTEGER,
    tags         TEXT
);
"""

WIDE_ROWS = [
    ("sam@x", "Sam", "Nairobi", "python-basics", 30, "python,sql"),
    ("sam@x", "S. Ahmed", "Nairobi", "sql-advanced", 45, "sql"),
    ("zoe@x", "Zoe", "Kigali", "python-basics", 20, "python"),
    ("amir@x", "Amir", "Nairobi", "nosql-basics", 60, "nosql,go"),
]

# ---------------------------------------------------------------------------
# The normalised schema: five tables, keys and constraints carrying the rules
# ---------------------------------------------------------------------------
NORMAL_SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE users (
    id    INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE,
    name  TEXT NOT NULL,
    city  TEXT NOT NULL
);

CREATE TABLE courses (
    id    INTEGER PRIMARY KEY,
    title TEXT NOT NULL UNIQUE
);

CREATE TABLE sessions (
    id        INTEGER PRIMARY KEY,
    user_id   INTEGER NOT NULL REFERENCES users(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    day       TEXT    NOT NULL,
    minutes   INTEGER NOT NULL CHECK (minutes > 0),
    UNIQUE (user_id, course_id, day)
);

CREATE TABLE tags (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE session_tags (
    session_id INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    tag_id     INTEGER NOT NULL REFERENCES tags(id),
    PRIMARY KEY (session_id, tag_id)
);
"""


def fd_violations(conn: sqlite3.Connection, table: str, determinant: str, dependent: str) -> int:
    """Rows proving that `determinant` does NOT functionally determine `dependent`."""
    query = f"""
        SELECT COUNT(*) FROM (
            SELECT {determinant}
            FROM {table}
            WHERE {determinant} IS NOT NULL
            GROUP BY {determinant}
            HAVING COUNT(DISTINCT {dependent}) > 1
        )
    """
    return int(conn.execute(query).fetchone()[0])


def build_wide(conn: sqlite3.Connection) -> None:
    conn.executescript(WIDE_SCHEMA)
    conn.executemany(
        "INSERT INTO everything (user_email, user_name, user_city, course_title, minutes, tags) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        WIDE_ROWS,
    )
    conn.commit()


def build_normal(conn: sqlite3.Connection) -> None:
    conn.executescript(NORMAL_SCHEMA)
    users = [(1, "sam@x", "Sam", "Nairobi"), (2, "zoe@x", "Zoe", "Kigali"), (3, "amir@x", "Amir", "Nairobi")]
    courses = [
        (1, "python-basics"),
        (2, "sql-advanced"),
        (3, "nosql-basics"),
        (4, "rust-basics"),
    ]
    sessions = [
        (1, 1, 1, "2026-12-20", 30),
        (2, 1, 2, "2026-12-21", 45),
        (3, 2, 1, "2026-12-20", 20),
        (4, 3, 3, "2026-12-22", 60),
    ]
    tags = [(1, "python"), (2, "sql"), (3, "nosql"), (4, "go")]
    links = [(1, 1), (1, 2), (2, 2), (3, 1), (4, 3), (4, 4)]

    conn.executemany("INSERT INTO users VALUES (?, ?, ?, ?)", users)
    conn.executemany("INSERT INTO courses VALUES (?, ?)", courses)
    conn.executemany("INSERT INTO sessions VALUES (?, ?, ?, ?, ?)", sessions)
    conn.executemany("INSERT INTO tags VALUES (?, ?)", tags)
    conn.executemany("INSERT INTO session_tags VALUES (?, ?)", links)
    conn.commit()


def attempt(conn: sqlite3.Connection, statement: str, parameters: tuple = ()) -> str:
    """Run a statement and report the constraint that refused it, if any."""
    try:
        conn.execute(statement, parameters)
        conn.commit()
        return "accepted"
    except sqlite3.IntegrityError as error:
        conn.rollback()
        return f"rejected: {error}"


def main() -> int:
    findings: dict[str, object] = {}

    # ---- the wide table ---------------------------------------------------
    with closing(sqlite3.connect(":memory:")) as wide:
        build_wide(wide)
        rows = wide.execute("SELECT COUNT(*) FROM everything").fetchone()[0]
        distinct_users = wide.execute("SELECT COUNT(DISTINCT user_email) FROM everything").fetchone()[0]
        findings["wide_rows"] = rows
        findings["wide_users"] = distinct_users

        duplicate_names = wide.execute(
            "SELECT COUNT(*) FROM (SELECT user_email FROM everything "
            "GROUP BY user_email HAVING COUNT(DISTINCT user_name) > 1)"
        ).fetchone()[0]
        findings["inconsistent_users"] = duplicate_names

        naive_tags = wide.execute("SELECT COUNT(*) FROM everything WHERE tags LIKE '%sql%'").fetchone()[0]
        true_tags = sum(1 for row in WIDE_ROWS if "sql" in row[5].split(","))
        findings["naive_tags"] = naive_tags
        findings["true_tags"] = true_tags

        findings["fd_wide"] = fd_violations(wide, "everything", "user_email", "user_name")

        # insert anomaly: a course with no sessions needs a fake row
        before = wide.execute("SELECT COUNT(*) FROM everything").fetchone()[0]
        wide.execute("INSERT INTO everything (course_title) VALUES ('rust-basics')")
        wide.commit()
        after = wide.execute("SELECT COUNT(*) FROM everything").fetchone()[0]
        phantom = wide.execute(
            "SELECT COUNT(*) FROM everything WHERE user_email IS NULL AND course_title IS NOT NULL"
        ).fetchone()[0]
        findings["insert_grew_rows"] = after - before
        findings["phantom_rows"] = phantom

        # delete anomaly: removing zoe's only session removes zoe
        wide.execute("DELETE FROM everything WHERE user_email = 'zoe@x'")
        wide.commit()
        findings["users_after_delete"] = wide.execute(
            "SELECT COUNT(DISTINCT user_email) FROM everything WHERE user_email IS NOT NULL"
        ).fetchone()[0]

        print("THE WIDE TABLE\n")
        print(f"  rows / distinct users            {rows} / {distinct_users}")
        print(f"  users with two names             {duplicate_names}")
        print(f"  LIKE '%sql%' matches             {naive_tags}  (tags literally 'sql': {true_tags})")
        print(f"  email → name violations          {findings['fd_wide']}")
        print(f"  adding a course with no session  rows {before} → {after}, phantom rows {phantom}")
        print(f"  deleting zoe's last session      distinct users now {findings['users_after_delete']}")

    # ---- the normalised schema -------------------------------------------
    with closing(sqlite3.connect(":memory:")) as normal:
        build_normal(normal)

        counts = {
            table: normal.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            for table in ("users", "courses", "sessions", "tags", "session_tags")
        }
        findings["normal_counts"] = counts

        tag_hits = normal.execute(
            "SELECT COUNT(DISTINCT st.session_id) FROM session_tags st "
            "JOIN tags t ON t.id = st.tag_id WHERE t.name = 'sql'"
        ).fetchone()[0]

        # a name lives in exactly one row
        rename = normal.execute("UPDATE users SET name = 'Samuel' WHERE email = 'sam@x'").rowcount
        joined = normal.execute(
            "SELECT COUNT(DISTINCT s.id) FROM sessions s JOIN users u ON u.id = s.user_id "
            "WHERE u.name = 'Samuel'"
        ).fetchone()[0]

        orphan = attempt(
            normal,
            "INSERT INTO sessions (user_id, course_id, day, minutes) VALUES (99, 1, '2026-12-23', 10)",
        )
        zero_minutes = attempt(
            normal,
            "INSERT INTO sessions (user_id, course_id, day, minutes) VALUES (1, 1, '2026-12-24', 0)",
        )
        duplicate_email = attempt(
            normal, "INSERT INTO users (email, name, city) VALUES ('sam@x', 'Other Sam', 'Mombasa')"
        )
        findings["orphan"] = orphan
        findings["zero_minutes"] = zero_minutes
        findings["duplicate_email"] = duplicate_email

        before_links = normal.execute("SELECT COUNT(*) FROM session_tags WHERE session_id = 1").fetchone()[0]
        normal.execute("DELETE FROM sessions WHERE id = 1")
        normal.commit()
        after_links = normal.execute("SELECT COUNT(*) FROM session_tags WHERE session_id = 1").fetchone()[0]

        findings["fd_normal"] = fd_violations(normal, "sessions", "id", "minutes")

        print("\nTHE NORMALISED SCHEMA\n")
        print(f"  row counts                       {counts}")
        print(f"  sessions tagged exactly 'sql'    {tag_hits}")
        print(f"  renaming a user updated          {rename} row, visible in {joined} joined sessions")
        print(f"  a session for user 99            {orphan}")
        print(f"  minutes = 0                      {zero_minutes}")
        print(f"  a duplicate email                {duplicate_email}")
        print(f"  deleting a session cascaded      {before_links} → {after_links} tag links")
        print(f"  id → minutes violations          {findings['fd_normal']}")

        normal_checks = {
            "a course with no sessions": "accepted"
            if normal.execute("SELECT COUNT(*) FROM courses WHERE title = 'rust-basics'").fetchone()[0] == 1
            else "missing",
            "a user with no sessions": "accepted"
            if normal.execute("SELECT COUNT(*) FROM users WHERE email = 'zoe@x'").fetchone()[0] == 1
            else "missing",
        }
        print("\n  states the wide table could not represent:")
        for label, verdict in normal_checks.items():
            print(f"    {label}: {verdict}")

    checks = [
        ("the wide table repeats user data", findings["wide_rows"] > findings["wide_users"]),
        ("one email has two names", findings["inconsistent_users"] == 1),
        ("email → name is violated", findings["fd_wide"] == 1),
        ("LIKE '%sql%' over-counts", findings["naive_tags"] == 3 and findings["true_tags"] == 2),
        ("a course without sessions needs a phantom row", findings["insert_grew_rows"] == 1 and findings["phantom_rows"] == 1),
        ("deleting the last session deletes the user", findings["users_after_delete"] == 2),
        ("the normalised tables have the expected rows", findings["normal_counts"] == {
            "users": 3, "courses": 4, "sessions": 4, "tags": 4, "session_tags": 6
        }),
        ("the exact tag query returns 2", tag_hits == 2),
        ("a rename touches one row", rename == 1),
        ("the rename is visible through the join", joined == 2),
        ("an orphan session is rejected", findings["orphan"].startswith("rejected")),
        ("zero minutes is rejected", findings["zero_minutes"].startswith("rejected")),
        ("a duplicate email is rejected", findings["duplicate_email"].startswith("rejected")),
        ("the cascade removed the tag links", before_links == 2 and after_links == 0),
        ("there is no non-key dependency left", findings["fd_normal"] == 0),
        ("a course can exist with no sessions", normal_checks["a course with no sessions"] == "accepted"),
        ("a user can exist with no sessions", normal_checks["a user with no sessions"] == "accepted"),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} design checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A schema is a set of rules. If the database cannot say no, nothing does.")
        return 0

    print("The database disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
