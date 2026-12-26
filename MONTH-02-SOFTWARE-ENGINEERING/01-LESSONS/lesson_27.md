<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 27 — TRANSACTIONS, ISOLATION AND LOCKING

### BEGIN · COMMIT · ROLLBACK · WAL · BUSY TIMEOUT

<img src="https://img.shields.io/badge/SQL-TRANSACTIONS-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-05_SQL_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_27-16A34A?style=for-the-badge" />

<br>

**2 CONNECTIONS · 2 THREADS · 1 LOST DEPOSIT · 16 CHECKS**

*Read, think, write is a race.
The database will not save you.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What a Transaction Promises
3. `BEGIN`, `COMMIT`, `ROLLBACK`
4. Autocommit Is the Default
5. Atomicity, Measured
6. The Lost Update, Measured
7. Why It Happens
8. Fix One: A Single Statement
9. Fix Two: `BEGIN IMMEDIATE` and a Busy Timeout
10. Optimistic Versus Pessimistic
11. Isolation Levels
12. What SQLite Actually Gives You
13. Uncommitted Writes Are Invisible
14. Deferred, Immediate, Exclusive
15. Why the Deferred Upgrade Fails Mid-Way
16. `busy_timeout` and a Retry Policy
17. Deadlock: the Single-Writer Advantage
18. Write Skew and What Locks Cannot Fix
19. Savepoints
20. Durability and `synchronous`
21. WAL: Readers Do Not Block
22. Long Transactions Are Expensive
23. The Unit of Work in Application Code
24. Where the Boundary Goes
25. Testing Concurrency
26. The Lab You Ran
27. Anti-Patterns
28. Cheat Sheet
29. Exercises
30. Assessment
31. What Comes Next
32. Revision Notes + Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Explain all four letters of ACID with a measurement for each.
- Reproduce a lost update with two real threads, then fix it two ways.
- Say what SQLite's isolation level is, and why WAL changes concurrency without changing guarantees.
- Choose between `BEGIN`, `BEGIN IMMEDIATE` and `BEGIN EXCLUSIVE`, and explain the failure each avoids.
- Write a retry policy that is bounded, jittered and visible in the logs.
- Put a transaction boundary in the right layer of a web request.

---

# 2. WHAT A TRANSACTION PROMISES

ACID, with the honest version of each word:

| Letter | Promise | What breaks it |
|---|---|---|
| **A**tomicity | all statements or none | a crash between two writes |
| **C**onsistency | constraints hold at commit | a disabled constraint, a bad migration |
| **I**solation | concurrent work does not see half of mine | reading uncommitted data, lost updates |
| **D**urability | a committed write survives a crash | `synchronous = OFF`, a bad filesystem |

Two of the four are the database engine's job and it does them well. **Isolation is the one your
application can violate on its own** — which is the whole of today.

---

# 3. `BEGIN`, `COMMIT`, `ROLLBACK`

```sql
BEGIN;                                  -- or BEGIN DEFERRED / IMMEDIATE / EXCLUSIVE
UPDATE accounts SET balance = balance - 30 WHERE id = 1;
INSERT INTO audit (note) VALUES ('debit 30');
COMMIT;                                 -- or ROLLBACK
```

Three facts to internalise:

1. Until `COMMIT`, nothing is visible to another connection.
2. `ROLLBACK` is cheap because the writes were never applied.
3. If the connection dies mid-transaction, the engine rolls back for you — the WAL is the record.

In Python's `sqlite3`, the module has its own transaction handling. Setting
`isolation_level=None` puts you in **explicit mode**, where `BEGIN`/`COMMIT` mean exactly what they
say. That is the mode this lab uses, because implicit magic is the thing that makes concurrency
bugs invisible.

---

# 4. AUTOCOMMIT IS THE DEFAULT

Without a transaction, every statement is its own transaction:

```python
connection.execute("UPDATE accounts SET balance = balance - 30 WHERE id = 1")   # committed now
connection.execute("INSERT INTO audit (note) VALUES ('debit 30')")              # committed now
```

Two consequences, both real:

- **a crash between them leaves a debit with no audit row** — the classic half-written state;
- **a read-modify-write pair is three separate transactions**, so another thread can slip between
  the read and the write. That is exactly the lost update in §6.

Autocommit is a fine default for a single statement. It is a bug for a *unit of work*.

---

# 5. ATOMICITY, MEASURED

```text
  a failure after the debit, rolled back
  balance                          100 (started at 100)
  audit rows                       0
```

The sequence was: `BEGIN`, debit 30, insert an audit row, then raise. After `ROLLBACK`, both are
gone. Without the transaction, the balance would be 70 and the audit table empty — a customer
charged for nothing.

This is the one guarantee people trust without checking, and it is genuinely reliable. Note what it
costs, though: **everything between `BEGIN` and `COMMIT` is invisible to readers**, including the
audit row a monitor might want. §22 covers why long transactions are expensive.

---

# 6. THE LOST UPDATE, MEASURED

Two threads, each depositing 10, with a barrier forcing both reads to happen before either write:

```text
  both threads read                [100, 100]
  final balance                    110 (100 + 10 + 10 = 120 expected)
```

Both deposits "succeeded". Both wrote `110`. One deposit vanished — not an error, not a log line,
just money that no longer exists.

The interleaving that caused it:

```text
  thread A          thread B          balance
  read  → 100                         100
                    read  → 100       100
  write 110                           110
                    write 110         110   ← A's deposit is gone
```

**This is the most common data bug in production systems**, and it does not require a database
problem: it requires two users, a read, and a think.

---

# 7. WHY IT HAPPENS

The pattern has a name: **read-modify-write**. Three steps, and the invariant only holds if nothing
interleaves between the first and the third:

```text
read      balance = SELECT ...
modify    new = balance + amount
write     UPDATE ... SET balance = new
```

Every "it worked in testing" data bug of this shape has the same cause: the test had one client.
Note also that **the database is behaving correctly** — both transactions were valid, both commits
succeeded. Isolation did not fail; the *application* wrote a stale value back.

---

# 8. FIX ONE: A SINGLE STATEMENT

```sql
UPDATE accounts SET balance = balance + 10 WHERE id = 1;
```

```text
  UPDATE balance = balance + 10 →  120
```

The whole read-modify-write happens inside one statement, so the engine's own locking makes it
atomic. No transaction, no retry, no lost update.

Three conditions for this to work, and they matter:

1. the new value is a **function of the old value** (increment, decrement, set-if);
2. no application logic sits between read and write;
3. the statement is a single row, or the multi-row semantics are what you want.

If you ever find yourself writing `SELECT` then `UPDATE ... SET x = <python value>` for a counter,
you have reintroduced the race. This is the cheapest fix and it should be your default.

---

# 9. FIX TWO: `BEGIN IMMEDIATE` AND A BUSY TIMEOUT

When the decision needs application code (check a limit, compute a fee, insert a row), you must
hold a write lock across the read:

```python
connection.execute("BEGIN IMMEDIATE")     # take the write lock first
before = balance_of(connection)
connection.execute("UPDATE accounts SET balance = ? WHERE id = 1", (before + 10,))
connection.execute("COMMIT")
```

```text
  BEGIN IMMEDIATE + read/write  →  120  (errors: none)
```

Why `IMMEDIATE` and not plain `BEGIN`: a deferred transaction starts by taking a *read* lock and
only tries to upgrade when it writes. Under WAL, upgrading can fail with `database is locked` even
though you were the first to start — §15 measures exactly that. `BEGIN IMMEDIATE` takes the write
lock up front, so contention becomes a **wait at the start** instead of a **failure in the middle**.

This is the pessimistic fix: pay a lock, buy determinism.

---

# 10. OPTIMISTIC VERSUS PESSIMISTIC

| | Optimistic | Pessimistic |
|---|---|---|
| Mechanism | version column / conditional update | lock held across the work |
| On conflict | retry the whole operation | wait, then proceed |
| Contention | cheap, no blocking | bounded by `busy_timeout` |
| Best for | rare conflicts, long work | frequent conflicts, short work |
| In SQL | `UPDATE ... WHERE version = 7` | `BEGIN IMMEDIATE` |

The optimistic pattern, for completeness:

```sql
UPDATE accounts SET balance = ?, version = version + 1
WHERE id = 1 AND version = 7;
-- rowcount 0 means someone else won; re-read and retry
```

Both are correct. The rule is: **never mix them half-way** — a read outside the lock with a write
inside it is the bug from §6 wearing a transaction.

---

# 11. ISOLATION LEVELS

The four SQL standard levels, and the anomaly each prevents:

| Level | Dirty read | Non-repeatable read | Phantom read |
|---|---|---|---|
| READ UNCOMMITTED | possible | possible | possible |
| READ COMMITTED | prevented | possible | possible |
| REPEATABLE READ | prevented | prevented | possible |
| SERIALIZABLE | prevented | prevented | prevented |

The traps in this table:

- **the default differs by engine**: PostgreSQL is READ COMMITTED, MySQL InnoDB is REPEATABLE READ,
  SQLite is SERIALIZABLE;
- **"prevented" is per statement, not per transaction**, at READ COMMITTED;
- **phantom reads are about predicates** (`WHERE minutes > 30`), not rows, which is why locking
  rows cannot stop them.

If you cannot say which level your application runs at, you do not know what your concurrent code
does.

---

# 12. WHAT SQLITE ACTUALLY GIVES YOU

SQLite is **serializable** by construction: a single writer at a time, and readers see a consistent
snapshot. There is no level to choose, which is a feature and a limitation.

```text
  journal mode                      wal
```

In WAL mode:

- one writer, many readers, no reader-writer blocking;
- readers see the database as of their snapshot, so a long read does not starve a writer;
- a writer must be alone; a second writer waits (up to `busy_timeout`) or fails.

What you give up compared to PostgreSQL: concurrent writers, and therefore deadlock detection —
SQLite cannot deadlock with itself, but it *can* fail an upgrade (next sections).

---

# 13. UNCOMMITTED WRITES ARE INVISIBLE

```text
  reader while the writer is open  100 (uncommitted, invisible)
  reader after COMMIT              110
```

Two connections, one open transaction, and the reader sees the old value — then the new one after
commit. This is the isolation guarantee, measured, and it is what makes "read your own writes"
ambiguity disappear.

Note what it implies for **your own** connection: it reads its own uncommitted writes (correct), but
another connection in the same process will not. That asymmetry produces "the row exists in my
request but not in the background job" bugs, and the cause is always an uncommitted transaction.

---

# 14. DEFERRED, IMMEDIATE, EXCLUSIVE

| Form | Lock taken at `BEGIN` | Fails when |
|---|---|---|
| `BEGIN` (deferred) | none; read lock on first read | the upgrade to write fails mid-way |
| `BEGIN IMMEDIATE` | write lock | the lock is held (fails immediately or after timeout) |
| `BEGIN EXCLUSIVE` | write lock, blocks readers too | same, and kills read concurrency |

Rule for application code: **if the transaction will write, start with `IMMEDIATE`.** Deferred
transactions are only appropriate for read-only work, where taking a write lock would be waste.

`EXCLUSIVE` exists for maintenance operations (VACUUM-style work) — do not use it for ordinary
writes, because it serialises readers too.

---

# 15. WHY THE DEFERRED UPGRADE FAILS MID-WAY

Measured, with two deferred transactions that both read first:

```text
  a deferred upgrade, mid-way      OperationalError: database is locked
  BEGIN IMMEDIATE while held       OperationalError: database is locked
```

The first line is the dangerous one. Trace it:

```text
  A: BEGIN; SELECT ...        (read snapshot)
  B: BEGIN; SELECT ...        (read snapshot)
  A: UPDATE ...               (A becomes the writer — allowed, it is alone)
  B: UPDATE ...               ← B must upgrade, but its snapshot is stale → SQLITE_BUSY
```

B's transaction had already done work — read a balance, maybe called a payment API — and then fails
at the last step. Everything B did must be thrown away and retried, and the failure arrives at the
moment B is most committed to finishing.

The second line is the same contention, but caught early:

```text
  A: BEGIN IMMEDIATE          (writer lock)
  B: BEGIN IMMEDIATE          ← fails here, before any work
```

**That is the whole argument for `IMMEDIATE`**: it converts a mid-transaction failure into a
begin-transaction failure, and only the second one is cheap to retry.

---

# 16. `busy_timeout` AND A RETRY POLICY

```text
  second writer                     OperationalError: database is locked
  it gave up after                  173 ms (busy_timeout was 100)
```

The 173 ms is honest and instructive: `busy_timeout` is the total budget for lock acquisition, and
the exact elapsed time includes the statement's own overhead — it is a bound, not a schedule.

A retry policy that survives contact with production has four properties:

1. **bounded** — a maximum number of attempts (three is generous);
2. **jittered** — exponential backoff with randomness, or ten clients retry in lockstep;
3. **only on the retryable error** — `database is locked`, deadlock, serialisation failure; never on
   a constraint violation, which will fail identically every time;
4. **visible** — every retry logged with the attempt number, because a silent retry hides a
   contention problem you need to size.

```python
for attempt in range(3):
    try:
        return run_transaction()
    except sqlite3.OperationalError as error:
        if "locked" not in str(error) or attempt == 2:
            raise
        time.sleep(0.05 * (2**attempt) + random.random() * 0.01)
```

---

# 17. DEADLOCK: THE SINGLE-WRITER ADVANTAGE

A deadlock needs two transactions each holding a lock the other wants:

```text
  A holds row 1, wants row 2
  B holds row 2, wants row 1
```

PostgreSQL and MySQL detect this and kill one transaction (`deadlock detected`). SQLite cannot
deadlock with itself, because **there is only ever one writer** — which is why it has no deadlock
detector to configure.

The price is throughput: writers queue. For a study tracker that is irrelevant; for a write-heavy
service it is why you move to PostgreSQL. The transferable lesson is not "SQLite good" but
**single-writer designs trade throughput for a whole class of bugs you never have to debug.**

---

# 18. WRITE SKEW AND WHAT LOCKS CANNOT FIX

The one anomaly even SERIALIZABLE-by-lock engines have had to work for:

```text
rule: at least one doctor must be on call
A: count on-call doctors → 2, so I can leave
B: count on-call doctors → 2, so I can leave
both commit; zero doctors remain
```

Each transaction read a set and wrote a row, and neither write conflicted with the other. Row locks
cannot prevent it; you need predicate locking (true serializable), a constraint, or a single
serialised decision point.

For application code, the practical fixes are usually the boring ones: **enforce it with a
constraint the database checks** (a counter row with a `CHECK`), or route the decision through one
writer.

---

# 19. SAVEPOINTS

```sql
BEGIN;
INSERT INTO audit (note) VALUES ('kept');
SAVEPOINT inner;
INSERT INTO audit (note) VALUES ('discarded');
ROLLBACK TO inner;          -- only the inner work is undone
COMMIT;                     -- 'kept' survives
```

```text
  notes kept after ROLLBACK TO      ['kept']
```

Use savepoints for **partial failure inside a larger unit of work**: import ten rows, skip the three
that violate a constraint, keep the seven. Without a savepoint your choice is all-or-nothing.

In Python, `connection.execute("SAVEPOINT name")` in explicit mode works as shown; ORMs expose the
same idea as nested transactions.

---

# 20. DURABILITY AND `synchronous`

`COMMIT` returning does not mean the bytes are on the platter:

| `PRAGMA synchronous` | Guarantee | Cost |
|---|---|---|
| `OFF` | the OS decides; a power cut loses recent commits | fastest |
| `NORMAL` (WAL default) | survives an application crash | a reasonable trade |
| `FULL` | survives a power cut | an fsync per commit |

The measured durability check here is the weaker, honest one:

```text
  committed rows after reconnecting 1
```

Reconnecting proves the data is in the database files, not that it survived a power loss — testing
that requires pulling the plug, and you should still know which setting you have chosen.

---

# 21. WAL: READERS DO NOT BLOCK

In rollback-journal mode a writer blocks readers, so a long report stalls the whole application. In
WAL:

- readers read a snapshot and never wait for a writer;
- the writer appends to the `-wal` file instead of rewriting the database;
- checkpoints periodically fold the WAL back in.

Consequences to plan for:

- `-wal` and `-shm` files exist next to the database (backups must include them, or checkpoint
  first);
- WAL needs shared memory, so it does not work over some network filesystems;
- the WAL grows during long-running read transactions — which is the next section.

WAL is a good default for anything serving requests; the lab enables it in `connect()`.

---

# 22. LONG TRANSACTIONS ARE EXPENSIVE

Every open transaction holds a snapshot, and in WAL mode the writer cannot checkpoint past the
oldest reader. So one forgotten `BEGIN` — a paused debugger, an unclosed request, a `sleep` — has
three costs:

1. the WAL grows without bound;
2. writers fall further behind;
3. other connections see a database that is correct but increasingly stale-looking.

The rule: **a transaction should last milliseconds.** Do the network call, the file read and the
email *outside* it:

```python
data = fetch_from_api()          # slow, outside the transaction
with transaction():              # fast, inside
    repository.save(data)
```

---

# 23. THE UNIT OF WORK IN APPLICATION CODE

Three layers, three responsibilities:

| Layer | Owns | Must not |
|---|---|---|
| repository | one statement | open transactions |
| service | the unit of work | know about HTTP |
| view / handler | the request | know about `BEGIN` |

The shape that keeps this honest:

```python
@contextmanager
def transaction(connection):
    connection.execute("BEGIN IMMEDIATE")
    try:
        yield connection
    except Exception:
        connection.execute("ROLLBACK")
        raise
    else:
        connection.execute("COMMIT")
```

One `with` block, one transaction, no `commit()` sprinkled through the call stack. If a repository
method calls `commit()`, the unit of work is a fiction and partial writes become possible again.

---

# 24. WHERE THE BOUNDARY GOES

| Boundary | Good for | Failure mode |
|---|---|---|
| per statement | single atomic writes | half-written multi-step operations |
| per request / per service call | most writes | a slow external call inside the lock |
| per batch | imports, migrations | one bad row rolls back everything |
| per user action across services | distributed systems | needs outbox / saga (Day 15's outbox) |

The rule for a web handler: **one transaction per request, opened after validation, committed
before rendering.** Not around the whole request, and never around an outbound HTTP call.

And the corollary this course keeps returning to: anything the transaction cannot cover (sending an
email, calling a payment provider) needs a **outbox row written inside the transaction** — Day 15's
pattern, now with a database to make it real.

---

# 25. TESTING CONCURRENCY

Concurrency tests are notoriously flaky, for a reason worth naming: they rely on timing. The lab
avoids that trap completely, and the technique is worth copying:

- a `threading.Barrier` **forces** the interleaving instead of hoping for it — both threads read,
  then both write;
- the assertion is on the final value, not on the schedule;
- the failure is deterministic, so the test is a proof rather than a coin flip.

```python
barrier = threading.Barrier(2)
# each thread: read; barrier.wait(); write
```

What this cannot catch: `busy_timeout`-dependent behaviour (which is why the lab asserts a *range*
of milliseconds, not an exact number) and true multi-process races on other engines. For those, add
a load test, and treat every "database is locked" in production as a design signal rather than an
accident.

---

# 26. THE LAB YOU RAN

`lesson_27.py` uses a real SQLite file database, WAL mode, two or three connections, and two threads
with a barrier.

```text
ATOMICITY
  balance                          100 (started at 100)
  audit rows                       0

THE LOST UPDATE
  both threads read                [100, 100]
  final balance                    110 (100 + 10 + 10 = 120 expected)

THE TWO FIXES
  UPDATE balance = balance + 10 →  120
  BEGIN IMMEDIATE + read/write  →  120  (errors: none)

ISOLATION
  reader while the writer is open  100 (uncommitted, invisible)
  reader after COMMIT              110

LOCKING
  second writer                     OperationalError: database is locked
  it gave up after                  173 ms (busy_timeout was 100)
  a deferred upgrade, mid-way       OperationalError: database is locked
  BEGIN IMMEDIATE while held        OperationalError: database is locked

SAVEPOINTS AND DURABILITY
  notes kept after ROLLBACK TO      ['kept']
  committed rows after reconnecting 1
  journal mode                      wal

16/16 transaction checks passed
```

The suite passed on the first run, which is worth a note: the *design* did not. The first version of
the lost-update demo wrapped each thread in `BEGIN ... COMMIT`, and SQLite refused the second
transaction outright (`database is locked`) — so the race never happened and the lesson would have
been "SQLite protects you", which is false in the case that matters.

The measurement only became honest when the threads used **autocommit reads and writes**, which is
exactly how such code is written in the wild: two HTTP requests, each doing a `SELECT` and an
`UPDATE`, no transaction, no lock. **The engine was not at fault, and the bug was not in the
database** — that distinction is the whole lesson, and the fixture had to be built to express it.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| read-modify-write with no lock | lost updates, silently | atomic `UPDATE`, or `BEGIN IMMEDIATE` |
| `commit()` inside repositories | partial writes become possible | one unit of work, one boundary |
| `BEGIN` deferred for a writing transaction | failure after the work is done | `BEGIN IMMEDIATE` |
| retry without a bound | a request that never returns | 3 attempts, then fail loudly |
| retrying a constraint violation | the same error, three times | retry only on lock/serialisation errors |
| silent retries | contention you never see | log attempt number and reason |
| external call inside a transaction | WAL growth, writer starvation | call outside, write inside |
| `synchronous = OFF` in production | "committed" data lost on power cut | `NORMAL` (WAL) or `FULL` |
| `BEGIN EXCLUSIVE` for normal writes | readers blocked for no reason | `IMMEDIATE` |
| optimistic + pessimistic mixed | the race is back, now with extra steps | pick one, consistently |
| assumption of concurrent writers | code that only works on PostgreSQL | know your engine's model |
| concurrency test that relies on timing | flaky suite, ignored red | force the interleaving with a barrier |

---

# 28. CHEAT SHEET

```sql
-- write transaction, correct form
BEGIN IMMEDIATE;
  SELECT ...;
  UPDATE ...;
COMMIT;

-- atomic increment, no transaction needed
UPDATE accounts SET balance = balance + 10 WHERE id = 1;

-- optimistic
UPDATE accounts SET balance = ?, version = version + 1 WHERE id = 1 AND version = ?;

-- partial rollback
SAVEPOINT step;   ...   ROLLBACK TO step;
```

```python
connection = sqlite3.connect(path, timeout=5.0, isolation_level=None)
connection.execute("PRAGMA journal_mode = WAL")
connection.execute("PRAGMA busy_timeout = 5000")
```

```text
autocommit = one transaction per statement; fine for one statement, fatal for a unit of work
if it writes, start with BEGIN IMMEDIATE
uncommitted writes are invisible to other connections, including in the same process
retry only on lock errors, three times, with jitter, and log it
a transaction lasts milliseconds; network calls happen outside it
```

---

# 29. EXERCISES

1. **Reproduce the lost update twice.** Once with threads and a barrier, once with two `sqlite3`
   shells in two terminals. Note which one was easier to see.
2. **Fix it both ways.** Rewrite the deposit as a single `UPDATE`, then as `BEGIN IMMEDIATE` with a
   retry loop. Measure how often the retry fires with five concurrent threads.
3. **Find a real read-modify-write.** In a project of yours, search for a `SELECT` followed by an
   `UPDATE` in the same function. Fix or justify each one.
4. **Break the timeout.** Set `busy_timeout = 10` and run five writers. Read every error and decide
   which are retryable.
5. **Measure a long transaction.** Open a transaction, sleep ten seconds, and watch the `-wal` file
   grow. Then do the same with the sleep outside the transaction.
6. **Test a savepoint batch.** Import ten rows, three of which violate a constraint, and keep the
   seven using savepoints.

---

# 30. ASSESSMENT

1. Which two ACID letters does the engine guarantee, and which can your application break?
2. Why does a lost update produce no error at all?
3. What exactly does `BEGIN IMMEDIATE` change, compared to `BEGIN`?
4. Why does a deferred transaction fail *after* it has read?
5. Why is `busy_timeout` a bound rather than a schedule, and why did the lab assert a range?
6. What are the four properties of a retry policy that survives production?
7. Why can SQLite not deadlock with itself, and what does that cost?
8. What is write skew, and why do row locks not prevent it?
9. Why must an external HTTP call happen outside the transaction?
10. Where does the transaction boundary go in a web request, and why there?

---

# 31. WHAT COMES NEXT

Day 28 — **Performance: query plans, indexes, N+1.**
Correct data, correct concurrency. Tomorrow measures the third axis: why a correct query takes forty
seconds, how `EXPLAIN QUERY PLAN` tells you before your users do, which index makes a window
function cheap, and how to turn an N+1 endpoint into one query with numbers to prove it.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
autocommit: one transaction per statement, never per unit of work
read, think, write is a race; the engine is not at fault
make the write atomic in SQL when the value is a function of itself
if the transaction writes, BEGIN IMMEDIATE
deferred upgrades fail after the work is done; that is the expensive failure
retry only lock errors, three times, with jitter, and log them
uncommitted writes are invisible to everyone but you
savepoints give partial failure inside one unit of work
a transaction lasts milliseconds; network calls stay outside
know your engine: SQLite serialises writers, PostgreSQL runs them concurrently
```

## The Two Questions Before Any Write

1. Is this a single statement, or a unit of work — and does the transaction start with `IMMEDIATE`?
2. What happens if the process dies exactly here, and what happens if another writer runs now?

## Checklist

- [ ] Every multi-statement write is inside one transaction.
- [ ] Every writing transaction starts with `BEGIN IMMEDIATE` (or the engine's equivalent).
- [ ] No `commit()` calls inside repository methods.
- [ ] Counters use `SET x = x + n`, not a read followed by a write.
- [ ] Retries are bounded, jittered, filtered to lock errors, and logged.
- [ ] Savepoints used where partial success is acceptable.
- [ ] No network or filesystem calls inside an open transaction.
- [ ] `busy_timeout` is set, and the chosen value is deliberate.
- [ ] WAL is enabled for anything serving requests.
- [ ] A concurrency test exists that forces the interleaving.
- [ ] `python lesson_27.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# READ, THINK, WRITE IS A RACE.

### Day 27 — Transactions, Isolation and Locking

*Both transactions were valid.
Both commits succeeded.
One deposit is still missing.*

</div>
