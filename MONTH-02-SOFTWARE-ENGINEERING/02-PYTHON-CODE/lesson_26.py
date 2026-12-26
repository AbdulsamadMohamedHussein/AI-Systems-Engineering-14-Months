"""
DAY 26 — ADVANCED SQL: CTEs AND WINDOW FUNCTIONS
Real SQLite, the Day 25 schema, and six questions an ORM cannot answer.

    streaks        consecutive days per user (window + gap-island grouping)
    running total  SUM(...) OVER (PARTITION BY user ORDER BY day)
    ranking        RANK vs DENSE_RANK vs ROW_NUMBER, measured on a real tie
    day deltas     LAG, including the NULL first row
    rolling window the trap: ROWS counts rows, not days — shown to diverge
    missing days   a recursive CTE calendar, LEFT JOINed to find the gaps

Every result is compared against numbers computed by hand, so the SQL is
verified rather than admired.

Usage
    python lesson_26.py

Exit code
    0  every query returned exactly the hand-computed answer
    1  a query disagreed with the lesson
"""

from __future__ import annotations

import sqlite3
import sys
from contextlib import closing

SCHEMA = """
CREATE TABLE users    (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE courses  (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE sessions (
    id        INTEGER PRIMARY KEY,
    user_id   INTEGER NOT NULL REFERENCES users(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    day       TEXT    NOT NULL,
    minutes   INTEGER NOT NULL CHECK (minutes > 0)
);
"""

USERS = [(1, "Sam"), (2, "Zoe"), (3, "Amir")]
COURSES = [(1, "python-basics"), (2, "sql-advanced")]

SESSION_ROWS = [
    ("Sam", "python-basics", "2026-12-01", 30),
    ("Sam", "sql-advanced", "2026-12-02", 45),
    ("Sam", "python-basics", "2026-12-03", 20),
    ("Sam", "sql-advanced", "2026-12-04", 60),
    ("Sam", "python-basics", "2026-12-05", 15),
    ("Sam", "sql-advanced", "2026-12-08", 30),
    ("Sam", "python-basics", "2026-12-09", 50),
    ("Zoe", "python-basics", "2026-12-01", 20),
    ("Zoe", "python-basics", "2026-12-03", 25),
    ("Amir", "python-basics", "2026-12-02", 10),
    ("Amir", "sql-advanced", "2026-12-03", 40),
    ("Amir", "python-basics", "2026-12-04", 35),
]

# ---------------------------------------------------------------------------
# The six queries
# ---------------------------------------------------------------------------
STREAKS = """
WITH islands AS (
    SELECT
        s.user_id,
        s.day,
        julianday(s.day) - ROW_NUMBER() OVER (
            PARTITION BY s.user_id ORDER BY s.day
        ) AS island
    FROM sessions s
    GROUP BY s.user_id, s.day
)
SELECT u.name, MAX(streak) AS longest
FROM (
    SELECT user_id, island, COUNT(*) AS streak
    FROM islands
    GROUP BY user_id, island
) per_island
JOIN users u ON u.id = per_island.user_id
GROUP BY u.name
ORDER BY longest DESC, u.name
"""

RUNNING_TOTAL = """
SELECT
    u.name,
    s.day,
    s.minutes,
    SUM(s.minutes) OVER (
        PARTITION BY s.user_id ORDER BY s.day
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running
FROM sessions s
JOIN users u ON u.id = s.user_id
WHERE u.name = 'Sam'
ORDER BY s.day
"""

RANKINGS = """
SELECT
    s.minutes,
    ROW_NUMBER() OVER (ORDER BY s.minutes DESC) AS row_number,
    RANK()       OVER (ORDER BY s.minutes DESC) AS rank,
    DENSE_RANK() OVER (ORDER BY s.minutes DESC) AS dense_rank,
    u.name
FROM sessions s
JOIN users u ON u.id = s.user_id
WHERE s.course_id = 1
ORDER BY s.minutes DESC
"""

DELTAS = """
SELECT
    s.day,
    s.minutes,
    s.minutes - LAG(s.minutes) OVER (ORDER BY s.day) AS delta
FROM sessions s
JOIN users u ON u.id = s.user_id
WHERE u.name = 'Sam'
ORDER BY s.day
"""

ROLLING_ROWS = """
SELECT
    day,
    minutes,
    ROUND(AVG(minutes) OVER (
        ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS trailing_3_rows
FROM sessions s
JOIN users u ON u.id = s.user_id
WHERE u.name = 'Sam' AND day = '2026-12-08'
"""

# The same frame, computed before filtering: WHERE runs first, so the version
# above only ever sees one row.
ROLLING_ROWS_FRAME = """
WITH windowed AS (
    SELECT
        day,
        minutes,
        AVG(minutes) OVER (
            ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ) AS trailing_3_rows
    FROM sessions s
    JOIN users u ON u.id = s.user_id
    WHERE u.name = 'Sam'
)
SELECT day, ROUND(trailing_3_rows, 2) FROM windowed WHERE day = '2026-12-08'
"""

ROLLING_DAYS = """
WITH RECURSIVE calendar(day) AS (
    SELECT '2026-12-01'
    UNION ALL
    SELECT date(day, '+1 day') FROM calendar WHERE day < '2026-12-09'
)
SELECT
    c.day,
    ROUND(AVG(s.minutes), 2) AS trailing_3_days
FROM calendar c
LEFT JOIN sessions s
    ON date(s.day) BETWEEN date(c.day, '-2 days') AND date(c.day)
    AND s.user_id = 1
WHERE c.day = '2026-12-08'
GROUP BY c.day
"""

MISSING_DAYS = """
WITH RECURSIVE calendar(day) AS (
    SELECT '2026-12-01'
    UNION ALL
    SELECT date(day, '+1 day') FROM calendar WHERE day < '2026-12-09'
)
SELECT c.day
FROM calendar c
LEFT JOIN sessions s ON s.day = c.day AND s.user_id = 1
WHERE s.id IS NULL
ORDER BY c.day
"""

# The same question as RUNNING_TOTAL, written as nested subqueries.
RUNNING_TOTAL_NESTED = """
SELECT name, day, minutes, running FROM (
    SELECT name, day, minutes,
           (SELECT SUM(inner_s.minutes)
            FROM sessions inner_s
            JOIN users inner_u ON inner_u.id = inner_s.user_id
            WHERE inner_u.name = 'Sam' AND inner_s.day <= s.day) AS running
    FROM sessions s
    JOIN users u ON u.id = s.user_id
    WHERE u.name = 'Sam'
)
ORDER BY day
"""


def seed(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    conn.executemany("INSERT INTO users VALUES (?, ?)", USERS)
    conn.executemany("INSERT INTO courses VALUES (?, ?)", COURSES)
    for name, course, day, minutes in SESSION_ROWS:
        conn.execute(
            "INSERT INTO sessions (user_id, course_id, day, minutes) "
            "SELECT u.id, c.id, ?, ? FROM users u, courses c WHERE u.name = ? AND c.title = ?",
            (day, minutes, name, course),
        )
    conn.commit()


def nesting_depth(query: str) -> int:
    """How many levels of subquery the reader has to hold in their head."""
    depth = current = 0
    for token in query.upper().replace("(", " ( ").replace(")", " ) ").split():
        if token == "(":
            current += 1
            depth = max(depth, current)
        elif token == ")":
            current -= 1
    return depth


def main() -> int:
    with closing(sqlite3.connect(":memory:")) as conn:
        seed(conn)

        streaks = conn.execute(STREAKS).fetchall()
        running = conn.execute(RUNNING_TOTAL).fetchall()
        rankings = conn.execute(RANKINGS).fetchall()
        deltas = conn.execute(DELTAS).fetchall()
        row_window = conn.execute(ROLLING_ROWS).fetchone()
        frame_window = conn.execute(ROLLING_ROWS_FRAME).fetchone()
        day_window = conn.execute(ROLLING_DAYS).fetchone()
        missing = [row[0] for row in conn.execute(MISSING_DAYS).fetchall()]
        nested = conn.execute(RUNNING_TOTAL_NESTED).fetchall()

        print("STREAKS: consecutive days, despite the gaps\n")
        for name, longest in streaks:
            print(f"  {name:<6}{longest} day(s)")
        print(
            "\n  the trick: julianday(day) - ROW_NUMBER() is constant within a run,\n"
            "  so grouping by it turns 'consecutive' into 'same island'."
        )

        print("\nRUNNING TOTAL for Sam\n")
        for _, day, minutes, total in running:
            print(f"  {day}  +{minutes:<3} → {total}")

        print("\nRANKING course 1: the tie at 20 minutes\n")
        print(f"  {'minutes':>8}{'row_number':>12}{'rank':>7}{'dense':>7}  who")
        for minutes, row_number, rank, dense, name in rankings:
            print(f"  {minutes:>8}{row_number:>12}{rank:>7}{dense:>7}  {name}")
        tie = [row for row in rankings if row[0] == 20]
        print(f"\n  at the tie: rank {tie[0][2]} vs dense_rank {tie[0][3]} — both correct, different questions")

        print("\nDAY DELTAS for Sam\n")
        for day, minutes, delta in deltas:
            shown = "—" if delta is None else f"{delta:+d}"
            print(f"  {day}  {minutes:>3}  {shown}")

        print("\nTHE WINDOW TRAP: rows are not days, and WHERE runs first\n")
        print(f"  filter inside the query, then window      {row_window[2]}   (frame saw 1 row)")
        print(f"  window first, filter outside              {frame_window[1]}   (3 rows: 60, 15, 30)")
        print(f"  trailing 3 calendar days, via a calendar  {day_window[1]}   (only 12-08 exists)")
        print("  three numbers, and the wrong one agrees with the calendar by luck")

        print(f"\nMISSING DAYS for Sam: {', '.join(missing)}\n")

        print("CTE VERSUS NESTED SUBQUERY\n")
        print(f"  identical results                {nested == running}")
        print(f"  nesting depth, nested version    {nesting_depth(RUNNING_TOTAL_NESTED)}")
        print(f"  nesting depth, CTE version       {nesting_depth(RUNNING_TOTAL)}")

        checks = [
            ("longest streak is Sam 5, Amir 3, Zoe 1", streaks == [("Sam", 5), ("Amir", 3), ("Zoe", 1)]),
            ("the running total matches hand arithmetic",
             [row[3] for row in running] == [30, 75, 95, 155, 170, 200, 250]),
            ("row_number breaks ties arbitrarily, ranks share", rankings[4][1] == 5 and rankings[5][1] == 6),
            ("rank leaves a gap after a tie", rankings[4][2] == 5 and rankings[5][2] == 5 and rankings[6][2] == 7),
            ("dense_rank leaves no gap", rankings[5][3] == 5 and rankings[6][3] == 6),
            ("lag produces a NULL first row", deltas[0][2] is None),
            ("the deltas are correct",
             [row[2] for row in deltas[1:]] == [15, -25, 40, -45, 15, 20]),
            ("filtering inside the query collapses the frame to 30.0", row_window[2] == 30.0),
            ("windowed then filtered averages 35.0", frame_window[1] == 35.0),
            ("the row window differs from the calendar window", frame_window[1] != day_window[1]),
            ("the collapsed frame accidentally matches the calendar", row_window[2] == day_window[1]),
            ("the missing days are exactly 12-06 and 12-07", missing == ["2026-12-06", "2026-12-07"]),
            ("the CTE and the nested version agree", nested == running),
            ("the CTE version nests less", nesting_depth(RUNNING_TOTAL) < nesting_depth(RUNNING_TOTAL_NESTED)),
        ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} query checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A window function answers a question. A wrong frame answers a different one.")
        return 0

    print("A query disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
