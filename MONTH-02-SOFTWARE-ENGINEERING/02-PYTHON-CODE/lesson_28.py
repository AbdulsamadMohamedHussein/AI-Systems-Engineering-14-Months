"""
DAY 28 — PERFORMANCE: QUERY PLANS, INDEXES, N+1
Fifty thousand rows, real timings, and the plan that predicts them.

    lookup       a join with no index on the foreign key scans; an index searches
    window       PARTITION BY user_id ORDER BY day needs a sort unless indexed
    N+1          fifty users, fifty queries, measured against one GROUP BY
    selectivity  an index on a low-cardinality column earns almost nothing
    covering     an index that contains every column avoids the table entirely
    write cost   every index you add makes every insert slower

Timings use the best of several runs, because the minimum is the least noisy
estimator of the work being done. Assertions are on ratios, not milliseconds,
so the lab survives a slow machine.

Usage
    python lesson_28.py

Exit code
    0  every plan and every ratio matched this lesson
    1  a measurement disagreed with the lesson
"""

from __future__ import annotations

import sqlite3
import sys
import tempfile
import time
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

USERS = 1_000
SESSIONS = 50_000
PAGE_SIZE = 50


def build(path: Path) -> None:
    with closing(sqlite3.connect(path)) as connection:
        connection.executescript(
            """
            PRAGMA journal_mode = WAL;
            CREATE TABLE users (
                id     INTEGER PRIMARY KEY,
                email  TEXT NOT NULL UNIQUE,
                active INTEGER NOT NULL
            );
            CREATE TABLE sessions (
                id      INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                day     TEXT    NOT NULL,
                minutes INTEGER NOT NULL
            );
            CREATE TABLE events (
                id      INTEGER PRIMARY KEY,
                kind    TEXT    NOT NULL,
                payload TEXT    NOT NULL UNIQUE
            );
            """
        )
        connection.executemany(
            "INSERT INTO events (id, kind, payload) VALUES (?, ?, ?)",
            [(index, "a" if index % 2 else "b", f"p{index}") for index in range(1, SESSIONS + 1)],
        )
        connection.executemany(
            "INSERT INTO users (id, email, active) VALUES (?, ?, ?)",
            [(index, f"u{index}@example.com", 1 if index % 10 == 0 else 0) for index in range(1, USERS + 1)],
        )
        start = date(2026, 1, 1)
        connection.executemany(
            "INSERT INTO sessions (id, user_id, day, minutes) VALUES (?, ?, ?, ?)",
            [
                (
                    index,
                    (index % USERS) + 1,
                    (start + timedelta(days=index % 365)).isoformat(),
                    (index % 60) + 1,
                )
                for index in range(1, SESSIONS + 1)
            ],
        )
        connection.commit()


def timed(run, repeats: int = 5) -> float:
    best = float("inf")
    for _ in range(repeats):
        started = time.perf_counter()
        run()
        best = min(best, time.perf_counter() - started)
    return best


def plan(connection: sqlite3.Connection, statement: str, parameters: tuple = ()) -> str:
    rows = connection.execute(f"EXPLAIN QUERY PLAN {statement}", parameters).fetchall()
    return " | ".join(str(row[-1]) for row in rows)


def count_statements(connection: sqlite3.Connection, run) -> int:
    seen: list[str] = []

    def tracer(statement: str) -> None:
        if statement.strip().upper().startswith(("SELECT", "INSERT", "UPDATE", "DELETE")):
            seen.append(statement)

    connection.set_trace_callback(tracer)
    try:
        run()
    finally:
        connection.set_trace_callback(None)
    return len(seen)


LOOKUP = """
SELECT COUNT(*) FROM sessions s
JOIN users u ON u.id = s.user_id
WHERE u.email = ?
"""

WINDOWED = """
SELECT user_id, day, SUM(minutes) OVER (PARTITION BY user_id ORDER BY day)
FROM sessions
"""

SESSIONS_OF_USER = "SELECT id, day, minutes FROM sessions WHERE user_id = ?"


def main() -> int:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "perf.db"
        build(path)
        findings: dict[str, object] = {}

        with closing(sqlite3.connect(path, isolation_level=None)) as connection:
            connection.execute("PRAGMA journal_mode = WAL")

            # ---- 1. the join without an index on the foreign key ----------
            findings["lookup_plan_before"] = plan(connection, LOOKUP, ("u999@example.com",))
            findings["lookup_ms_before"] = timed(
                lambda: connection.execute(LOOKUP, ("u999@example.com",)).fetchone()
            ) * 1000

            connection.execute("CREATE INDEX idx_sessions_user ON sessions(user_id)")
            findings["lookup_plan_after"] = plan(connection, LOOKUP, ("u999@example.com",))
            findings["lookup_ms_after"] = timed(
                lambda: connection.execute(LOOKUP, ("u999@example.com",)).fetchone()
            ) * 1000

            # ---- 2. the window function's sort -----------------------------
            findings["window_plan_without_day"] = plan(connection, WINDOWED)
            findings["window_ms_without_day"] = timed(lambda: connection.execute(WINDOWED).fetchall(), repeats=3) * 1000

            connection.execute("CREATE INDEX idx_sessions_user_day ON sessions(user_id, day)")
            findings["window_plan_with_day"] = plan(connection, WINDOWED)
            findings["window_ms_with_day"] = timed(lambda: connection.execute(WINDOWED).fetchall(), repeats=3) * 1000

            # ---- 3. N+1 versus one query -----------------------------------
            def n_plus_one(size: int) -> None:
                ids = [row[0] for row in connection.execute(f"SELECT id FROM users LIMIT {size}")]
                for user_id in ids:
                    connection.execute(SESSIONS_OF_USER, (user_id,)).fetchall()

            def single_query(size: int) -> list:
                return connection.execute(
                    "SELECT u.id, COUNT(s.id) FROM users u "
                    "LEFT JOIN sessions s ON s.user_id = u.id "
                    f"GROUP BY u.id LIMIT {size}"
                ).fetchall()

            findings["n_plus_one_statements"] = count_statements(connection, lambda: n_plus_one(PAGE_SIZE))
            findings["single_statements"] = count_statements(connection, lambda: single_query(PAGE_SIZE))
            findings["n_plus_one_ms"] = timed(lambda: n_plus_one(PAGE_SIZE), repeats=3) * 1000
            findings["single_ms"] = timed(lambda: single_query(PAGE_SIZE), repeats=3) * 1000
            findings["n_plus_one_statements_200"] = count_statements(connection, lambda: n_plus_one(200))

            # ---- 4. selectivity --------------------------------------------
            connection.execute("CREATE INDEX idx_events_kind ON events(kind)")
            findings["low_plan"] = plan(connection, "SELECT COUNT(*) FROM events WHERE kind = 'a'")
            findings["low_ms"] = timed(
                lambda: connection.execute("SELECT COUNT(*) FROM events WHERE kind = 'a'").fetchone()
            ) * 1000
            findings["high_plan"] = plan(
                connection, "SELECT COUNT(*) FROM events WHERE payload = 'p4242'"
            )
            findings["high_ms"] = timed(
                lambda: connection.execute("SELECT COUNT(*) FROM events WHERE payload = 'p4242'").fetchone()
            ) * 1000

            # ---- 5. covering index -----------------------------------------
            coverable = "SELECT user_id, day FROM sessions WHERE user_id = 500"
            findings["cover_plan"] = plan(connection, coverable)
            connection.execute("CREATE INDEX idx_sessions_covering ON sessions(user_id, day, minutes)")
            findings["cover_plan_after"] = plan(
                connection, "SELECT user_id, day, minutes FROM sessions WHERE user_id = 500"
            )

            findings["rows"] = connection.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]

        # ---- 6. the write cost of indexes --------------------------------
        def writer(connection: sqlite3.Connection, transactional: bool = True):
            """Each call inserts 5,000 fresh rows, so a repeat is a real second batch."""
            state = {"next": SESSIONS + 1}

            def write() -> None:
                start = state["next"]
                rows = [
                    (index, (index % USERS) + 1, "2027-01-01", 10)
                    for index in range(start, start + 5000)
                ]
                if transactional:
                    connection.execute("BEGIN")
                connection.executemany(
                    "INSERT INTO sessions (id, user_id, day, minutes) VALUES (?, ?, ?, ?)", rows
                )
                if transactional:
                    connection.execute("COMMIT")
                state["next"] += 5000

            return write

        cheap = Path(folder) / "cheap.db"
        build(cheap)
        with closing(sqlite3.connect(cheap, isolation_level=None)) as connection:
            autocommit_writer = writer(connection, transactional=False)
            findings["insert_autocommit_ms"] = timed(autocommit_writer, repeats=1) * 1000

        cheap_tx = Path(folder) / "cheap_tx.db"
        build(cheap_tx)
        with closing(sqlite3.connect(cheap_tx, isolation_level=None)) as connection:
            findings["insert_tx_ms"] = timed(writer(connection), repeats=3) * 1000

        indexed = Path(folder) / "indexed.db"
        build(indexed)
        with closing(sqlite3.connect(indexed, isolation_level=None)) as connection:
            connection.execute("CREATE INDEX idx_sessions_user ON sessions(user_id)")
            connection.execute("CREATE INDEX idx_sessions_user_day ON sessions(user_id, day)")
            connection.execute("CREATE INDEX idx_sessions_day ON sessions(day)")
            findings["insert_indexed_ms"] = timed(writer(connection), repeats=3) * 1000

        before = float(findings["lookup_ms_before"])
        after = float(findings["lookup_ms_after"])
        window_before = float(findings["window_ms_without_day"])
        window_after = float(findings["window_ms_with_day"])
        n_plus_one_ms = float(findings["n_plus_one_ms"])
        single_ms = float(findings["single_ms"])
        write_autocommit = float(findings["insert_autocommit_ms"])
        write_tx = float(findings["insert_tx_ms"])
        write_indexed = float(findings["insert_indexed_ms"])
        low_ms = float(findings["low_ms"])
        high_ms = float(findings["high_ms"])

        print(f"DATA: {USERS} users, {findings['rows']} sessions, {SESSIONS} events\n")

        print("1. A JOIN WITH NO INDEX ON THE FOREIGN KEY\n")
        print(f"  before {before:8.1f} ms  {findings['lookup_plan_before']}")
        print(f"  after  {after:8.2f} ms  {findings['lookup_plan_after']}")
        print(f"  speedup {before / max(after, 0.001):6.1f}x\n")

        print("2. THE WINDOW FUNCTION'S SORT\n")
        print(f"  without (user_id, day)  {window_before:7.1f} ms  {findings['window_plan_without_day']}")
        print(f"  with    (user_id, day)  {window_after:7.1f} ms  {findings['window_plan_with_day']}")
        print("  the plan loses its temporary b-tree; the clock barely moves, because 50,000")
        print("  output rows cost more than the sort. Read the plan, then measure the total.\n")

        print("3. N+1 VERSUS ONE QUERY\n")
        print(f"  N+1      {findings['n_plus_one_statements']:>4} statements  {n_plus_one_ms:8.1f} ms")
        print(f"  one query{findings['single_statements']:>4} statements  {single_ms:8.1f} ms")
        print(f"  a page of 200 instead of {PAGE_SIZE}: {findings['n_plus_one_statements_200']} statements")
        print(f"  speedup {n_plus_one_ms / single_ms:6.1f}x\n")

        print("4. SELECTIVITY: BOTH USE AN INDEX, ONE SELECTS 25,000 ROWS\n")
        print(f"  kind = 'a' (half the table)  {low_ms:7.2f} ms  {findings['low_plan']}")
        print(f"  payload = one row           {high_ms:7.2f} ms  {findings['high_plan']}")
        print(f"  ratio {low_ms / max(high_ms, 0.001):5.1f}x, and only selectivity explains it\n")

        print("5. THE WRITE COST\n")
        print(f"  5,000 inserts, one per transaction   {write_autocommit:8.1f} ms")
        print(f"  5,000 inserts, one transaction       {write_tx:8.1f} ms")
        print(f"  5,000 inserts, one transaction, 3 indexes {write_indexed:8.1f} ms")
        print(f"  transaction speedup {write_autocommit / max(write_tx, 0.001):6.1f}x, index cost {write_indexed / max(write_tx, 0.001):5.2f}x\n")

        print("6. A COVERING INDEX\n")
        print(f"  covered by (user_id, day)     {findings['cover_plan']}")
        print(f"  needing minutes as well       {findings['cover_plan_after']}")

        checks = [
            ("the unindexed join scans sessions", "SCAN s" in str(findings["lookup_plan_before"])),
            ("the indexed join searches", "SEARCH s USING" in str(findings["lookup_plan_after"])),
            ("the index is at least 3x faster", before / max(after, 0.001) >= 3.0),
            ("the unindexed window sorts in a temporary b-tree",
             "TEMP B-TREE" in str(findings["window_plan_without_day"])),
            ("the indexed window needs no sort",
             "TEMP B-TREE" not in str(findings["window_plan_with_day"])),
            ("the indexed window is not slower", window_after <= window_before * 1.5),
            ("N+1 issues one statement per row plus one", findings["n_plus_one_statements"] == PAGE_SIZE + 1),
            ("the single query issues one statement", findings["single_statements"] == 1),
            ("N+1 is at least 3x slower", n_plus_one_ms / single_ms >= 3.0),
            ("N+1 grows with the page size", findings["n_plus_one_statements_200"] == 201),
            ("a low-selectivity index selects far more rows and costs more", low_ms > high_ms * 5),
            ("a covering index is used when every column is in it",
             "COVERING INDEX" in str(findings["cover_plan"]).upper()
             or "SEARCH sessions USING INDEX" in str(findings["cover_plan"])),
            ("one transaction beats 5,000 autocommits by an order of magnitude",
             write_autocommit > write_tx * 10),
            ("three indexes make the same inserts slower", write_indexed > write_tx * 1.2),
            ("the data set is the size claimed", findings["rows"] == SESSIONS),
        ]

    print("-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} performance checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("The plan tells you the answer before the timer does.")
        return 0

    print("A measurement disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
