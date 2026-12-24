<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 15 — TEST DOUBLES

### FAKES · MOCKS · INJECTION · MONKEYPATCHING

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-03_TESTING-06B6D4?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_15-16A34A?style=for-the-badge" />

<br>

**SAME BEHAVIOUR · SAME REFACTOR · ONE SUITE GOES RED**

*A double is a promise about what your test is allowed to know.
Choose the promise carefully.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Doubles Exist
3. The Five Words: Dummy, Stub, Spy, Fake, Mock
4. A Fake Is a Real Object
5. A Mock Is a Claim About Calls
6. Behaviour Versus Interaction
7. Dependency Injection Is the Enabler
8. Constructor Injection
9. Default Parameters as Seams
10. The Composition Root
11. Faking Time
12. Faking the Outside World: Outbox Thinking
13. The Behaviour Suite
14. The Interaction Suite
15. Over-Specification: The Real Cost
16. The Refactor, Measured
17. Reading the Failure Messages
18. When Interaction Tests Are Correct
19. Contract-Testing the Fake
20. When Fakes Drift
21. Stub or Fake?
22. Monkeypatching
23. Patch Where It Is Looked Up
24. The Cost of Patching
25. Mocking Third-Party Services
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

- Name the five kinds of test double and say what each one is for.
- Write a fake that is a real, tiny implementation — and prove it with a contract suite.
- Explain, with a measured example, why mock-heavy tests break during harmless refactors.
- Inject a dependency through a constructor or a default parameter without touching production
  behaviour.
- Monkeypatch a module-level gateway, and predict which call sites the patch will miss.
- Decide when an interaction test is the right tool and when it is a liability.

---

# 2. WHY DOUBLES EXIST

A unit test needs the rest of the world to go away. The database is slow, the clock is
uncooperative, the SMTP server sends real email, and the payment gateway charges real money.
A **test double** stands in for one of those collaborators.

That is the easy part. The hard part is what the double *claims*:

> Every double is a statement about what the test is allowed to know about the collaboration.

A fake says: *"the collaborator behaves like this — here is a small version of it."*
A mock says: *"the collaborator receives exactly these calls, in this order."*

The first statement is about behaviour, and behaviour survives refactoring. The second statement
is about implementation, and implementation is precisely what refactoring changes. Today
measures that difference instead of arguing about it.

---

# 3. THE FIVE WORDS: DUMMY, STUB, SPY, FAKE, MOCK

Gerard Meszaros' vocabulary, in the order you will actually use it:

| Double | What it is | Typical use |
|---|---|---|
| **Dummy** | an object passed in and never used | filling a constructor argument |
| **Stub** | returns a canned answer | `clock.today()` always returns 25 December |
| **Fake** | a small, working implementation | an in-memory repository with real state |
| **Spy** | records what happened so the test can look | an outbox that collects sent messages |
| **Mock** | a spy with expectations, verified against calls | `assert repo.calls == ["add", "all"]` |

The categories overlap in practice: today's `FakeClock` is a stub with a setter, `FakeNotifier`
is a spy with an outbox, and `MockRepository` is a fake with a call log. The words matter less
than the distinction underneath them:

**some doubles exist to provide behaviour, and some exist to verify interactions.**

---

# 4. A FAKE IS A REAL OBJECT

```python
class FakeRepository:
    def __init__(self, sessions=()):
        self.sessions = list(sessions)

    def add(self, session: Session) -> None:
        self.sessions.append(session)

    def all(self) -> list[Session]:
        return list(self.sessions)
```

Twelve lines, and it does everything the production repository does that the service cares
about: it stores, it returns everything in insertion order, and it hands back a copy.

Because it is a real object, you can:

- **arrange through it** — seed history by constructing it with sessions;
- **assert through it** — after the service runs, ask it what it holds;
- **test it** — the Day 13 contract suite applies to it unchanged;
- **reuse it** — every test in the suite shares one implementation instead of forty mock setups.

The return-a-copy line is not decoration. It is the same promise the SQL implementation makes,
and §19 shows what happens when a fake forgets it.

---

# 5. A MOCK IS A CLAIM ABOUT CALLS

```python
class MockRepository:
    def __init__(self, sessions=()):
        self.sessions = list(sessions)
        self.calls: list[str] = []

    def add(self, session: Session) -> None:
        self.calls.append("add")
        self.sessions.append(session)

    def all(self) -> list[Session]:
        self.calls.append("all")
        return list(self.sessions)
```

The state handling is identical to the fake. The difference is `self.calls`, and what the test
does with it:

```python
assert repo.calls == ["add", "all", "add", "all"]
```

That assertion is not a statement about study streaks. It is a statement about **how the
service chose to use the repository today**. If tomorrow's implementation gets the same answers
with fewer reads, the assertion fails — correctly, mechanically, and uselessly.

A mock therefore encodes a second specification, written in a language only the implementation
speaks. Keeping two specifications in sync is the entire maintenance cost of mock-heavy suites.

---

# 6. BEHAVIOUR VERSUS INTERACTION

| | Behaviour suite | Interaction suite |
|---|---|---|
| Double | fake (real state) | mock (recorded calls) |
| Asserts | returned values, stored state, outbox | call sequence, call counts, arguments |
| Knows | what the service promises | how the service is currently written |
| Survives caching | yes | no |
| Survives renaming a private method | yes | usually no |
| Catches a missing notification | yes | yes |
| Catches a redundant read | no | yes |

The last row is the honest argument for interaction tests, and §18 takes it seriously. The rest
of the table is why they should be the exception.

---

# 7. DEPENDENCY INJECTION IS THE ENABLER

None of this works if the service builds its own collaborators:

```python
class StudyService:
    def __init__(self):
        self.repo = SqliteRepository("prod.db")   # untestable without a real database
        self.clock = SystemClock()                 # untestable without waiting for midnight
```

**Dependency injection** just means the collaborators arrive from outside:

```python
class StudyService:
    def __init__(self, repo: Repository, clock: Clock, notifier: Notifier):
        self.repo = repo
        self.clock = clock
        self.notifier = notifier
```

Production passes the real ones. Tests pass fakes. The service does not know which world it is
in, and — this is the part people miss — **it must not know**. A constructor that branches on
`if testing:` has put the test suite into the production design.

---

# 8. CONSTRUCTOR INJECTION

Constructor injection is the default choice for required collaborators:

- the dependency is visible in the signature, so a reader can enumerate what the class touches;
- the object cannot exist in a half-configured state;
- the test setup is one line: `StudyService(FakeRepository(), FakeClock(day()), FakeNotifier())`.

The typing is what makes it safe. `Repository`, `Clock` and `Notifier` are `Protocol`s — the
service depends on three small interfaces, not on three modules. That is Day 11's dependency
inversion doing exactly the job it was for: this test suite is why you wanted it.

---

# 9. DEFAULT PARAMETERS AS SEAMS

For a function with one collaborator, a defaulted parameter is enough:

```python
def injectable_report(streak: int, send=send_email) -> str:
    if streak >= 3:
        send(f"streak: {streak}")
        return "notified"
    return "silent"
```

Production calls `injectable_report(3)` and gets the real gateway. The test calls
`injectable_report(3, send=sent.append)` and gets a list. No patching, no import strings, no
framework.

Two cautions:

1. The default is bound **once**, at definition time. That is fine for a function reference and
   wrong for anything mutable or anything that must be re-read per call.
2. A defaulted parameter is still part of the public signature. For a class with four
   collaborators, prefer the constructor and keep function signatures clean.

---

# 10. THE COMPOSITION ROOT

If everything is injected, someone has to build the real object graph. That someone is the
**composition root** — one place, usually `main()` or the app factory:

```python
def main() -> int:
    service = StudyService(
        repo=SqliteRepository(sqlite3.connect("study.db")),
        clock=SystemClock(),
        notifier=EmailNotifier(SMTP_SETTINGS),
    )
    ...
```

The rule: **construct at the edge, inject all the way down.** Business logic never calls a
constructor for a collaborator; the edge never contains business logic.

This is also where the Day 13 levels meet today's: the composition root is exactly the part a
unit test cannot check, and exactly the part one integration test should.

---

# 11. FAKING TIME

`date.today()` inside business logic is an untestable dependency wearing a harmless face. The
fix is a clock:

```python
class FakeClock:
    def __init__(self, today: date):
        self.current = today

    def today(self) -> date:
        return self.current

    def advance(self, days: int = 1) -> None:
        self.current += timedelta(days=days)
```

Now "yesterday plus today is a two-day streak" is a two-line test instead of a cron job:

```python
service, _, _, _ = make([Session(day(1), 25)])
assert service.log(30) == 2
```

Everything in the lab is dated relative to `day()`, a helper fixed at 25 December 2026. Not
because the real date matters, but because **a test that depends on today is a test that fails
on some future day** — usually a Sunday, usually in CI.

---

# 12. FAKING THE OUTSIDE WORLD: OUTBOX THINKING

The cleanest way to test "we sent a notification" is to make "sent" mean "it is in the outbox":

```python
class FakeNotifier:
    def __init__(self):
        self.outbox: list[str] = []

    def send(self, message: str) -> None:
        self.outbox.append(message)
```

The assertion reads like the requirement:

```python
assert notifier.outbox == ["3 day streak"]
```

Notice what this does **not** assert: how many times `send` was invoked internally, with which
positional or keyword arguments, or in what order relative to the repository write. It asserts
the user-visible effect. If the notifier later batches messages, or sends through a queue, this
test still means the same thing.

---

# 13. THE BEHAVIOUR SUITE

Six questions, each one a sentence from the requirements:

1. first session starts a streak → `log(30) == 1`
2. same day does not extend the streak → two logs, still `1`
3. a gap resets the streak → history two days old, `1`
4. yesterday plus today is two → `2`
5. day three notifies once → outbox is `["3 day streak"]`
6. before the goal nothing is sent → outbox empty

Every check builds its own world with `make()`, asserts on returned values and on fake state,
and never looks at a call list. This suite is the service's specification, executable.

Run it against V1: **6/6**. Run it against V2, the cached refactor: **6/6**. The refactor is
safe, and the suite can prove it — which is the entire point of having tests.

---

# 14. THE INTERACTION SUITE

Four checks over the same scenarios, but with mocks and expectations:

```python
def every_log_reads_the_history():
    service, repo, _ = make()
    service.log(30)
    service.log(45)
    assert repo.calls == ["add", "all", "add", "all"], repo.calls
```

```python
def one_read_per_write():
    ...
    reads = repo.calls.count("all")
    writes = repo.calls.count("add")
    assert reads == writes, f"{reads} reads for {writes} writes"
```

Against V1 these pass: **4/4**. They are not wrong about V1 — V1 really does read after every
write. The problem is that they have promoted an implementation detail into a requirement, and
nobody wrote that requirement down anywhere except inside the mock.

---

# 15. OVER-SPECIFICATION: THE REAL COST

An over-specified test fails when the code is still correct. That sentence deserves a second
reading, because it inverts the purpose of testing.

The costs, in order of appearance:

1. **Refactors become expensive.** A caching change, a batching change, a renamed private method
   — each one breaks tests that were supposed to protect you while you did exactly this.
2. **Failures stop meaning anything.** When red can mean "behaviour broke" *or* "implementation
   moved", every red test requires a debugging session before you know which.
3. **The suite starts lobbying against improvement.** "Don't add the cache, it'll break twelve
   tests" is a test suite making a design decision, and making it badly.
4. **New contributors learn the implementation, not the requirement.** Mocks are a tutorial in
   how the code happens to work today.

The behaviour suite has the opposite profile: when it goes red, something a user could observe
has changed. Red always means something.

---

# 16. THE REFACTOR, MEASURED

V2 caches the history: read once, then append to the cache. Same public method, same return
values, same stored sessions, same notifications.

```text
THE REFACTOR, MEASURED
  V1 reads the history after every write; V2 caches it. Behaviour is identical.

  suite            V1 (before)    V2 (after)
  behaviour                6/6           6/6
  interaction              4/4      2/4  RED
```

Two of four interaction checks fail. Not because caching is wrong — caching is a normal,
desirable optimisation — but because the checks had hard-coded the read pattern of the old
implementation.

This is the measurement to remember when someone says mocks are fine: **a suite that cannot
survive a behaviour-preserving refactor is not protecting the code. It is freezing it.**

---

# 17. READING THE FAILURE MESSAGES

```text
  what the interaction suite said about V2:
    every log reads the history: ['add', 'all', 'add']
    one read per write: 1 reads for 3 writes
```

Both messages are about `all`. Neither mentions a streak, a session, or a notification. The
lab asserts this explicitly: every interaction failure must be about reads, not behaviour.

That is how you diagnose an over-specified suite in real life: read five consecutive failure
messages and ask whether a user could care about any of them. If the answer is no, the tests
are describing the implementation.

---

# 18. WHEN INTERACTION TESTS ARE CORRECT

Interaction tests are not a sin. They are a specialist tool, correct in three situations:

1. **The interaction *is* the requirement.** "The audit log must be written before the charge
   is attempted" is a statement about call order. Test it with a spy, proudly.
2. **You are protecting against a side effect that must not happen.** "No email is sent when
   validation fails" is a legitimate `assert outbox == []`, and checking that the gateway was
   never invoked is the same statement.
3. **The collaborator's cost is the point.** A test asserting "one query per request, not N+1"
   is a performance contract, and it belongs next to the Day 28 query work — ideally as a count,
   not an exact call sequence.

The discipline is to make these tests **few and loud**: named after the requirement
(`test_audit_precedes_charge`), not after the method (`test_log_calls_all`). If you cannot name
the requirement, the interaction was not the requirement.

---

# 19. CONTRACT-TESTING THE FAKE

A fake is only trustworthy if it honours the same promises as the real implementation. So run
the promises against it — the Day 13 contract suite, unchanged:

```text
TRUSTING THE FAKE

  PASS  contract: starts empty
  PASS  contract: add then all
  PASS  contract: all returns a copy
```

`all returns a copy` is the one that matters most. A fake that hands out its internal list lets
a test mutate "stored" state without going through `add`, and now the test is exercising a world
no real repository allows. The service looks correct, the suite is green, and production behaves
differently.

Contract tests are what turn "a fake" into "**our** fake": one implementation, one set of
promises, shared by the real repository, the fake, and any future implementation. This is Day
11's Liskov substitution with a test runner attached.

---

# 20. WHEN FAKES DRIFT

The failure mode of fakes is not breakage; it is **drift**. The real repository gains a unique
constraint, a transaction boundary, a case-insensitive lookup — and the fake, twelve lines and
unchanged for six months, quietly stops representing it.

Three defences:

1. **Keep the fake small enough to read in one screen.** A fake with business logic is a second
   product that also needs tests.
2. **Run the same contract suite against both implementations in CI.** When the real one gains
   a promise, the fake fails until it gains it too.
3. **Keep a few integration tests against the real collaborator.** Day 16 is exactly this. The
   fake proves your logic; the integration test proves the fake still means something.

---

# 21. STUB OR FAKE?

A stub returns a canned answer: `today()` → 25 December, always. A fake computes from state:
`all()` → whatever was added.

| Choose | When |
|---|---|
| Stub | the collaborator's answer is an input you want to control (clock, exchange rate, feature flag) |
| Fake | the collaborator accumulates state the service reads back (repository, outbox, queue) |
| Spy | the effect leaving the system is what you assert (emails, audit entries) |
| Mock | the call pattern itself is the requirement (rare; see §18) |

The common mistake is stubbing a repository: `all()` returns a hardcoded list no matter what was
added. The service then "works" in the test even if it never writes, and the suite certifies a
system that cannot store anything.

---

# 22. MONKEYPATCHING

Old code does not inject. It calls a module-level function, and the usual answer is
`unittest.mock.patch`:

```python
SMTP_OUTBOX: list[str] = []

def send_email(message: str) -> None:
    """The real gateway. A test must never let this run."""
    SMTP_OUTBOX.append(message)

def legacy_report(streak: int) -> str:
    if streak >= 3:
        send_email(f"streak: {streak}")
        return "notified"
    return "silent"
```

```python
with patch(f"{__name__}.send_email") as mocked:
    assert legacy_report(3) == "notified"
    mocked.assert_called_once_with("streak: 3")
assert SMTP_OUTBOX == []     # the real gateway never ran
```

This works, and for legacy code it is often the only option that does not require a rewrite
first. Use it as scaffolding while you refactor toward injection, not as the destination.

---

# 23. PATCH WHERE IT IS LOOKED UP

`patch` replaces an attribute on a module object. It does **not** rewrite every reference that
already points at the old function. The lab makes this concrete:

```python
EMAIL_ALIAS = send_email        # another module did `from here import send_email`

def aliased_report(streak: int) -> str:
    if streak >= 3:
        EMAIL_ALIAS(f"streak: {streak}")
        return "notified"
    return "silent"
```

```python
with patch(f"{__name__}.send_email"):
    aliased_report(3)
assert SMTP_OUTBOX == ["streak: 3"]     # the email really went out
```

The patch succeeded. The context manager exited cleanly. And the real gateway ran, because
`aliased_report` looks up `EMAIL_ALIAS`, which still holds the original function object.

The rule is usually stated as *"patch where the name is looked up, not where it is defined"*.
The stronger version is today's: **a patch you cannot see is a patch you cannot trust** — the
test above only noticed the leak because the lab asserts on the outbox. In a real suite the leak
would be invisible, and the test would be lying by omission.

---

# 24. THE COST OF PATCHING

| Cost | Why |
|---|---|
| Fragile to renames | the target is a string; `ruff` and `mypy` cannot check it |
| Blind to aliases | rebinding one name leaves every other binding live |
| Order-dependent | forget the context manager and the patch leaks into other tests |
| Hides design problems | the harder the patch, the more the code needed injection |
| Test-only knowledge | the test must know which module the function lives in |

Compare with the injected version, which needs none of this:

```python
sent: list[str] = []
assert injectable_report(3, send=sent.append) == "notified"
assert sent == ["streak: 3"]
assert SMTP_OUTBOX == []
```

Three lines, no framework, and `mypy` will check the stub's signature.

---

# 25. MOCKING THIRD-PARTY SERVICES

For HTTP APIs, payment gateways and cloud SDKs, the same logic applies one level up:

1. **Wrap the third-party client in a small adapter you own** (`PaymentGateway`, `Mailer`). Your
   service depends on the adapter, not on the vendor's SDK.
2. **Fake the adapter** for unit tests. Twelve lines, real state, contract-tested.
3. **Test the adapter itself against recorded responses** (VCR-style cassettes) or a local stub
   server. That is an integration test, and it belongs at Day 16's level.
4. **Reserve vendor-mocking for the thinnest possible layer.** Every mocked vendor method is a
   claim about someone else's API that no test of yours can verify.

The pattern to avoid is patching `requests.post` deep inside your own service: now the test
knows your HTTP library, your URL construction, and your retry logic — three implementation
details that will all change before the requirement does.

---

# 26. THE LAB YOU RAN

`lesson_15.py` implements the streak service twice (V1 reads every time, V2 caches), fakes and
mocks for all three collaborators, a behaviour suite, an interaction suite, a contract suite
for the fake, and a three-part monkeypatch demonstration. Standard library only, including
`unittest.mock.patch` for the patching part — no pytest required.

```text
THE REFACTOR, MEASURED
  V1 reads the history after every write; V2 caches it. Behaviour is identical.

  suite            V1 (before)    V2 (after)
  behaviour                6/6           6/6
  interaction              4/4      2/4  RED

  what the interaction suite said about V2:
    every log reads the history: ['add', 'all', 'add']
    one read per write: 1 reads for 3 writes

TRUSTING THE FAKE

  PASS  contract: starts empty
  PASS  contract: add then all
  PASS  contract: all returns a copy

MONKEYPATCH, AND ITS LIMITS

  PASS  patch intercepts the direct call
  PASS  the same patch misses the alias
  PASS  injection needs no patch

7/7 design checks passed
Fakes survived the refactor. Mocks described the old implementation.
```

Two details worth noting about the lab itself:

- **The "patch misses the alias" check asserts the leak.** It passes only if the real outbox
  received the message. A demonstration of a hazard has to assert the hazard, or it proves
  nothing — this is the same discipline as Day 14's mutants.
- **`SMTP_OUTBOX.clear()` is called at the start of each check.** Shared module state is exactly
  what makes patched tests order-dependent, so the lab cleans it explicitly rather than relying
  on execution order.

No defects in the lab this time: the first run passed 7/7 and `ruff` was clean. After Days 12
to 14, the setup (fakes first, seeded generators, no real I/O) is finally doing its job.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Mocking every collaborator | suite freezes the implementation | fake state, assert behaviour |
| Asserting exact call sequences | red on every refactor | assert returned values and outbox |
| Stubbing a repository | service passes without ever storing | fake with real state |
| Fake handing out internal state | tests mutate the world | contract-test `all()` returns a copy |
| Patching `requests.post` in business logic | test knows three implementation details | adapter, then fake the adapter |
| Patching where it is defined | aliases bypass the patch silently | inject, or patch at the lookup site |
| `if testing:` in production code | test suite becomes a runtime dependency | inject at the composition root |
| Mock setup longer than the test | nobody can read the requirement | shared fake, one-line `make()` |
| Asserting on private methods | refactor-hostile by design | test the public contract only |
| Reusing mocks between tests | order-dependent state | fresh doubles per test |

---

# 28. CHEAT SHEET

```python
# fake: real state, twelve lines
class FakeRepository:
    def __init__(self, sessions=()): self.sessions = list(sessions)
    def add(self, session): self.sessions.append(session)
    def all(self): return list(self.sessions)

# inject at the constructor; build real objects only at the edge
service = StudyService(FakeRepository(), FakeClock(day()), FakeNotifier())

# assert behaviour, not calls
assert service.log(30) == 3
assert notifier.outbox == ["3 day streak"]

# function-level seam
def report(streak, send=send_email): ...
report(3, send=sent.append)

# legacy only: patch at the lookup site, inside a with block
with patch(f"{__name__}.send_email") as mocked:
    legacy_report(3)
    mocked.assert_called_once_with("streak: 3")
```

```text
fakes provide behaviour; mocks verify interactions
every mock expectation is a second specification
a suite that cannot survive a refactor is freezing the code, not guarding it
contract-test the fake against the real implementation
patch is scaffolding; injection is the destination
```

---

# 29. EXERCISES

1. **Classify your doubles.** List every double in your current suite and label it dummy, stub,
   fake, spy or mock. Note which ones verify calls and whether the requirement demanded it.
2. **Replace one mock with a fake.** Take a mocked repository, write a twelve-line fake, and
   rewrite the assertions as state and returned values. Delete the call assertions.
3. **Run the refactor test.** Add a cache or batch a write in a service, then run the suite.
   Count the failures that are about calls rather than behaviour.
4. **Contract-test the fake.** Reuse your Day 13 contract suite against your fake and the real
   implementation. Fix whatever the fake was getting wrong.
5. **Find the alias.** Search your codebase for `from x import y` of anything you patch. Patch
   the definition and demonstrate whether the call is intercepted.
6. **Remove one patch.** Convert a patched module-level call into a defaulted parameter and
   delete the patching code. Note what the test no longer needs to know.

---

# 30. ASSESSMENT

1. What is the difference between a stub and a fake, and which one must never be used for a
   repository?
2. Why did the behaviour suite survive the caching refactor while the interaction suite lost two
   checks?
3. Name the three situations where an interaction test is the correct tool.
4. Why must a fake's `all()` return a copy, and which suite enforces that?
5. What is a composition root, and why can unit tests not cover it?
6. `patch("module.send_email")` succeeded, but the real email was sent. Give the mechanism.
7. Why is patching considered scaffolding rather than a destination?
8. What are the three defences against a fake drifting away from the real implementation?
9. A test asserts `repo.calls == ["add", "all"]`. What second specification has just been
   created, and who has to maintain it?
10. Why should a third-party SDK be wrapped in an adapter before you fake anything?

---

# 31. WHAT COMES NEXT

Day 16 — **Integration and API testing.**
Today replaced collaborators with things you control. Tomorrow puts the real ones back — on
purpose: an isolated test database, migrations applied per test, transactions rolled back, and
HTTP endpoints tested through a real client. The fake proved your logic; now the real world gets
its say.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a double is a claim about what the test may know
fakes provide behaviour; mocks verify interactions
every mock expectation is a second specification to maintain
assert returned values, stored state and outbox contents
interaction tests are for interactions that ARE the requirement
inject at the constructor; build real objects at the composition root
a fake earns trust through the same contract suite as the real thing
patch where the name is looked up — aliases bypass the rest
patch is scaffolding for legacy code; injection is the destination
a suite that cannot survive a refactor is freezing the code
```

## The Two Questions Before Reaching for a Mock

1. Is the call pattern itself a written requirement, or just how the code works today?
2. Could a fake with real state answer this instead?

## Checklist

- [ ] I can name every kind of double in my suite.
- [ ] My repository double is a fake with real state, not a stub.
- [ ] My assertions are about behaviour, not call sequences.
- [ ] My interaction tests are named after requirements.
- [ ] My fake passes the same contract suite as the real repository.
- [ ] All collaborators are injected; construction happens at the edge.
- [ ] No production code contains `if testing:`.
- [ ] Every `patch` target is the lookup site, inside a `with` block.
- [ ] No test patches a third-party client inside business logic.
- [ ] `python lesson_15.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# FAKES SURVIVED. MOCKS DESCRIBED THE OLD CODE.

### Day 15 — Test Doubles

*Write doubles that let the code change.
That is what the tests were for.*

</div>
