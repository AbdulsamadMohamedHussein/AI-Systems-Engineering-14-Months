"""
DAY 27 — TRANSACTIONS, ISOLATION AND LOCKING
Real SQLite file database, real competing connections, real errors.

    atomicity    a failure halfway leaves no half-written state
    lost update  read-modify-write in two threads loses one write (measured)
    the fixes    an atomic UPDATE, and BEGIN IMMEDIATE with a busy timeout
    isolation    an uncommitted write is invisible to a reader
    locking      a second writer fails fast; a deferred upgrade fails mid-way
    savepoints   a nested rollback keeps the work before it
    durability   a committed row survives reconnecting

Usage
    python lesson_27.py

Exit code
    0  every transaction behaved as documented
    1  a transaction disagreed with this lesson
"""

from __future__ import annotations

import sqlite3
import sys
import tempfile
import threading
import time
from contextlib import closing
from pathlib import Path

SCHEMA = """
CREATE TABLE accounts (
    id      INTEGER PRIMARY KEY,
    balance INTEGER NOT NULL CHECK (balance >= 0)
);
CREATE TABLE audit (
    id      INTEGER PRIMARY KEY,
    note    TEXT NOT NULL
);
"""


def connect(path: Path, timeout: float = 5.0) -> sqlite3.Connection:
    connection = sqlite3.connect(path, timeout=timeout, isolation_level=None, check_same_thread=False)
    connection.execute("PRAGMA journal_mode = WAL")
    connection.execute(f"PRAGMA busy_timeout = {int(timeout * 1000)}")
    return connection


def fresh(path: Path, balance: int = 100) -> None:
    with closing(connect(path)) as connection:
        connection.executescript(SCHEMA)
        connection.execute("INSERT INTO accounts (id, balance) VALUES (1, ?)", (balance,))


def balance_of(connection: sqlite3.Connection) -> int:
    row = connection.execute("SELECT balance FROM accounts WHERE id = 1").fetchone()
    return int(row[0])


def deposit_read_modify_write(path: Path, amount: int, barrier: threading.Barrier, results: list) -> None:
    """The dangerous pattern: read, think, write."""
    try:
        with closing(connect(path)) as connection:
            before = balance_of(connection)
            barrier.wait(timeout=10)          # both threads have read the same value
            connection.execute("UPDATE accounts SET balance = ? WHERE id = 1", (before + amount,))
            results.append(before)
    except sqlite3.Error as error:
        results.append(f"error: {error}")


def deposit_immediate(path: Path, amount: int, barrier: threading.Barrier, results: list) -> None:
    """The safe pattern: take the write lock before reading."""
    try:
        with closing(connect(path)) as connection:
            barrier.wait(timeout=10)
            connection.execute("BEGIN IMMEDIATE")
            before = balance_of(connection)
            time.sleep(0.02)
            connection.execute("UPDATE accounts SET balance = ? WHERE id = 1", (before + amount,))
            connection.execute("COMMIT")
            results.append(before)
    except sqlite3.Error as error:
        results.append(f"error: {error}")


def describe(error: Exception) -> str:
    return f"{type(error).__name__}: {error}"


def main() -> int:
    findings: dict[str, object] = {}

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)

        # ---- 1. atomicity -------------------------------------------------
        db = root / "atomic.db"
        fresh(db)
        with closing(connect(db)) as connection:
            try:
                connection.execute("BEGIN")
                connection.execute("UPDATE accounts SET balance = balance - 30 WHERE id = 1")
                connection.execute("INSERT INTO audit (note) VALUES ('debit 30')")
                raise RuntimeError("the process died after the debit")
            except RuntimeError:
                connection.rollback()
        with closing(connect(db)) as connection:
            findings["atomic_balance"] = balance_of(connection)
            findings["atomic_audit"] = connection.execute("SELECT COUNT(*) FROM audit").fetchone()[0]

        # ---- 2. the lost update -------------------------------------------
        db = root / "lost.db"
        fresh(db)
        results: list = []
        barrier = threading.Barrier(2)
        threads = [
            threading.Thread(target=deposit_read_modify_write, args=(db, 10, barrier, results))
            for _ in range(2)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=30)
        with closing(connect(db)) as connection:
            findings["lost_balance"] = balance_of(connection)
        findings["lost_reads"] = sorted(item for item in results if isinstance(item, int))

        # ---- 3a. the atomic fix -------------------------------------------
        db = root / "atomic_fix.db"
        fresh(db)

        def atomic_deposit(path: Path, barrier: threading.Barrier) -> None:
            with closing(connect(path)) as connection:
                barrier.wait(timeout=10)
                connection.execute("UPDATE accounts SET balance = balance + 10 WHERE id = 1")

        barrier = threading.Barrier(2)
        threads = [
            threading.Thread(target=lambda: atomic_deposit(db, barrier)) for _ in range(2)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=30)
        with closing(connect(db)) as connection:
            findings["atomic_fix_balance"] = balance_of(connection)

        # ---- 3b. the locking fix ------------------------------------------
        db = root / "immediate.db"
        fresh(db)
        results = []
        barrier = threading.Barrier(2)
        threads = [
            threading.Thread(target=deposit_immediate, args=(db, 10, barrier, results))
            for _ in range(2)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=30)
        with closing(connect(db)) as connection:
            findings["immediate_balance"] = balance_of(connection)
        findings["immediate_errors"] = [item for item in results if isinstance(item, str)]

        # ---- 4. isolation: uncommitted writes are invisible ---------------
        db = root / "isolation.db"
        fresh(db)
        writer = connect(db)
        reader = connect(db)
        writer.execute("BEGIN IMMEDIATE")
        writer.execute("UPDATE accounts SET balance = balance + 10 WHERE id = 1")
        findings["reader_during_write"] = balance_of(reader)
        writer.execute("COMMIT")
        findings["reader_after_commit"] = balance_of(reader)
        writer.close()
        reader.close()

        # ---- 5. a second writer fails fast --------------------------------
        db = root / "busy.db"
        fresh(db)
        holder = connect(db)
        holder.execute("BEGIN IMMEDIATE")
        holder.execute("UPDATE accounts SET balance = balance + 1 WHERE id = 1")
        started = time.perf_counter()
        try:
            with closing(connect(db, timeout=0.1)) as impatient:
                impatient.execute("BEGIN IMMEDIATE")
                impatient.execute("UPDATE accounts SET balance = balance + 1 WHERE id = 1")
            findings["busy"] = "no error"
        except sqlite3.OperationalError as error:
            findings["busy"] = describe(error)
        findings["busy_waited_ms"] = round((time.perf_counter() - started) * 1000)
        holder.execute("COMMIT")
        holder.close()

        # ---- 6. the deferred upgrade fails mid-transaction -----------------
        db = root / "upgrade.db"
        fresh(db)
        first = connect(db)
        second = connect(db)
        first.execute("BEGIN")
        first.execute("SELECT balance FROM accounts").fetchone()
        second.execute("BEGIN")
        second.execute("SELECT balance FROM accounts").fetchone()
        first.execute("UPDATE accounts SET balance = balance + 1 WHERE id = 1")
        try:
            second.execute("UPDATE accounts SET balance = balance + 1 WHERE id = 1")
            findings["upgrade"] = "no error"
        except sqlite3.OperationalError as error:
            findings["upgrade"] = describe(error)
        first.execute("COMMIT")
        first.close()
        second.rollback()
        second.close()

        # ---- 7. BEGIN IMMEDIATE fails at the start instead ----------------
        db = root / "immediate_busy.db"
        fresh(db)
        holder = connect(db)
        holder.execute("BEGIN IMMEDIATE")
        try:
            with closing(connect(db, timeout=0.1)) as other:
                other.execute("BEGIN IMMEDIATE")
            findings["immediate_busy"] = "no error"
        except sqlite3.OperationalError as error:
            findings["immediate_busy"] = describe(error)
        holder.execute("COMMIT")
        holder.close()

        # ---- 8. savepoints -------------------------------------------------
        db = root / "savepoint.db"
        fresh(db)
        with closing(connect(db)) as connection:
            connection.execute("BEGIN")
            connection.execute("INSERT INTO audit (note) VALUES ('kept')")
            connection.execute("SAVEPOINT inner")
            connection.execute("INSERT INTO audit (note) VALUES ('discarded')")
            connection.execute("ROLLBACK TO inner")
            connection.execute("COMMIT")
            findings["savepoint_notes"] = [
                row[0] for row in connection.execute("SELECT note FROM audit ORDER BY id")
            ]

        # ---- 9. durability -------------------------------------------------
        db = root / "durable.db"
        fresh(db)
        writer = connect(db)
        writer.execute("BEGIN IMMEDIATE")
        writer.execute("INSERT INTO audit (note) VALUES ('committed')")
        writer.execute("COMMIT")
        writer.close()
        with closing(connect(db)) as reopened:
            findings["reopened_notes"] = reopened.execute("SELECT COUNT(*) FROM audit").fetchone()[0]
            findings["journal_mode"] = reopened.execute("PRAGMA journal_mode").fetchone()[0]

        # ---- report --------------------------------------------------------
        print("ATOMICITY\n")
        print("  a failure after the debit, rolled back")
        print(f"  balance                          {findings['atomic_balance']} (started at 100)")
        print(f"  audit rows                       {findings['atomic_audit']}")

        print("\nTHE LOST UPDATE\n")
        print(f"  both threads read                {findings['lost_reads']}")
        print(f"  final balance                    {findings['lost_balance']} (100 + 10 + 10 = 120 expected)")
        print("  two deposits, one survivor: the second write overwrote the first")

        print("\nTHE TWO FIXES\n")
        print(f"  UPDATE balance = balance + 10 →  {findings['atomic_fix_balance']}")
        print(f"  BEGIN IMMEDIATE + read/write  →  {findings['immediate_balance']}"
              f"  (errors: {findings['immediate_errors'] or 'none'})")

        print("\nISOLATION\n")
        print(f"  reader while the writer is open  {findings['reader_during_write']} (uncommitted, invisible)")
        print(f"  reader after COMMIT              {findings['reader_after_commit']}")

        print("\nLOCKING\n")
        print(f"  second writer                     {findings['busy']}")
        print(f"  it gave up after                  {findings['busy_waited_ms']} ms (busy_timeout was 100)")
        print(f"  a deferred upgrade, mid-way       {findings['upgrade']}")
        print(f"  BEGIN IMMEDIATE while held        {findings['immediate_busy']}")
        print("  the upgrade failure happens after the read; the immediate one happens before any work")

        print("\nSAVEPOINTS AND DURABILITY\n")
        print(f"  notes kept after ROLLBACK TO      {findings['savepoint_notes']}")
        print(f"  committed rows after reconnecting {findings['reopened_notes']}")
        print(f"  journal mode                      {findings['journal_mode']}")

        checks = [
            ("a rolled-back transaction changes nothing", findings["atomic_balance"] == 100),
            ("the audit row was rolled back too", findings["atomic_audit"] == 0),
            ("both threads read the same value", findings["lost_reads"] == [100, 100]),
            ("the race loses one deposit", findings["lost_balance"] == 110),
            ("an atomic UPDATE keeps both", findings["atomic_fix_balance"] == 120),
            ("BEGIN IMMEDIATE keeps both", findings["immediate_balance"] == 120),
            ("BEGIN IMMEDIATE raised no errors", findings["immediate_errors"] == []),
            ("an uncommitted write is invisible", findings["reader_during_write"] == 100),
            ("a committed write becomes visible", findings["reader_after_commit"] == 110),
            ("a second writer is refused", "locked" in str(findings["busy"])),
            ("refusal respected the busy timeout", 50 <= int(findings["busy_waited_ms"]) <= 2000),
            ("a deferred upgrade fails mid-transaction", "locked" in str(findings["upgrade"])),
            ("BEGIN IMMEDIATE fails before any work", "locked" in str(findings["immediate_busy"])),
            ("a savepoint keeps the earlier work", findings["savepoint_notes"] == ["kept"]),
            ("a committed row survives reconnecting", findings["reopened_notes"] == 1),
            ("WAL mode is active", str(findings["journal_mode"]).lower() == "wal"),
        ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} transaction checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("Read, think, write is a race. The database will not save you.")
        return 0

    print("A transaction disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
