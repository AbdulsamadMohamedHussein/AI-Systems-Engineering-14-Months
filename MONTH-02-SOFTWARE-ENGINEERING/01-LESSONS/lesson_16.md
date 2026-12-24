<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 16 — INTEGRATION AND API TESTING

### REAL SQLITE · REAL SERVER · REAL CLIENT

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-03_TESTING-06B6D4?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_16-16A34A?style=for-the-badge" />

<br>

**12 CHECKS · 16 HTTP REQUESTS · 9 SERVER STARTS · 718 MS**

*Day 15 replaced the collaborators.
Today puts the real ones back — on purpose, and under controlled conditions.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What Integration Tests Are For
3. The Seam You Are Testing
4. Three Ways to Isolate a Test Database
5. The `:memory:` Trap
6. Why Connection-per-Request Changes Everything
7. Schema and Migrations in Tests
8. Fresh Database per Test
9. Rollback Isolation
10. What Rollback Cannot Hide
11. Seeding Test Data
12. API Tests: Real Client or Test Client
13. The Server Lifecycle in Tests
14. The Client Must Bypass the Proxy
15. What to Assert: Status, Body, Persisted Effect
16. Negative Paths Are the Contract Too
17. 400 or 422?
18. Type Boundaries at the JSON Edge
19. The Restart Test
20. Isolation Between API Tests
21. What a Real Server Costs
22. Where These Tests Sit in the Pyramid
23. What Not to Assert
24. Contract, Integration, End-to-End: The Difference Again
25. Designing the Test Client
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

- Choose between a fresh database per test, rollback isolation, and a shared database — and
  defend the choice.
- Explain why `:memory:` fails in any code that opens more than one connection.
- Apply the schema in tests the same way production applies it.
- Test an HTTP API through a real client against a live server on an ephemeral port.
- Assert status codes, JSON bodies and persisted effects, including the negative paths.
- Measure what a real-server suite costs and keep it inside the feedback budget.

---

# 2. WHAT INTEGRATION TESTS ARE FOR

A unit test with a fake proves your logic. It cannot prove that:

- your SQL is valid against a real query engine;
- your table really has the column you selected;
- commits really persist, and rollbacks really discard;
- your JSON serialisation matches what a client will parse;
- your status codes are the ones the client handles;
- your server starts, listens, and shuts down cleanly.

Those are **wiring promises**, and wiring is exactly what fakes remove. Day 15's fake proved the
streak logic; it said nothing about whether `INSERT INTO sessions (minutes) VALUES (?)` runs,
or whether `POST /sessions` returns 201 or 500. Integration testing is where the real
collaborators get their say.

---

# 3. THE SEAM YOU ARE TESTING

An integration test should cross **one** seam at a time:

| Seam | Real side | What you learn |
|---|---|---|
| repository ↔ database | SQLite file | SQL, schema, transactions |
| handler ↔ repository | both real, no network | request mapping, validation |
| client ↔ server | HTTP over localhost | serialisation, status codes, lifecycle |

Crossing all three at once is an end-to-end test, which is fine in small numbers (Day 13). The
lab deliberately has two groups: four checks on the database seam alone, and eight on the full
HTTP path. When the database group fails, you know it is not the network.

---

# 4. THREE WAYS TO ISOLATE A TEST DATABASE

| Strategy | Cost per test | Isolation | Watch out for |
|---|---|---|---|
| **Fresh file per test** | milliseconds | total | temp directory cleanup, open handles |
| **One connection, rollback per test** | microseconds | good | committed writes escape; other connections see the rows |
| **Shared database, truncate between tests** | low | good | order of deletes, sequences, forgetting a table |

The lab demonstrates all three, including the failure mode of the shared approach:

```text
  PASS  a shared file leaks between tests
```

That check passes **because the leak is visible**: test one commits a row, test two opens the
same file and counts one row. Isolation is not something a database gives you; it is something
your test design has to build.

---

# 5. THE `:memory:` TRAP

`sqlite3.connect(":memory:")` creates a **private, per-connection** database. Two connections to
`":memory:"` are two different databases:

```python
first = sqlite3.connect(":memory:")
SqliteRepository(first).add(30)

second = sqlite3.connect(":memory:")
second.execute("SELECT COUNT(*) FROM sessions")
# sqlite3.OperationalError: no such table: sessions
```

And even after the second connection creates its own schema, the first database's rows are
invisible to it — `SqliteRepository(second).count()` is `0`.

This is not an obscure edge case. It is the default outcome of putting `:memory:` into any
application that opens a connection per operation — which includes the HTTP server in this
lesson, most web frameworks, and most connection pools. The app starts, every request sees an
empty database, and the tests that used one shared connection are the only place it ever worked.

If you genuinely need an in-memory database shared across connections, SQLite has a URI for it:

```python
sqlite3.connect("file:testdb?mode=memory&cache=shared", uri=True)
```

It lives as long as at least one connection stays open — which is itself a lifetime you now have
to manage. A temp file is usually simpler.

---

# 6. WHY CONNECTION-PER-REQUEST CHANGES EVERYTHING

The lab's handler opens a new connection inside every request:

```python
with closing(sqlite3.connect(db_path)) as connection:
    repo = SqliteRepository(connection)
    session_id = repo.add(minutes)
    total = repo.total()
```

Three reasons this is the right pattern to teach:

1. **It is what real servers do.** Connections are request-scoped; the pool hands one out and
   takes it back.
2. **It is thread-safe by construction.** `ThreadingHTTPServer` handles requests on separate
   threads, and a SQLite connection belongs to the thread that created it. Sharing one global
   connection would need `check_same_thread=False` and a lock you have not thought about.
3. **It forces the isolation question into the open.** Once connections are per-request, the
   database must be a file (or a shared-cache URI), and the test must manage that file's
   lifetime.

The corollary for tests: **test through the same connection pattern production uses.** A suite
that passes only because it shares one connection has tested a deployment you do not have.

---

# 7. SCHEMA AND MIGRATIONS IN TESTS

Every test database starts with no tables. Something must create them, and that something
should be **the same code production uses**:

```python
class SqliteRepository:
    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection
        self.connection.execute(
            "CREATE TABLE IF NOT EXISTS sessions (id INTEGER PRIMARY KEY, minutes INTEGER NOT NULL)"
        )
```

In this small project the repository applies its own schema. In a grown-up project that role
belongs to migrations (Day 29), and the rule becomes:

> **Run the real migrations in test setup. Never maintain a separate `schema_for_tests.sql`.**

A hand-maintained test schema drifts silently: tests pass against a column production dropped
last month. Running real migrations also tests the migrations — a free integration test of the
most dangerous files in the repo.

---

# 8. FRESH DATABASE PER TEST

```python
def a_fresh_database_per_test_starts_empty():
    with tempfile.TemporaryDirectory() as folder:
        for index in range(2):
            path = Path(folder) / f"test_{index}.db"
            with closing(sqlite3.connect(path)) as connection:
                repo = SqliteRepository(connection)
                assert repo.count() == 0, f"test {index} did not start empty"
                repo.add(30)
```

Two tests, two files, each provably empty at the start. This is the strongest and simplest
isolation, and at SQLite speeds it is cheap enough to be the default.

The one real hazard is resource lifetime, and it is the same lesson Day 13 learned the hard
way: **close the connection before the temp directory is cleaned up.** On Windows an open handle
makes `TemporaryDirectory` cleanup raise `PermissionError`. The `closing(...)` context manager
in every check exists for that reason.

---

# 9. ROLLBACK ISOLATION

The classic speed optimisation: one shared connection, each test runs inside a transaction, and
the teardown rolls back instead of committing.

```python
repo.connection.execute("INSERT INTO sessions (minutes) VALUES (30)")
# ... assertions ...
connection.rollback()
assert repo.count() == 0
```

The lab demonstrates the row disappearing. In pytest form (Day 17's tooling, and the shape you
will use at work):

```python
@pytest.fixture
def connection():
    conn = sqlite3.connect(":memory:")
    SqliteRepository(conn)          # apply the real schema
    yield conn
    conn.rollback()                 # nothing the test did survives
    conn.close()
```

Because a single `:memory:` connection is private, this is the one place `:memory:` is a good
choice: one connection, created per test, rolled back and closed.

---

# 10. WHAT ROLLBACK CANNOT HIDE

Rollback isolation has two holes, and both bite exactly once per project:

1. **A commit inside the code under test is real.** The lab's `add()` commits. On a shared
   connection a rollback after a commit discards nothing. Rollback isolation only works if the
   service does not commit — which usually means moving transaction ownership **out** of the
   repository and into the test or the request boundary. That is a design decision, not a test
   trick.
2. **Other connections cannot see your uncommitted rows.** If the code under test opens its own
   connection (like the lab's handler), it will not see the rows your test just inserted but not
   committed. Rollback isolation is incompatible with connection-per-request code.

The honest summary: **rollback for single-connection unit-of-work code, fresh files for
anything that opens its own connections.** The lab's API tests all use fresh files for exactly
this reason.

---

# 11. SEEDING TEST DATA

Three ways to get data into an integration test, in order of preference:

1. **Through the repository** — `repo.add(30)`. Fast, readable, tests the write path too.
2. **Through the API** — `post_json(port, {"minutes": 30})`. Realistic, but every seed costs a
   request and couples the test to the write endpoint working.
3. **Raw SQL** — `connection.execute("INSERT ...")`. Necessary only for states the application
   cannot produce (legacy rows, broken invariants you are testing the reader against).

Avoid seeding through raw SQL when the repository can do it: SQL seeds duplicate the schema
knowledge in every test, and a column rename breaks twenty tests instead of one.

---

# 12. API TESTS: REAL CLIENT OR TEST CLIENT

Frameworks offer test clients that call your app in-process (Flask's `app.test_client()`,
FastAPI's `TestClient`). They are fast and convenient. A real socket client is slower and more
honest:

| | In-process test client | Real HTTP client |
|---|---|---|
| Speed | microseconds | milliseconds |
| Tests serialisation | mostly | exactly |
| Tests the server lifecycle | no | yes |
| Catches "works in WSGI, breaks under a real server" | no | yes |
| Needs port and thread management | no | yes |

The lab chooses the real client because the lifecycle is part of today's subject: starting on an
ephemeral port, serving on a thread, shutting down cleanly, and restarting over the same file.
At work, a common split is in-process clients for the many endpoint tests and a handful of
real-socket tests for the lifecycle.

---

# 13. THE SERVER LIFECYCLE IN TESTS

```python
@contextmanager
def running_server(db_path: Path):
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(db_path))
    thread = threading.Thread(target=lambda: server.serve_forever(poll_interval=0.05), daemon=True)
    thread.start()
    try:
        yield server.server_address[1]
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
```

Four details, each learned from a real failure mode:

- **Port `0`** asks the OS for a free port. Hard-coding `8080` makes tests fail whenever
  anything else is running, and makes parallel runs impossible.
- **`try/finally`** guarantees shutdown even when the test fails. A leaked server holds its port
  and its database handle into the next test.
- **`thread.join()`** waits for the serve loop to actually finish before the temp directory is
  removed — another Windows `PermissionError` avoided.
- **`poll_interval=0.05`** is not a micro-optimisation: the default `0.5` meant every shutdown
  cost half a second, and the suite went from **4844 ms to 718 ms** with this one change.

---

# 14. THE CLIENT MUST BYPASS THE PROXY

```python
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
```

`urllib` honours `HTTP_PROXY` and `HTTPS_PROXY` from the environment. On a developer machine
with a proxy configured, a request to `http://127.0.0.1:PORT` can be sent **to the proxy**,
which cannot reach your test server. The failure looks like a network problem and is actually a
test-client configuration problem.

The empty `ProxyHandler({})` disables proxying for this opener. The general rule:
**a test that talks to localhost should never inherit the machine's network configuration** —
proxies, VPN routes, custom DNS. (This lab hit the proxy issue in real life twice while pushing
these lessons; localhost tests are where you notice it.)

---

# 15. WHAT TO ASSERT: STATUS, BODY, PERSISTED EFFECT

Every API test should be able to answer three questions:

```python
status, body = post_json(port, {"minutes": 30})
assert status == 201, status
assert body == {"id": 1, "total": 30}, body
```

1. **Status** — the contract's first byte. `200` versus `201` is a design decision; test the one
   you chose, not whichever the framework defaults to.
2. **Body** — the exact JSON for small responses, or the specific fields for large ones. Exact
   equality on `{"id": 1, "total": 30}` is possible because the database is fresh: ids are
   deterministic.
3. **Persisted effect** — a follow-up `GET /total` proving the write is visible to other
   requests. A 201 with nothing stored is a bug that body assertions alone will not catch.

The negative twin of (3) matters just as much, and the lab asserts it: after a 422, the total is
still zero. **A rejected request must not persist.**

---

# 16. NEGATIVE PATHS ARE THE CONTRACT TOO

The lab spends five of eight API checks on things going wrong:

```text
  PASS  malformed json is a 400
  PASS  negative minutes is a 422
  PASS  wrong types are a 422
  PASS  unknown paths are a 404
  PASS  the wrong method is a 405
```

Clients are written against your errors as much as against your successes. A frontend that
shows "invalid input" on 400 and "try again later" on 500 depends on the distinction. If your
handler raises and the framework turns everything into 500, no happy-path test will ever tell
you.

---

# 17. 400 OR 422?

The lab separates two failure kinds, following Day 9's boundary taxonomy:

| Status | Meaning | Example |
|---|---|---|
| **400 Bad Request** | the request is not even parseable | `{not json` |
| **422 Unprocessable Entity** | well-formed JSON, semantically wrong | `{"minutes": -5}` |

The distinction is useful to clients: a 400 means "your serialisation is broken" (a bug in the
client), a 422 means "your value is not allowed" (something to show the user).

What matters more than the specific numbers is that **the mapping is deliberate and tested**.
`400` for everything is a defensible API. `500` for a validation error is not — that is an
unhandled exception wearing a status code.

---

# 18. TYPE BOUNDARIES AT THE JSON EDGE

```python
if not isinstance(minutes, int) or isinstance(minutes, bool) or minutes <= 0:
    self.respond(422, {"error": "minutes must be a positive integer"})
```

The `isinstance(minutes, bool)` clause looks redundant until you remember:
**`bool` is a subclass of `int` in Python**, so `isinstance(True, int)` is `True`. Without the
clause, `{"minutes": true}` passes validation and stores `1`.

The lab tests all three wrong types:

```python
for payload in ({"minutes": True}, {"minutes": 30.5}, {"minutes": "30"}):
    status, _ = post_json(port, payload)
    assert status == 422, (payload, status)
```

This is Day 14's boundary thinking at a new seam. JSON has no integer type and no date type, so
**every JSON endpoint is a boundary where types must be re-established**. `true`, `30.5`, and
`"30"` are three equivalence classes of wrong, and each one is a test.

---

# 19. THE RESTART TEST

```python
with running_server(path) as port:
    post_json(port, {"minutes": 30})
    post_json(port, {"minutes": 45})
with running_server(path) as port:
    status, body = request(port, "GET", "/total")
    assert body == {"total": 75}, "the restart lost committed data"
```

One test, two server processes' worth of lifetime, same file. It proves:

- commits reach disk (not just the connection's cache);
- the schema can be re-applied over an existing file (`CREATE TABLE IF NOT EXISTS` is idempotent);
- the server starts cleanly against a populated database, not just an empty one.

This is the cheapest durability test there is, and it catches a surprising class of bugs —
notably "the schema migration only runs on an empty database".

---

# 20. ISOLATION BETWEEN API TESTS

Each API check in the lab creates its own `TemporaryDirectory` and its own server. That costs
nine server starts across eight checks and buys three things:

1. **Deterministic ids** — `{"id": 1, ...}` is assertable because the database is fresh.
2. **No ordering constraints** — any check can run alone, in any order, in parallel.
3. **Failures do not cascade** — a leaked row cannot turn ten later tests red and disguise the
   real one.

If the suite ever gets slow, the first optimisation is **not** sharing the database — it is
sharing the *server* while keeping per-test databases (the port is the expensive part, not the
file). The measurements in §21 tell you when you have a problem worth solving.

---

# 21. WHAT A REAL SERVER COSTS

```text
12/12 checks, 16 real HTTP requests, 9 server starts, 718 ms
```

Read the budget:

- ~80 ms per check including a server start, real requests, and a temp database;
- 718 ms for the whole integration suite — comfortably inside the "run on every save" budget
  from Day 13;
- the first version of this suite took **4844 ms**, almost all of it `serve_forever`'s default
  500 ms shutdown poll.

Two conclusions. First, **integration does not mean slow**: a well-built real-server suite can
sit in the inner loop. Second, **measure before you optimise**: the 6.7× speedup came from one
`poll_interval` argument, not from a redesign, and it was found by timing the suite rather than
by guessing.

---

# 22. WHERE THESE TESTS SIT IN THE PYRAMID

Day 13's pyramid had four levels; today fills in the two upper-middle ones with real content:

```text
        e2e          3-4 full user paths, real everything
      integration    this lesson: one real collaborator at a time
       contract      one suite, every implementation (Day 13)
         unit        pure logic with fakes (Days 13-15)
```

The unit suite still carries the weight: streak logic, validation rules, boundary values —
hundreds of cases, milliseconds. Integration tests are few because each one is broad: a single
`POST /sessions` happy path exercises the handler, validation, repository, SQL, commit and
serialisation at once. You do not need fifty of them; you need the ones that cross a seam no
other test crosses.

---

# 23. WHAT NOT TO ASSERT

Integration tests fail for their own reasons, and some assertions make it worse:

- **Do not assert on internal state** — connection attributes, handler internals, repository
  caches. Assert through the API and through the database: those are the two real surfaces.
- **Do not assert exact error strings you did not choose** — SQLite's messages and the
  framework's default error pages change between versions. Assert your own error bodies exactly,
  and third-party messages not at all.
- **Do not assert timing** — "responds in under 50 ms" is a flaky test by construction. Measure
  performance separately (Day 28).
- **Do not reuse rows across tests** — a row inserted by test A and read by test B is an order
  dependency, not a fixture.

---

# 24. CONTRACT, INTEGRATION, END-TO-END: THE DIFFERENCE AGAIN

These three get confused constantly, so here is the lab's own example of each:

| Level | In this repository | Question answered |
|---|---|---|
| Contract | Day 13: `starts empty`, `preserves order`, `returns a copy` against memory and SQLite | can implementations be substituted? |
| Integration | Day 16: `POST /sessions` returns 201, rollback discards rows | do the real parts actually fit? |
| End-to-end | Day 13: the CLI logs and persists across two runs | does the product work for a user? |

A missing `ORDER BY` is caught cheapest at contract level. A missing `commit()` is caught at
integration level (the restart test). A missing route registration only shows up at API or e2e
level. Different defects, different seams, different cheapest test.

---

# 25. DESIGNING THE TEST CLIENT

The lab's client is twelve lines and returns `(status, body)` for both success and error:

```python
try:
    with OPENER.open(req, timeout=10) as response:
        return response.status, json.loads(response.read())
except urllib.error.HTTPError as error:
    return error.code, json.loads(error.read())
```

Two design decisions worth copying:

1. **Errors are data, not exceptions.** `urllib` raises on 4xx and 5xx; the helper converts that
   back into a status and a body. Tests then read `status, body = post_json(...)` and assert
   uniformly — no `try/except` in every negative test.
2. **One helper for JSON, one for raw bytes.** `post_json(port, payload)` serialises; `request(
   port, "POST", path, b"{not json")` sends raw bytes. You cannot test malformed JSON through a
   helper that only accepts valid objects.

---

# 26. THE LAB YOU RAN

`lesson_16.py` contains a SQLite repository, a `ThreadingHTTPServer` API with connection-per-
request handlers, a proxy-bypassing urllib client, and twelve checks in two groups. Standard
library only.

```text
DATABASE ISOLATION

  PASS  memory databases are per connection
  PASS  a shared file leaks between tests
  PASS  rollback undoes a test's writes
  PASS  a fresh database per test starts empty

API, THROUGH A REAL CLIENT

  PASS  post creates and returns the total
  PASS  two posts persist across requests
  PASS  malformed json is a 400
  PASS  negative minutes is a 422
  PASS  wrong types are a 422
  PASS  unknown paths are a 404
  PASS  the wrong method is a 405
  PASS  data survives a server restart

12/12 checks, 16 real HTTP requests, 9 server starts, 718 ms
Real database, real server, real client — and the hazards are on the record.
```

**The demonstration that failed first.** The initial `:memory:` check constructed a
`SqliteRepository` on the second connection and expected `no such table`. It got no error at
all, because the repository's constructor runs `CREATE TABLE IF NOT EXISTS` — the check had
accidentally created the very schema it was trying to prove absent. The fix was to query with
raw SQL first (which does raise), and then assert that even after creating the schema, the row
count is zero. Two facts instead of one, and both are now on the record.

The same pattern as Days 13–15: **a demonstration of a hazard must assert the hazard**, and when
it does not fire, the demonstration is wrong before the code is.

**The measured speedup.** First full run: 4844 ms. After `poll_interval=0.05`: 718 ms. The
suite is the same twelve checks; only the shutdown wait changed.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `:memory:` with per-operation connections | empty database on every request | temp file, or shared-cache URI |
| Separate `schema_for_tests.sql` | tests pass against a schema production dropped | run real migrations in setup |
| Shared database without cleanup | order-dependent, cascading failures | fresh file per test, or rollback |
| Rollback around code that commits | isolation silently does nothing | move commit ownership out of the repository |
| Hard-coded port 8080 | fails when anything else runs | port 0, read the assigned port |
| Server started without `try/finally` | leaked port and handles on failure | context manager with shutdown + join |
| Asserting only the happy path | clients break on untested error codes | test 400/404/405/422 explicitly |
| `isinstance(x, int)` for JSON booleans | `true` stored as `1` | exclude `bool` explicitly |
| Asserting response times | flaky by construction | measure performance separately |
| Seeding with raw SQL everywhere | schema knowledge duplicated per test | seed through the repository |
| Disabling proxies globally to fix tests | breaks other network use | empty `ProxyHandler` on the test opener only |

---

# 28. CHEAT SHEET

```python
# fresh database per test, handles closed before cleanup
with tempfile.TemporaryDirectory() as folder:
    with closing(sqlite3.connect(Path(folder) / "test.db")) as connection:
        repo = SqliteRepository(connection)
        assert repo.count() == 0

# server on an ephemeral port, always shut down
server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
thread = threading.Thread(target=lambda: server.serve_forever(poll_interval=0.05), daemon=True)
thread.start()
...
server.shutdown(); server.server_close(); thread.join()

# client that never uses the machine's proxy
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

# errors are data: return (status, body) for 4xx/5xx too
except urllib.error.HTTPError as error:
    return error.code, json.loads(error.read())

# JSON type boundary: bool is an int in Python
if not isinstance(minutes, int) or isinstance(minutes, bool) or minutes <= 0:
    ...
```

```text
one real collaborator per test; one seam per failure
fresh file per test for anything that opens its own connections
rollback only when the code under test never commits
run real migrations in setup, never a parallel test schema
assert status, body, and the persisted effect — including after a rejection
measure the suite; slow is usually one setting, not a redesign
```

---

# 29. EXERCISES

1. **Reproduce the trap.** Point your app's test configuration at `:memory:` while the app opens
   a connection per operation. Record the first symptom, then fix it with a temp file.
2. **Break the isolation.** Share one database file across two tests without cleanup, watch the
   second inherit rows, then fix it with per-test files. Keep both versions.
3. **Test the rollback boundary.** Write a test that rolls back, then have the code under test
   commit. Explain why the row survives and what design change makes rollback isolation possible.
4. **Add the negative paths.** For one endpoint, write the 400, 404, 405 and 422 tests. Assert
   that the total is unchanged after each rejection.
5. **Restart durability.** Add the restart test to your own API. Then make the schema setup
   non-idempotent and watch it fail on the second start.
6. **Time the suite.** Measure your integration suite, find the single largest cost, and reduce
   it without removing any real collaborator.

---

# 30. ASSESSMENT

1. Why does `:memory:` fail in a server that opens a connection per request?
2. What are the two holes in rollback isolation, and which design decision closes the first one?
3. Why should tests run the real migrations instead of a test-only schema?
4. Give three reasons to start a test server on port 0 with `try/finally` and `thread.join()`.
5. What is the difference between a 400 and a 422 in this API, and why does a client care?
6. Why does `isinstance(minutes, int)` need an explicit `bool` exclusion for JSON input?
7. What does the restart test prove that a same-process persistence test cannot?
8. Why must a rejected request's effect on the database be asserted, not just its status code?
9. When is an in-process test client the right choice over a real socket client?
10. The suite took 4844 ms, then 718 ms. What changed, and what is the general lesson?

---

# 31. WHAT COMES NEXT

Day 17 — **Coverage that means something.**
Four days of tests now exist: units, contracts, integrations, properties, mutation checks.
Tomorrow measures them: line versus branch coverage, what a 100% report hides, how to read the
uncovered lines instead of celebrating the percentage, and where property-based tests fit into
a coverage report.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
integration tests exist for wiring: SQL, schema, commits, serialisation, status codes
one real collaborator per test; one seam per failure
:memory: is per connection — per-request connections need a file
run real migrations in test setup, never a parallel schema
fresh file per test when code opens its own connections
rollback only works when the code under test never commits
assert status, body and persisted effect, including after rejections
JSON is a type boundary: bool is an int, and "30" is not 30
a test server needs port 0, try/finally, and a joined thread
measure the suite: slow is usually one setting, not a redesign
```

## The Two Questions Before an Integration Test

1. Which seam does this cross that no cheaper test crosses?
2. What does the next developer see in the database if this test fails halfway?

## Checklist

- [ ] My tests never rely on `:memory:` across multiple connections.
- [ ] Test setup applies the real schema or real migrations.
- [ ] Every test database is fresh, rolled back, or truncated — never inherited.
- [ ] My code's commit ownership makes the chosen isolation strategy possible.
- [ ] The API tests use a real client on an ephemeral port.
- [ ] Servers shut down in `finally`, and the thread is joined.
- [ ] The test client bypasses the machine's proxy.
- [ ] Negative paths are tested, including the effect on stored data.
- [ ] JSON validation excludes booleans and non-integer numbers explicitly.
- [ ] The suite's runtime is measured and inside the feedback budget.
- [ ] `python lesson_16.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# REAL DATABASE. REAL SERVER. REAL CLIENT.

### Day 16 — Integration and API Testing

*Fakes proved the logic.
Only the real collaborators can prove the wiring.*

</div>
