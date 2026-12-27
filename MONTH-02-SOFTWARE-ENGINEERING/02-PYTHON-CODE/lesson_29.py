"""
DAY 29 — MIGRATIONS
A small migration runner, and the five ways a schema change goes wrong.

    1  a fresh database gets every version, in order
    2  running again applies nothing (idempotent)
    3  editing an applied migration is refused (checksums)
    4  applying out of order is refused (gaps)
    5  a failing migration leaves nothing behind (one transaction each)
    6  a rollback reverses exactly the last version
    7  a backfill runs in batches, not in one lock-holding statement
    8  adding a constraint can fail on existing data, so fix data first
    9  a table rebuild preserves rows and must recreate its indexes

Usage
    python lesson_29.py

Exit code
    0  every migration behaved as documented
    1  the runner disagreed with this lesson
"""

from __future__ import annotations

import hashlib
import inspect
import sqlite3
import sys
import tempfile
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path

USERS = 250
BAD_EMAILS = 3
STATS: dict[str, int] = {}


class MigrationError(RuntimeError):
    pass


@dataclass(frozen=True)
class Migration:
    version: int
    name: str
    up: object
    down: object

    def checksum(self) -> str:
        return hashlib.sha256(
            (inspect.getsource(self.up) + inspect.getsource(self.down)).encode()
        ).hexdigest()[:12]


# ---------------------------------------------------------------------------
# The migrations
# ---------------------------------------------------------------------------
def m001_users(conn: sqlite3.Connection) -> str:
    conn.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT NOT NULL, name TEXT NOT NULL)"
    )
    return "users created"


def m001_users_down(conn: sqlite3.Connection) -> str:
    conn.execute("DROP TABLE users")
    return "users dropped"


def m002_sessions(conn: sqlite3.Connection) -> str:
    conn.execute(
        "CREATE TABLE sessions ("
        "id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, day TEXT NOT NULL, "
        "minutes INTEGER NOT NULL)"
    )
    conn.execute("CREATE INDEX idx_sessions_user ON sessions(user_id)")
    return "sessions created with its index"


def m002_sessions_down(conn: sqlite3.Connection) -> str:
    conn.execute("DROP TABLE sessions")
    return "sessions dropped"


def m003_city(conn: sqlite3.Connection) -> str:
    conn.execute("ALTER TABLE users ADD COLUMN city TEXT")
    return "users.city added, nullable"


def m003_city_down(conn: sqlite3.Connection) -> str:
    conn.execute("ALTER TABLE users DROP COLUMN city")
    return "users.city dropped"


def m004_backfill(conn: sqlite3.Connection) -> str:
    batches = 0
    while True:
        cursor = conn.execute(
            "UPDATE users SET city = 'unknown' WHERE city IS NULL "
            "AND id IN (SELECT id FROM users WHERE city IS NULL LIMIT 100)"
        )
        if cursor.rowcount == 0:
            break
        batches += 1
    STATS["backfill_batches"] = batches
    return f"backfilled in {batches} batch(es)"


def m004_backfill_down(conn: sqlite3.Connection) -> str:
    conn.execute("UPDATE users SET city = NULL")
    return "city values cleared"


def m005_check(conn: sqlite3.Connection) -> str:
    """SQLite cannot add a CHECK in place: rebuild, copy, rename, re-index."""
    conn.execute(
        "CREATE TABLE users_new ("
        "id INTEGER PRIMARY KEY, "
        "email TEXT NOT NULL CHECK (email LIKE '%_@_%'), "
        "name TEXT NOT NULL, "
        "city TEXT NOT NULL)"
    )
    conn.execute("INSERT INTO users_new SELECT id, email, name, city FROM users")
    conn.execute("DROP TABLE users")
    conn.execute("ALTER TABLE users_new RENAME TO users")
    conn.execute("CREATE INDEX idx_users_email ON users(email)")
    return "users rebuilt with a CHECK and an index recreated"


def m005_check_down(conn: sqlite3.Connection) -> str:
    conn.execute(
        "CREATE TABLE users_old ("
        "id INTEGER PRIMARY KEY, email TEXT NOT NULL, name TEXT NOT NULL, city TEXT)"
    )
    conn.execute("INSERT INTO users_old SELECT id, email, name, city FROM users")
    conn.execute("DROP TABLE users")
    conn.execute("ALTER TABLE users_old RENAME TO users")
    return "users rebuilt without the CHECK"


def m006_broken(conn: sqlite3.Connection) -> str:
    conn.execute("CREATE TABLE half_done (x INTEGER)")
    conn.execute("INSERT INTO missing_table (x) VALUES (1)")
    return "this line is never reached"


def m006_broken_down(conn: sqlite3.Connection) -> str:
    conn.execute("DROP TABLE IF EXISTS half_done")
    return "half_done dropped"


MIGRATIONS = [
    Migration(1, "create users", m001_users, m001_users_down),
    Migration(2, "create sessions", m002_sessions, m002_sessions_down),
    Migration(3, "add city", m003_city, m003_city_down),
    Migration(4, "backfill city", m004_backfill, m004_backfill_down),
    Migration(5, "validate email", m005_check, m005_check_down),
]


# ---------------------------------------------------------------------------
# The runner
# ---------------------------------------------------------------------------
class Runner:
    def __init__(self, connection: sqlite3.Connection, migrations: list[Migration]):
        self.connection = connection
        self.migrations = {item.version: item for item in migrations}
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations ("
            "version INTEGER PRIMARY KEY, name TEXT NOT NULL, checksum TEXT NOT NULL, "
            "applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
        )

    def applied(self) -> dict[int, str]:
        rows = self.connection.execute(
            "SELECT version, checksum FROM schema_migrations ORDER BY version"
        ).fetchall()
        return {int(version): str(checksum) for version, checksum in rows}

    def _check_checksums(self) -> None:
        for version, checksum in self.applied().items():
            if version not in self.migrations:
                raise MigrationError(
                    f"version {version:03d} is recorded in the database but missing from the code"
                )
            expected = self.migrations[version].checksum()
            if checksum != expected:
                raise MigrationError(
                    f"migration {version:03d} was edited after it was applied "
                    f"(recorded {checksum}, now {expected}); write a new migration instead"
                )

    def apply_one(self, migration: Migration) -> str:
        applied = self.applied()
        if migration.version in applied:
            return f"{migration.version:03d} already applied"
        earlier_pending = [
            version for version in self.migrations if version < migration.version and version not in applied
        ]
        if earlier_pending:
            raise MigrationError(
                f"migration {migration.version:03d} cannot run before "
                f"{', '.join(f'{version:03d}' for version in earlier_pending)}"
            )
        self._check_checksums()
        try:
            self.connection.execute("BEGIN")
            summary = migration.up(self.connection)
            self.connection.execute(
                "INSERT INTO schema_migrations (version, name, checksum) VALUES (?, ?, ?)",
                (migration.version, migration.name, migration.checksum()),
            )
            self.connection.execute("COMMIT")
            return f"{migration.version:03d} {migration.name}: {summary}"
        except sqlite3.Error as error:
            self.connection.execute("ROLLBACK")
            raise MigrationError(f"migration {migration.version:03d} failed: {error}") from error

    def apply_all(self) -> list[str]:
        self._check_checksums()
        log = []
        for version in sorted(self.migrations):
            if version not in self.applied():
                log.append(self.apply_one(self.migrations[version]))
        return log

    def revert_last(self) -> str:
        applied = self.applied()
        if not applied:
            raise MigrationError("nothing to revert")
        version = max(applied)
        migration = self.migrations[version]
        self._check_checksums()
        try:
            self.connection.execute("BEGIN")
            summary = migration.down(self.connection)
            self.connection.execute("DELETE FROM schema_migrations WHERE version = ?", (version,))
            self.connection.execute("COMMIT")
            return f"{version:03d} reverted: {summary}"
        except sqlite3.Error as error:
            self.connection.execute("ROLLBACK")
            raise MigrationError(f"revert of {version:03d} failed: {error}") from error


def seed_users(path: Path) -> None:
    with closing(sqlite3.connect(path, isolation_level=None)) as connection:
        rows = [(index, f"user{index}@example.com", f"User {index}") for index in range(1, USERS + 1)]
        # A few rows that no email CHECK would accept: the data must be fixed first.
        for index in range(1, BAD_EMAILS + 1):
            rows[index - 1] = (index, f"user{index}-at-example", f"User {index}")
        connection.executemany("INSERT INTO users (id, email, name) VALUES (?, ?, ?)", rows)
        connection.execute("INSERT INTO sessions (user_id, day, minutes) VALUES (1, '2026-12-01', 30)")


def schema_of(connection: sqlite3.Connection, table: str) -> str:
    row = connection.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)
    ).fetchone()
    return str(row[0]) if row else ""


def indexes_of(connection: sqlite3.Connection, table: str) -> list[str]:
    return [
        str(row[0])
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'index' AND tbl_name = ? ORDER BY name",
            (table,),
        )
    ]


def main() -> int:
    findings: dict[str, object] = {}

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)

        # ---- 1 and 2: fresh apply, then idempotent -----------------------
        path = root / "app.db"
        with closing(sqlite3.connect(path, isolation_level=None)) as connection:
            runner = Runner(connection, MIGRATIONS)
            first = runner.apply_all()
            findings["first_log"] = first
            findings["applied_after_first"] = sorted(runner.applied())
            findings["second_run"] = runner.apply_all()
            findings["recorded_checksums"] = sorted(runner.applied().values())

        # ---- 3: an edited migration is refused ---------------------------
        def edited_up(conn: sqlite3.Connection) -> str:
            conn.execute("ALTER TABLE users ADD COLUMN nickname TEXT")
            return "changed meaning"

        tampered = [
            Migration(1, "create users", m001_users, m001_users_down),
            Migration(2, "create sessions", m002_sessions, m002_sessions_down),
            Migration(3, "add city", edited_up, m003_city_down),
            Migration(4, "backfill city", m004_backfill, m004_backfill_down),
            Migration(5, "validate email", m005_check, m005_check_down),
        ]
        with closing(sqlite3.connect(path, isolation_level=None)) as connection:
            try:
                Runner(connection, tampered).apply_all()
                findings["tamper"] = "no error"
            except MigrationError as error:
                findings["tamper"] = str(error)
            findings["columns_after_tamper"] = [
                row[1] for row in connection.execute("PRAGMA table_info(users)")
            ]

        # ---- 4: out of order is refused ----------------------------------
        gap_path = root / "gap.db"
        with closing(sqlite3.connect(gap_path, isolation_level=None)) as connection:
            runner = Runner(connection, MIGRATIONS)
            runner.apply_one(MIGRATIONS[0])
            try:
                runner.apply_one(MIGRATIONS[2])
                findings["gap"] = "no error"
            except MigrationError as error:
                findings["gap"] = str(error)
            findings["applied_after_gap"] = sorted(runner.applied())

        # ---- 5: a failing migration leaves nothing ----------------------
        fail_path = root / "fail.db"
        broken = Migration(6, "broken", m006_broken, m006_broken_down)
        with closing(sqlite3.connect(fail_path, isolation_level=None)) as connection:
            runner = Runner(connection, [*MIGRATIONS, broken])
            for migration in MIGRATIONS:
                runner.apply_one(migration)
            try:
                runner.apply_one(broken)
                findings["broken"] = "no error"
            except MigrationError as error:
                findings["broken"] = str(error)
            findings["half_done_exists"] = bool(schema_of(connection, "half_done"))
            findings["applied_after_failure"] = sorted(runner.applied())

        # ---- 6: rollback ------------------------------------------------
        with closing(sqlite3.connect(path, isolation_level=None)) as connection:
            runner = Runner(connection, MIGRATIONS)
            findings["rollback"] = runner.revert_last()
            findings["applied_after_rollback"] = sorted(runner.applied())
            findings["check_after_rollback"] = "CHECK" in schema_of(connection, "users")
        # put it back so the later sections see the full schema
        with closing(sqlite3.connect(path, isolation_level=None)) as connection:
            Runner(connection, MIGRATIONS).apply_all()

        # ---- 7 and 8: the backfill and the rebuild -----------------------
        migrate_path = root / "migrate.db"
        with closing(sqlite3.connect(migrate_path, isolation_level=None)) as connection:
            runner = Runner(connection, MIGRATIONS)
            for migration in MIGRATIONS[:3]:
                runner.apply_one(migration)
            seed_users(migrate_path)
            findings["seed_rows"] = connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]

            findings["backfill_log"] = runner.apply_one(MIGRATIONS[3])
            findings["null_cities"] = connection.execute(
                "SELECT COUNT(*) FROM users WHERE city IS NULL"
            ).fetchone()[0]

            try:
                runner.apply_one(MIGRATIONS[4])
                findings["rebuild_first"] = "no error"
            except MigrationError as error:
                findings["rebuild_first"] = str(error)
            findings["rows_after_refusal"] = connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            findings["schema_after_refusal"] = "CHECK" in schema_of(connection, "users")

            connection.execute(
                "UPDATE users SET email = id || '@example.com' WHERE email NOT LIKE '%_@_%'"
            )
            findings["rebuild_second"] = runner.apply_one(MIGRATIONS[4])
            findings["rows_after_rebuild"] = connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            findings["indexes_after_rebuild"] = indexes_of(connection, "users")
            try:
                connection.execute(
                    "INSERT INTO users (id, email, name, city) VALUES (9999, 'not-an-email', 'X', 'Y')"
                )
                findings["check"] = "accepted"
            except sqlite3.IntegrityError as error:
                findings["check"] = f"rejected: {error}"
            findings["final_applied"] = sorted(runner.applied())

        # ---- report ------------------------------------------------------
        print("1-2. APPLY, THEN APPLY AGAIN\n")
        for line in findings["first_log"]:
            print(f"  {line}")
        print(f"  applied: {findings['applied_after_first']}")
        print(f"  second run: {findings['second_run'] or 'nothing to do'}")
        print(f"  recorded checksums: {findings['recorded_checksums']}\n")

        print("3. AN EDITED MIGRATION IS REFUSED\n")
        print(f"  {findings['tamper']}")
        print(f"  users columns unchanged: {findings['columns_after_tamper']}\n")

        print("4. OUT OF ORDER IS REFUSED\n")
        print(f"  {findings['gap']}")
        print(f"  applied: {findings['applied_after_gap']}\n")

        print("5. A FAILING MIGRATION LEAVES NOTHING\n")
        print(f"  {findings['broken']}")
        print(f"  half_done table exists: {findings['half_done_exists']}")
        print(f"  applied: {findings['applied_after_failure']}\n")

        print("6. ROLLBACK\n")
        print(f"  {findings['rollback']}")
        print(f"  applied: {findings['applied_after_rollback']}")
        print(f"  the CHECK is gone again: {findings['check_after_rollback']}\n")

        print("7. A BATCHED BACKFILL\n")
        print(f"  {findings['backfill_log']}   ({findings['seed_rows']} rows)")
        print(f"  rows still NULL: {findings['null_cities']}\n")

        print("8. ADDING A CONSTRAINT CAN FAIL ON EXISTING DATA\n")
        print(f"  first attempt: {findings['rebuild_first']}")
        print(f"  rows intact: {findings['rows_after_refusal']}, CHECK present: {findings['schema_after_refusal']}")
        print(f"  after fixing the data: {findings['rebuild_second']}")
        print(f"  rows preserved: {findings['rows_after_rebuild']}")
        print(f"  indexes after the rebuild: {findings['indexes_after_rebuild']}")
        print(f"  a bad email is now: {findings['check']}")

        checks = [
            ("a fresh database applies every version in order",
             [line[:3] for line in findings["first_log"]] == ["001", "002", "003", "004", "005"]),
            ("all five versions are recorded", findings["applied_after_first"] == [1, 2, 3, 4, 5]),
            ("checksums are recorded per version", len(set(findings["recorded_checksums"])) == 5),
            ("a second run applies nothing", findings["second_run"] == []),
            ("an edited migration is refused and named", "003" in str(findings["tamper"])),
            ("the refused edit changed no columns", findings["columns_after_tamper"] == ["id", "email", "name", "city"]),
            ("an out-of-order migration is refused", "cannot run before" in str(findings["gap"])),
            ("nothing was applied after the refusal", findings["applied_after_gap"] == [1]),
            ("a failing migration reports the failing version", "006" in str(findings["broken"])),
            ("a failing migration leaves no table behind", findings["half_done_exists"] is False),
            ("a failing migration records nothing", findings["applied_after_failure"] == [1, 2, 3, 4, 5]),
            ("rollback removes exactly the last version", findings["applied_after_rollback"] == [1, 2, 3, 4]),
            ("rollback removed the CHECK with it", findings["check_after_rollback"] is False),
            ("the backfill filled every row", findings["null_cities"] == 0),
            ("the backfill ran in more than one batch", STATS.get("backfill_batches", 0) >= 2),
            ("the rebuild is refused while bad data exists", "failed" in str(findings["rebuild_first"])),
            ("the refusal left the rows and the old schema intact",
             findings["rows_after_refusal"] == USERS and findings["schema_after_refusal"] is False),
            ("after fixing the data the rebuild succeeds", "rebuilt" in str(findings["rebuild_second"])),
            ("the rebuild preserved every row", findings["rows_after_rebuild"] == USERS),
            ("the rebuild recreated its index", "idx_users_email" in findings["indexes_after_rebuild"]),
            ("the new CHECK rejects a bad email", "rejected" in str(findings["check"])),
        ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} migration checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A migration is a commit. Write it once, then write another.")
        return 0

    print("A migration disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
