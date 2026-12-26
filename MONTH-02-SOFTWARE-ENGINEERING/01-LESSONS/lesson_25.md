<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 25 — RELATIONAL DESIGN AND NORMALISATION

### KEYS · CONSTRAINTS · FUNCTIONAL DEPENDENCIES · 1NF → 3NF

<img src="https://img.shields.io/badge/SQL-SQLITE-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-05_SQL_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_25-16A34A?style=for-the-badge" />

<br>

**4 ROWS / 3 USERS · 3 ANOMALIES · 1 INCONSISTENCY · 17 CHECKS**

*A schema is a set of rules.
If the database cannot say no, nothing does.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why the Database Is the Last Line of Defence
3. Relations, Tuples, Attributes
4. Keys: Candidate, Primary, Surrogate, Natural
5. Foreign Keys and Referential Integrity
6. Constraints Are Documentation That Executes
7. Functional Dependencies
8. First Normal Form
9. Second Normal Form
10. Third Normal Form
11. BCNF, Briefly
12. The Wide Table, Measured
13. Redundancy
14. Inconsistency
15. The Insert Anomaly
16. The Delete Anomaly
17. Repeating Groups
18. The Normalised Schema
19. What Normalisation Buys, Measured
20. What It Costs
21. Denormalisation You Can Defend
22. Indexes Are Not Normalisation
23. Naming Conventions
24. Types and Constraints in SQLite
25. Migrations Are the Only Way to Change This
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

- Find the candidate keys of a table from its data and its rules, and justify the one you pick.
- Identify 1NF, 2NF and 3NF violations in a real table, using functional dependencies.
- Reproduce the insert, update and delete anomalies, and name which normal form removes each.
- Write a schema where the database itself refuses bad data, and prove each refusal.
- Defend a denormalisation with a measurement rather than a preference.

---

# 2. WHY THE DATABASE IS THE LAST LINE OF DEFENCE

Every layer above the database can be bypassed. Application validation is skipped by the admin
console, the import script, the migration, the person with `sqlite3` open at 2 a.m.

The database is the only layer **all writes must pass through**. That is why the schema — not the
ORM, not the service layer — is where invariants belong:

```text
application validation   → good error messages, fast feedback
database constraints     → the invariant actually holds
```

You need both, and in that order of trust.

---

# 3. RELATIONS, TUPLES, ATTRIBUTES

The vocabulary, mapped to the SQL you already write:

| Relational term | SQL | In this project |
|---|---|---|
| relation | table | `sessions` |
| tuple | row | one study session |
| attribute | column | `minutes` |
| degree | number of columns | 6 |
| cardinality | number of rows | 4 |

The relational model's contribution is not tables; it is that a relation is a **set of tuples with
no order and no duplicate rows**, which is precisely what forces you to stop encoding meaning in
position and start encoding it in values.

---

# 4. KEYS: CANDIDATE, PRIMARY, SURROGATE, NATURAL

| Term | Means | Example |
|---|---|---|
| superkey | any set of columns that uniquely identifies a row | `{email, course, day}` |
| candidate key | a minimal superkey | `{email, course, day}` |
| primary key | the candidate key you chose | `sessions.id` |
| natural key | a key made of real data | `email` |
| surrogate key | a meaningless integer | `id` |

How to choose, in practice:

1. Enumerate candidate keys from the rules, not from the current data.
2. Prefer a **surrogate primary key** plus a **unique constraint on the natural key**.
3. Never let a natural key be mutable — an email changes, an id does not.

```sql
CREATE TABLE users (
    id    INTEGER PRIMARY KEY,   -- surrogate: stable, joinable, small
    email TEXT NOT NULL UNIQUE,  -- natural: the real-world identity
    name  TEXT NOT NULL
);
```

That pair — surrogate primary key, unique natural key — is almost always the right answer, and it
is what the normalised schema in today's lab uses.

---

# 5. FOREIGN KEYS AND REFERENTIAL INTEGRITY

```sql
user_id INTEGER NOT NULL REFERENCES users(id)
```

Four things this one line buys, all enforced by the engine:

- a session cannot reference a user that does not exist;
- deleting a referenced user is refused (or cascades, if you said so);
- joins are known to be meaningful, so the query planner can trust the relationship;
- an ER diagram can be generated from the schema instead of maintained by hand.

The measured refusal:

```text
  a session for user 99            rejected: FOREIGN KEY constraint failed
```

**The SQLite caveat you must not miss:** foreign keys are off by default. `PRAGMA foreign_keys = ON;`
per connection, or half of today's lesson silently does nothing. Every tutorial that "demonstrates"
FKs without that pragma is demonstrating nothing.

---

# 6. CONSTRAINTS ARE DOCUMENTATION THAT EXECUTES

| Constraint | Says | Enforced |
|---|---|---|
| `NOT NULL` | this attribute is mandatory | by the engine |
| `UNIQUE` | this is a candidate key | by the engine |
| `CHECK (minutes > 0)` | this is the valid domain | by the engine |
| `REFERENCES` | this value must exist over there | by the engine (with the pragma) |
| `PRIMARY KEY` | this row's identity | by the engine, and it is the clustered index |

Compare with a comment:

```sql
minutes INTEGER,  -- must be positive
```

The comment is a wish. Measured:

```text
  minutes = 0                      rejected: CHECK constraint failed: minutes > 0
  a duplicate email                rejected: UNIQUE constraint failed: users.email
```

Every constraint you write is a bug you will never debug.

---

# 7. FUNCTIONAL DEPENDENCIES

`X → Y` means: if two rows agree on `X`, they must agree on `Y`.

In the wide table, the intended dependencies are:

```text
session_id        → user_email, course_title, minutes, tags
user_email        → user_name, user_city          (a user has one name and one city)
course_title      → (its own attributes)
```

The data violates the second one:

```text
  email → name violations          1
```

The lab measures this generically:

```python
def fd_violations(conn, table, determinant, dependent):
    query = f"""
        SELECT COUNT(*) FROM (
            SELECT {determinant} FROM {table}
            WHERE {determinant} IS NOT NULL
            GROUP BY {determinant}
            HAVING COUNT(DISTINCT {dependent}) > 1
        )
    """
```

This is the single most useful normalisation tool in practice, because **you can run it against
production data** and find dependencies the schema did not intend. It is Day 13's contract test
argument, applied to a schema.

---

# 8. FIRST NORMAL FORM

> Every attribute holds a single atomic value; no repeating groups; no ordered lists in a column.

```text
tags = 'python,sql'
```

Violations, measured:

```text
  LIKE '%sql%' matches             3  (tags literally 'sql': 2)
```

Three problems, all demonstrated by that one line:

1. **You cannot query reliably.** `LIKE '%sql%'` also matches `nosql`, so the answer is 3 when the
   truth is 2 — a wrong answer that looks plausible, which is the worst kind.
2. **You cannot index it.** A `LIKE '%…%'` predicate cannot use an index; the query degrades to a
   full scan as the table grows.
3. **You cannot constrain it.** There is no way to say "tags come from a known set" while the
   column is free text.

The 1NF fix is a junction table (`session_tags`), which turns a string into a relationship.

---

# 9. SECOND NORMAL FORM

> In 1NF, and every non-key attribute depends on the **whole** primary key, not part of it.

2NF only applies when the key is composite. In the wide table it is not, so the wide table is
technically 2NF — and that is the trap: **normal forms are about the key you chose**, so a
surrogate `session_id` can hide partial dependencies that a composite key would expose.

Look at `{user_email, course_title}` as the natural key:

```text
user_email, course_title → minutes        (depends on both: fine)
user_email               → user_name      (depends on part of the key: 2NF violation)
course_title             → (nothing here) (would be a course attribute)
```

`user_name` and `user_city` depend only on `user_email` — part of the key. That is the 2NF
violation, and it is why the fix is a separate `users` table.

---

# 10. THIRD NORMAL FORM

> In 2NF, and no non-key attribute depends on another non-key attribute.

```text
session_id → user_email → user_city
```

`user_city` depends on `user_email`, which is not a key of `sessions`. That is a transitive
dependency, and the anomaly it causes is the update anomaly:

```text
  users with two names             1
```

One email, two names — because the name was copied into two rows and someone updated one of them.
In the normalised schema:

```text
  renaming a user updated          1 row, visible in 2 joined sessions
```

One write, everywhere consistent. That is 3NF in one measurement.

---

# 11. BCNF, BRIEFLY

> Every determinant is a candidate key.

BCNF is stricter than 3NF and only differs when a table has **overlapping candidate keys**. The
classic example: `{student, subject} → teacher` and `{teacher} → subject`, where `teacher` is a
determinant that is not a candidate key.

For application schemas, reaching 3NF with good keys and constraints is enough; BCNF matters when
you are designing a schema for storage or an exam. If you can state every functional dependency
and every determinant is a key, you are in BCNF and can stop thinking about it.

---

# 12. THE WIDE TABLE, MEASURED

```text
THE WIDE TABLE

  rows / distinct users            4 / 3
  users with two names             1
  LIKE '%sql%' matches             3  (tags literally 'sql': 2)
  email → name violations          1
  adding a course with no session  rows 4 → 5, phantom rows 1
  deleting zoe's last session      distinct users now 2
```

Six numbers, six different problems:

| Measurement | Problem |
|---|---|
| 4 rows, 3 users | redundancy: user data copied per session |
| 1 user with two names | inconsistency, already present |
| 3 vs 2 tag matches | a repeating group that cannot be queried |
| 1 FD violation | the schema does not match the domain |
| 1 phantom row | an entity that cannot exist on its own |
| 2 users after a delete | a deletion that destroys unrelated data |

This is what "the schema drifted" looks like from the inside: no single symptom, just a database
quietly telling you six different lies.

---

# 13. REDUNDANCY

`user_name`, `user_city` and `user_email` appear once per session, so a user who studies forty
times owns forty copies of their own name.

Costs, in order of severity:

1. **Update anomaly** — a rename must touch every copy, transactionally, forever.
2. **Storage** — obvious but the least important.
3. **Query ambiguity** — `SELECT DISTINCT user_name` may return two answers for one person, so
   reports disagree with each other.
4. **Trust** — once two copies exist, no reader knows which is authoritative.

The fix is not "be careful". It is: **one fact, one place** (Day 19's documentation rule, applied
to data).

---

# 14. INCONSISTENCY

```text
  sam@x, Sam, ...
  sam@x, S. Ahmed, ...
```

The database accepted it because nothing in the schema says a user has one name. Note what the
application layer did *not* prevent — and this inconsistency arrived through a normal write, not
through corruption.

In the normalised schema the same situation is impossible for two independent reasons:

- `email` is `UNIQUE`, so a second row for sam@x is refused;
- `name` lives in exactly one row, so there is nothing to disagree with.

Two independent guarantees for one invariant is the right amount: a unique constraint stops the
duplicate, and the join stops the divergence.

---

# 15. THE INSERT ANOMALY

You cannot store a course that has no sessions, because the row needs a `user_email` and a
`session_id`. The workarounds are all bad:

```sql
INSERT INTO everything (course_title) VALUES ('rust-basics');
```

```text
  adding a course with no session  rows 4 → 5, phantom rows 1
```

Now the table contains a row that is not a session, with a real `session_id` and no user. Every
later `COUNT(*)` and every average is now subtly wrong, and nothing in the schema objects.

The 3NF version:

```text
  a course with no sessions: accepted
```

Because `courses` is its own table. **An entity that exists before its relationships is the
clearest sign that it deserved its own relation.**

---

# 16. THE DELETE ANOMALY

```text
  deleting zoe's last session      distinct users now 2
```

Deleting a session destroyed a user. The user's identity was stored *inside* the session, so
removing the last session removed the only record of the person.

This is the most dangerous of the three anomalies, because it is destructive and silent: the
delete succeeds, the row count looks plausible, and the data loss is discovered next month.

In the normalised schema, `DELETE FROM sessions WHERE user_id = 2` leaves the user, because a user
is not part of a session — only referenced by one.

---

# 17. REPEATING GROUPS

`tags TEXT` is a list pretending to be a value. The three legal workarounds all fail:

| Workaround | Fails because |
|---|---|
| `LIKE '%sql%'` | substring collisions (`nosql`) and no index |
| `tags` columns `tag1..tag5` | a sixth tag, or a schema migration per tag |
| JSON array in a TEXT column | no constraint, no index (unless the engine supports it), no join |

The junction table is the only shape that gives you all four properties you want: **exact matching,
indexing, referential integrity, and a real constraint** (the composite primary key says "this
session has this tag once").

```sql
CREATE TABLE session_tags (
    session_id INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    tag_id     INTEGER NOT NULL REFERENCES tags(id),
    PRIMARY KEY (session_id, tag_id)
);
```

```text
  sessions tagged exactly 'sql'    2
  deleting a session cascaded      2 → 0 tag links
```

---

# 18. THE NORMALISED SCHEMA

```sql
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

CREATE TABLE tags     (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE session_tags (
    session_id INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    tag_id     INTEGER NOT NULL REFERENCES tags(id),
    PRIMARY KEY (session_id, tag_id)
);
```

Read it as a set of sentences the database will enforce:

- a user has one email and one name;
- a course has one title;
- a session belongs to a real user and a real course, on a real day, with positive minutes;
- a user cannot log the same course twice on the same day;
- a tag has one name, and a session can carry each tag once;
- deleting a session removes its tag links, and nothing else.

That `UNIQUE (user_id, course_id, day)` is not decoration — it encodes a **business rule** that the
wide table could not express at all, and it is the constraint that will catch a double-submit bug
before a user ever sees it.

---

# 19. WHAT NORMALISATION BUYS, MEASURED

| Question | Wide | Normalised |
|---|---|---|
| sessions tagged `sql` | 3 (wrong) | 2 (right) |
| rename a user | update N rows, hope | update 1 row |
| a course with no sessions | needs a phantom row | a plain insert |
| delete a user's last session | the user disappears | the user stays |
| invalid minutes | accepted | rejected |
| duplicate email | accepted | rejected |
| orphan session | accepted | rejected |
| non-key dependency | 1 violation | 0 |

The last row is the summary: `id → minutes` has no violations, because in `sessions` every
non-key attribute depends on the key and nothing else.

---

# 20. WHAT IT COSTS

Honesty about the trade:

- **more joins**, so read queries get longer and can get slower;
- **more tables**, so a newcomer needs the diagram before the first query;
- **more inserts**, so one logical action becomes three statements in one transaction;
- **constraint errors in the application**, which is the point but must be handled.

For an application like this one, all four costs are trivially worth it. For an analytics
warehouse loading a billion rows, the calculation is different — which is what denormalisation is
for.

---

# 21. DENORMALISATION YOU CAN DEFEND

Denormalisation is a **measured decision**, never a preference. The three defensible forms:

1. **A cached aggregate** (`user_stats.total_minutes`) with a trigger or a job that maintains it,
   because the join-and-sum is on a hot path.
2. **A materialised view** for a report, refreshed on a schedule.
3. **A deliberately duplicated immutable value** (the price at the time of purchase, the name on
   an old invoice) — this is not redundancy, it is history, and it must be documented as such.

What you must include when you denormalise:

- the measurement that justifies it (query time, row counts);
- the mechanism that keeps it correct (trigger, job, transaction);
- a test that catches divergence (Day 13's contract test, aimed at a cache).

The lab's wide table is what denormalisation looks like when it has none of those three, which is
how every project ends up there: one convenient column at a time.

---

# 22. INDEXES ARE NOT NORMALISATION

A frequent confusion: "we indexed it, so it is fine".

An index makes a predicate fast. It does not:

- prevent the same fact being stored twice;
- make `LIKE '%sql%'` correct;
- stop a user existing in two rows with different names;
- enforce `minutes > 0`.

Normalisation is about **which facts live where**; indexing is about **how fast you can find them**.
Doing the second without the first gives you a fast way to read inconsistent data — which is what
Day 28 will optimise, on top of a schema from today.

---

# 23. NAMING CONVENTIONS

Pick once, write it down, apply it everywhere:

| Thing | Convention | Example |
|---|---|---|
| tables | plural, snake_case | `sessions`, `session_tags` |
| columns | singular, snake_case | `user_id`, `created_at` |
| primary key | `id` per table | `users.id` |
| foreign key | `<table>_id` | `user_id` |
| junction table | both names, alphabetical | `session_tags` |
| booleans | `is_` / `has_` | `is_archived` |
| timestamps | `_at`, stored UTC | `created_at` |

Two rules behind the conventions: a join should be readable without the schema open
(`JOIN users u ON u.id = s.user_id`), and a timestamp without a timezone is a bug waiting for a
daylight-saving boundary.

---

# 24. TYPES AND CONSTRAINTS IN SQLITE

SQLite is dynamically typed, which changes the argument but not the conclusion:

| Type | Use | Note |
|---|---|---|
| `INTEGER` | ids, counts, minutes | `INTEGER PRIMARY KEY` is the rowid alias |
| `TEXT` | names, emails, ISO dates | store dates as `YYYY-MM-DD`, UTC for timestamps |
| `REAL` | measurements | never money |
| `BLOB` | bytes | rarely what you want |
| `NUMERIC` | money, if you must | or store integer cents — better |

SQLite will happily store `'abc'` in an `INTEGER` column unless you add `STRICT` (3.37+) or a
`CHECK`. The transferable rule: **choose the type that makes wrong data impossible, then add the
constraint that catches what the type allows.**

Money is the canonical example: `REAL` loses cents, so store integer cents or `NUMERIC`.

---

# 25. MIGRATIONS ARE THE ONLY WAY TO CHANGE THIS

A schema this careful will still change, and the change is where damage happens:

- `ALTER TABLE ... ADD COLUMN NOT NULL` needs a default, or the migration fails on existing rows;
- renaming a column silently breaks every query the ORM generated last week;
- dropping a column in SQLite means rebuilding the table;
- adding a `UNIQUE` constraint fails on data that already violates it — so you must dedupe first.

That is Day 29's subject, and today's contribution to it: **design the schema so that constraint
violations are found now, while the data is small and you still remember what it means.**

---

# 26. THE LAB YOU RAN

`lesson_25.py` builds the same project twice in SQLite: one wide table, one normalised schema. It
measures the anomalies, then measures what the constraints refuse.

```text
THE WIDE TABLE
  rows / distinct users            4 / 3
  users with two names             1
  LIKE '%sql%' matches             3  (tags literally 'sql': 2)
  email → name violations          1
  adding a course with no session  rows 4 → 5, phantom rows 1
  deleting zoe's last session      distinct users now 2

THE NORMALISED SCHEMA
  row counts                       {'users': 3, 'courses': 4, 'sessions': 4, 'tags': 4, 'session_tags': 6}
  sessions tagged exactly 'sql'    2
  renaming a user updated          1 row, visible in 2 joined sessions
  a session for user 99            rejected: FOREIGN KEY constraint failed
  minutes = 0                      rejected: CHECK constraint failed: minutes > 0
  a duplicate email                rejected: UNIQUE constraint failed: users.email
  deleting a session cascaded      2 → 0 tag links
  id → minutes violations          0

  states the wide table could not represent:
    a course with no sessions: accepted
    a user with no sessions: accepted

17/17 design checks passed
```

The suite passed on the first run, which is worth noting rather than celebrating: the *design*
changed twice before it ran.

**Two fixture decisions that made the difference:**

1. **The tag row had to be `nosql,go`, not `nosql,sql`.** My first data set gave Amir both tags, so
   `LIKE '%sql%'` counted 3 while the truth was also 3 — the substring bug existed but was
   invisible in the count. Making the row carry a tag that *contains* `sql` without being `sql` is
   what turns the demonstration into a measurement. A fixture that accidentally satisfies the
   assertion silently disables the test; this is Day 19's lesson in a table.
2. **The inconsistency had to be pre-seeded.** No amount of schema design stops the wide table from
   accepting `Sam` and `S. Ahmed` for one email, so the anomaly had to exist in the data for the
   measurement to mean anything — and the normalised version then proves it is *impossible*, not
   merely improbable.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| one wide table per feature | all three anomalies, forever | separate entities into relations |
| CSV/JSON in a column | unqueryable, unindexable, unconstrained | junction table |
| mutable natural primary key | cascade of broken references | surrogate `id` + `UNIQUE` natural key |
| no foreign keys | orphan rows nobody notices | `REFERENCES` + `PRAGMA foreign_keys = ON` |
| `PRAGMA` forgotten | your FK demo does nothing | set it per connection, and test it |
| validation only in the service layer | bypassed by scripts and consoles | constraints in the schema |
| comments instead of constraints | the comment is a wish | `CHECK`, `NOT NULL`, `UNIQUE` |
| `REAL` for money | rounding loss in reports | integer cents |
| "we'll normalise later" | the data doubles before later | normalise before the first feature |
| denormalising with no measurement | permanent inconsistency for a guess | measure, then document the mechanism |
| timestamp without timezone | a bug that appears twice a year | store UTC, name it `_at` |

---

# 28. CHEAT SHEET

```sql
PRAGMA foreign_keys = ON;              -- per connection, or FKs do nothing

CREATE TABLE users (
    id    INTEGER PRIMARY KEY,         -- surrogate
    email TEXT NOT NULL UNIQUE,        -- natural key
    name  TEXT NOT NULL,
    city  TEXT NOT NULL
);

CREATE TABLE sessions (
    id        INTEGER PRIMARY KEY,
    user_id   INTEGER NOT NULL REFERENCES users(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    day       TEXT    NOT NULL,
    minutes   INTEGER NOT NULL CHECK (minutes > 0),
    UNIQUE (user_id, course_id, day)   -- a business rule, enforced
);

CREATE TABLE session_tags (           -- 1NF fix: a list becomes a relation
    session_id INTEGER NOT NULL REFERENCES sessions(id) ON DELETE CASCADE,
    tag_id     INTEGER NOT NULL REFERENCES tags(id),
    PRIMARY KEY (session_id, tag_id)
);
```

```text
1NF  atomic values, no repeating groups
2NF  no non-key attribute depends on part of a composite key
3NF  no non-key attribute depends on another non-key attribute
BCNF every determinant is a candidate key

ask of every table: what is the key, what depends on it, and can the engine refuse a lie?
```

---

# 29. EXERCISES

1. **Find your widest table.** In a project of yours, find the table with the most repeated text
   columns. Write down which normal form it breaks and why.
2. **Run the FD check.** Apply `fd_violations` to three (determinant, dependent) pairs in real data.
   Any violation is either a bug or a misunderstood domain — decide which.
3. **Reproduce the three anomalies.** On a copy of your database, insert a parent that has no
   children, delete a child that takes a parent with it, and rename an entity in one place only.
4. **Add the constraints you skipped.** For one table, add `NOT NULL`, `CHECK`, `UNIQUE` and a
   foreign key. Fix the rows that fail — that is your real data quality report.
5. **Justify a denormalisation.** Find a slow read path and either materialise it or prove the join
   is fast enough. Write the measurement either way.
6. **Design the migration you would need.** Write the `ALTER TABLE` statements to move one column
   into a new table, including the backfill order and what happens on a partial failure.

---

# 30. ASSESSMENT

1. What are the candidate keys of the wide table, and which did you choose as primary?
2. Why is `user_city` a 3NF violation, and what anomaly does it cause?
3. Why does a surrogate key hide 2NF violations, and how do you check anyway?
4. Why is `LIKE '%sql%'` both wrong and slow?
5. What exactly does `PRAGMA foreign_keys = ON` change, and what happens without it?
6. Which anomaly is the most dangerous, and why is it silent?
7. What three things must accompany a denormalisation?
8. Why is indexing not a substitute for normalisation?
9. Why prefer integer cents over `REAL` for money?
10. How would you find out whether production data satisfies an intended functional dependency?

---

# 31. WHAT COMES NEXT

Day 26 — **Advanced SQL: CTEs and window functions.**
The schema is now honest. Tomorrow asks it real questions: streaks across days, rolling averages,
rankings within groups — the queries that turn a correct schema into actual product features, and
the ones an ORM cannot express.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
the database is the last layer every write passes through
one fact, one place — everything else is an anomaly waiting
surrogate primary key, unique natural key
`PRAGMA foreign_keys = ON` or your foreign keys are decoration
constraints are documentation that executes
1NF: no lists in a column; 2NF: no partial dependency; 3NF: no transitive one
an entity that exists before its relationships needs its own table
normalise first; denormalise only with a measurement and a mechanism
indexes change speed, not truth
a timestamp without a timezone is a bug with a schedule
```

## The Two Questions Before Writing a Table

1. What is the key, and what functionally depends on it?
2. Which lie would this schema silently accept, and what constraint stops it?

## Checklist

- [ ] Every table has a primary key, and a surrogate one where the natural key can change.
- [ ] Natural keys carry `UNIQUE`.
- [ ] Every relationship has a foreign key, and the pragma is on.
- [ ] Domains are enforced with `CHECK`, not comments.
- [ ] No column stores a list, a CSV or a JSON blob that needs querying.
- [ ] Composite keys encode real business rules (e.g. one session per course per day).
- [ ] No non-key attribute depends on another non-key attribute.
- [ ] Any denormalisation has a measurement, a mechanism and a test.
- [ ] Dates are ISO text or integers, UTC, named `_at`.
- [ ] Money is integer cents or `NUMERIC`.
- [ ] `python lesson_25.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# IF THE DATABASE CANNOT SAY NO, NOTHING DOES.

### Day 25 — Relational Design and Normalisation

*One fact, one place.
Everything else is an anomaly with a start date.*

</div>
