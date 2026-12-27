<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 29 — MIGRATIONS

### VERSIONS · CHECKSUMS · ORDERING · BACKFILLS · REBUILDS

<img src="https://img.shields.io/badge/SQL-MIGRATIONS-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-05_SQL_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_29-16A34A?style=for-the-badge" />

<br>

**5 MIGRATIONS · 6 REFUSALS · 3 BATCHES · 21 CHECKS**

*A migration is a commit.
Write it once, then write another.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Migrations Exist
3. The Three Rules
4. `schema_migrations`
5. Checksums: Why Editing Is Forbidden
6. Ordering and Gaps
7. One Transaction Per Migration
8. Failure Modes, Measured
9. Rolling Back
10. Expand and Contract
11. Adding a `NOT NULL` Column
12. Backfills in Batches
13. Why One Big `UPDATE` Is a Bad Migration
14. What SQLite's `ALTER TABLE` Cannot Do
15. The Rebuild Dance
16. Constraints Can Fail on Existing Data
17. Dedupe Before You Constrain
18. Indexes and Triggers Die in a Rebuild
19. Migrations and Deploys
20. Migrations and Code
21. Testing a Migration
22. Locking and Timing
23. Schema Migrations Versus Data Migrations
24. Backups
25. Naming and Numbering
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

- Build a migration runner that records versions and refuses to run twice.
- Explain why an applied migration must never be edited, and enforce it with a checksum.
- Apply each migration in its own transaction, and prove a failure leaves nothing behind.
- Write a destructive change as expand → backfill → contract, in three releases.
- Backfill in batches, and say why one `UPDATE` over a million rows is a bad migration.
- Rebuild a SQLite table to add a constraint, and recreate the indexes you dropped with it.

---

# 2. WHY MIGRATIONS EXIST

The schema will change, and the change is where data dies. Three forces guarantee it:

- **the product moves** — a column is needed, another becomes obsolete;
- **the constraints were wrong** — a `CHECK` that a real row violates;
- **the scale changed** — a table that was 200 rows now has 2 million, so an in-place update is a
  lock for twenty minutes.

A migration system exists to make those changes **repeatable, ordered, recorded and reversible**.
Without one, the schema becomes whatever the last developer typed into a console, and the next
environment is a guess.

---

# 3. THE THREE RULES

```text
1. every change is a numbered, committed file — never a console command
2. an applied migration is immutable — you write a new one instead
3. a migration runs inside one transaction — all of it, or none of it
```

Everything else in this lesson is a consequence. Note rule 2 in particular: it is not style, it is
what makes the history reproducible. If migrations can be edited, then "the schema of production" is
not derivable from the repository.

---

# 4. `schema_migrations`

```sql
CREATE TABLE schema_migrations (
    version    INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    checksum   TEXT NOT NULL,
    applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

```text
  applied: [1, 2, 3, 4, 5]
  second run: nothing to do
```

Four columns, four jobs: what ran, what it was called, what it contained, and when. The `version`
primary key makes double-application impossible even if two processes race — the second insert
fails, which is exactly the behaviour you want (Day 27's uniqueness discipline, applied to
migration bookkeeping).

`applied_at` is not decoration: it is how you correlate a production incident with the change that
caused it.

---

# 5. CHECKSUMS: WHY EDITING IS FORBIDDEN

```text
  migration 003 was edited after it was applied (recorded 2c900ad0ade0, now b5987530d1d9);
  write a new migration instead
```

```text
  users columns unchanged: ['id', 'email', 'name', 'city']
```

The checksum is of the migration's code, and it is compared on every run. Three things this buys:

1. **environment drift becomes detectable** — if staging's 003 differs from `main`'s 003, you find
   out at deploy time, not when a query fails a month later;
2. **a wandering colleague is caught** — the classic "I just fixed a typo in 003 on the server";
3. **the history stays reproducible** — replaying 001..005 on an empty database gives the schema you
   actually have.

The refusal is also correctly inert: nothing was applied, no column appeared. A guard that half-runs
is worse than no guard.

---

# 6. ORDERING AND GAPS

```text
  migration 003 cannot run before 002
  applied: [1]
```

Two failure modes this prevents:

- **a gap** — 003 depends on a table that 002 creates;
- **silent reordering** — someone merges a branch that renumbers a pending migration.

The rule: **versions are a total order, and the runner enforces it.** In a team, the practical
consequence is that two people adding migrations on the same day must renumber before merging, and
the runner refuses if they do not.

Note what the guard does *not* do: it does not stop you from writing a migration that depends on
data inserted by another migration. That is a design smell — §23 — not something a runner can catch.

---

# 7. ONE TRANSACTION PER MIGRATION

```python
connection.execute("BEGIN")
summary = migration.up(connection)
connection.execute("INSERT INTO schema_migrations ...")
connection.execute("COMMIT")
```

The bookkeeping row and the schema change are in the **same** transaction. That single decision
prevents the worst class of migration bug:

| Without | With |
|---|---|
| schema changed, record lost → re-runs and fails | impossible |
| record written, schema change failed → "applied" but absent | impossible |
| half a migration applied | impossible |

SQLite makes this easy because DDL is transactional. Some engines are not so kind (MySQL's DDL
autocommits), which is why the discipline matters more there — and why "one migration, one change"
is the portable rule.

---

# 8. FAILURE MODES, MEASURED

```text
  migration 006 failed: no such table: missing_table
  half_done table exists: False
  applied: [1, 2, 3, 4, 5]
```

The failing migration had already executed `CREATE TABLE half_done`. After the rollback the table is
gone and nothing is recorded — the database looks exactly as it did before the attempt.

Six refusals were measured today, and they are the six ways a migration system earns its keep:

| Attempt | Result |
|---|---|
| run twice | nothing to do |
| run an edited migration | refused, version named |
| run out of order | refused, gap named |
| run a broken migration | rolled back, nothing left |
| add a `CHECK` that existing rows violate | refused, rows intact |
| rebuild without recreating the index | (would have silently dropped it — §18) |

---

# 9. ROLLING BACK

```text
  005 reverted: users rebuilt without the CHECK
  applied: [1, 2, 3, 4]
  the CHECK is gone again: False
```

The `down` step is honest here, and it is also more work than most teams write. Three positions,
all defensible:

1. **always write `down`** — required when you practise reverts in production, and for local
   development speed;
2. **write `down` only for reversible changes** — a dropped column's data is not recoverable, so a
   `down` that recreates an empty column is a lie;
3. **forward-only** — every fix is a new migration (the "no rollback" policy); common in teams that
   deploy often, because the rollback is a new deploy.

What matters is that the policy is **stated in the README**, so nobody discovers it during an
incident. This lab writes `down` for every migration, and notes in §16 that the data — not the
schema — is the part a rollback cannot restore.

---

# 10. EXPAND AND CONTRACT

For a destructive or reshaping change, the safe sequence spans **three releases**:

```text
release 1  EXPAND    add the new column, nullable; write to both old and new
release 2  BACKFILL  fill the new column in batches; switch reads to the new one
release 3  CONTRACT  make it NOT NULL; drop the old column and the dual write
```

Why three: at every moment, **old code must work against the new schema and new code against the old
one** — because during a deploy, both are running. A migration that renames a column in one step
breaks the old code still finishing its requests.

The rule in one sentence: **a single deploy may never break the previous version's code.** Everything
in this section follows from it.

---

# 11. ADDING A `NOT NULL` COLUMN

```sql
ALTER TABLE users ADD COLUMN city TEXT NOT NULL;              -- fails on a non-empty table
ALTER TABLE users ADD COLUMN city TEXT NOT NULL DEFAULT '';   -- works, but writes a value you did not choose
ALTER TABLE users ADD COLUMN city TEXT;                       -- the honest version
```

The third form, then backfill, then constrain, is the safe sequence:

```text
001 add city TEXT                       (nullable)
002 backfill city in batches
003 rebuild with city TEXT NOT NULL     (a new migration, once no NULLs remain)
```

The middle step is the one people skip, and it is the one that keeps the constraint true rather than
merely declared.

---

# 12. BACKFILLS IN BATCHES

```python
while True:
    cursor = conn.execute(
        "UPDATE users SET city = 'unknown' WHERE city IS NULL "
        "AND id IN (SELECT id FROM users WHERE city IS NULL LIMIT 100)"
    )
    if cursor.rowcount == 0:
        break
```

```text
  004 backfill city: backfilled in 3 batch(es)   (250 rows)
  rows still NULL: 0
```

Three properties of a batched backfill:

1. **each batch is its own transaction**, so the lock is released between batches;
2. **it is resumable** — a crash leaves the rest to the next run, and the `WHERE city IS NULL`
   ensures it re-runs cleanly;
3. **it is observable** — the batch count is a progress metric (`3 of 3`).

The `LIMIT` is the batch size, chosen so one batch's lock is short (a few hundred rows locally, a few
thousand in production). The loop terminates on `rowcount == 0`, not on a row count you computed
earlier, because the table may have changed.

Note the honest detail from the lab: on the empty database the backfill reported **0 batches**,
because there was nothing to fill. A backfill that must report "at least one batch" would have been
asserted against an empty table and passed for the wrong reason — Day 19's fixture lesson again.

---

# 13. WHY ONE BIG `UPDATE` IS A BAD MIGRATION

```sql
UPDATE sessions SET duration_seconds = minutes * 60;     -- 2,000,000 rows, one transaction
```

The costs, in order:

| Cost | Effect |
|---|---|
| lock duration | writers blocked for the whole update |
| WAL growth | the write-ahead log grows by the update's size (Day 27) |
| rollback size | a failure has to undo everything, doubling the work |
| no progress | you cannot tell 10% from 90% |
| timeouts | the deploy tool kills it, mid-transaction |

The batched version has none of these, and its only disadvantage is that it is not atomic as a whole
— which is fine, because the `WHERE` predicate makes every partial state consistent: rows either
have the new value or are still pending.

---

# 14. WHAT SQLITE'S `ALTER TABLE` CANNOT DO

| Operation | Supported | Alternative |
|---|---|---|
| `ADD COLUMN` | yes | — |
| `RENAME TABLE` | yes | — |
| `RENAME COLUMN` | yes (3.25+) | — |
| `DROP COLUMN` | yes (3.35+) | rebuild on older versions |
| add/remove `CHECK` | **no** | rebuild |
| change a column's type | **no** | rebuild |
| add a `NOT NULL` without default | **no** | rebuild |
| change a primary key | **no** | rebuild |

Sooner or later every SQLite project rebuilds a table. The next section is the procedure, and §18 is
the part everyone forgets.

---

# 15. THE REBUILD DANCE

```sql
BEGIN;
  CREATE TABLE users_new (
      id    INTEGER PRIMARY KEY,
      email TEXT NOT NULL CHECK (email LIKE '%_@_%'),
      name  TEXT NOT NULL,
      city  TEXT NOT NULL
  );
  INSERT INTO users_new SELECT id, email, name, city FROM users;
  DROP TABLE users;
  ALTER TABLE users_new RENAME TO users;
  CREATE INDEX idx_users_email ON users(email);      -- §18: this line is not optional
COMMIT;
```

Five steps, and the reason it must be one transaction: between `DROP` and `RENAME` the table does
not exist. A crash there without a transaction leaves you with no `users` table at all.

Three things to check on any rebuild:

1. **the copy is complete** — `SELECT COUNT(*)` before and after (§19 in the lab: 250 rows);
2. **the indexes are back** — they were attached to the dropped table and died with it;
3. **the constraints actually hold** — insert a bad row and watch it fail.

---

# 16. CONSTRAINTS CAN FAIL ON EXISTING DATA

```text
  first attempt: migration 005 failed: CHECK constraint failed: email LIKE '%_@_%'
  rows intact: 250, CHECK present: False
  after fixing the data: 005 validate email: users rebuilt with a CHECK and an index recreated
```

This is the most valuable measurement of the day, because it is the one that happens in real
projects: **you write a constraint that the current data violates.**

The migration failed in `INSERT INTO users_new SELECT ...`, rolled back, and left the table exactly
as it was. Then the data was fixed *outside* the migration:

```sql
UPDATE users SET email = id || '@example.com' WHERE email NOT LIKE '%_@_%';
```

and the same migration applied cleanly on the second attempt.

Two possible policies, and you must choose deliberately:

| Policy | Means | When |
|---|---|---|
| fail the migration | a human fixes the data, then re-runs | constraints you cannot compromise on |
| clean inside the migration | the migration repairs the rows itself | repairs that are mechanical and safe |

The first is safer and gave us today's numbers; the second is convenient and can hide data loss. If
you choose the second, the repair must be **batched and logged** like any backfill.

---

# 17. DEDUPE BEFORE YOU CONSTRAIN

The general form of §16: a `UNIQUE` constraint fails on duplicates, a `NOT NULL` fails on nulls, a
`CHECK` fails on violations, and a foreign key fails on orphans.

So the order is always: **find the violations, fix them, then add the constraint.**

```sql
-- find
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
-- fix (keep the newest, archive the rest)
-- then
CREATE UNIQUE INDEX idx_users_email ON users(email);
```

Adding a constraint is therefore a **data quality audit that cannot be skipped** — you cannot apply
it without first proving the data is clean. That is a feature, not an obstacle.

---

# 18. INDEXES AND TRIGGERS DIE IN A REBUILD

```text
  indexes after the rebuild: ['idx_users_email']
```

`idx_users_email` is present because the migration recreated it. Anything attached to the old table
is gone the moment it is dropped:

- **indexes** — recreate every one, or watch queries become scans (Day 28);
- **triggers** — recreate them, or watch invariants stop being enforced;
- **views** that reference the table — they survive, but check they still resolve.

The professional habit: after a rebuild migration, **run the plan of your hot query** and confirm it
still says `SEARCH ... USING INDEX`. A rebuild that silently drops an index is a performance
regression shipped as a schema change.

---

# 19. MIGRATIONS AND DEPLOYS

The ordering that avoids outages:

```text
1. back up the database
2. run migrations (they must be backward compatible)
3. deploy the new code
4. run any data migration that depends on new code
```

Reversed, the new code reads a column that does not exist yet. Simultaneously, the old code must
survive — which is §10's constraint, restated as a deploy sequence.

The gate: **every migration must run against a database that the previous release is still using.**

---

# 20. MIGRATIONS AND CODE

Two anti-patterns worth naming:

- **migrations that import application models.** The model changes next week, the migration then
  produces a different schema on a fresh database than it did in production. Write migrations
  against SQL, or against a frozen copy of the model.
- **startup migrations in a multi-instance deploy.** Three instances start, three run the migrations,
  two crash on a duplicate. Either run migrations as a separate step, or take an advisory lock
  (PostgreSQL) — and SQLite's single-writer model is what saves you from this locally.

The rule: **migrations are a separate, single-runner step.** Not a side effect of booting.

---

# 21. TESTING A MIGRATION

| Test | Catches |
|---|---|
| apply all on an empty database | ordering and syntax |
| apply twice | idempotency and bookkeeping |
| apply on a seeded database | constraints that existing data violates (§16) |
| revert then re-apply | a `down` that loses data or fails |
| apply, then run the app's test suite | code that expects the old schema |
| compare schema to the previous release | unintended drift |

The third row is the one teams skip, and it is the one that fails in production. The lab is that test:
seed 250 realistic rows, three of them bad, and watch the migration refuse.

A cheap structural check that catches a lot: `SELECT COUNT(*) FROM schema_migrations` must equal
`len(migration_files)` on a fresh database — a migration that was never listed is invisible
otherwise.

---

# 22. LOCKING AND TIMING

A migration is a write transaction, so Day 27 applies:

- with SQLite's single writer, a long migration blocks every write;
- a batched backfill releases the lock between batches, so the application keeps working;
- `busy_timeout` must be long enough for the migration, or the application fails while it runs;
- a rebuild needs the table exclusively, so it is a **maintenance window** action on a busy table —
  or an expand/contract sequence that avoids it entirely.

The number to know: how long does the migration take on a copy of production data? If the answer is
"unknown", the release is a coin flip.

---

# 23. SCHEMA MIGRATIONS VERSUS DATA MIGRATIONS

| | Schema migration | Data migration |
|---|---|---|
| Changes | tables, columns, constraints | rows |
| Reversible | usually | rarely (deleted data is gone) |
| Runs | every deploy | once, or until complete |
| Rollback | `down` script | restore from backup |
| In this lesson | 001, 002, 003, 005 | 004 (backfill) |

They belong in the same history (a data migration must run after the schema change it depends on),
but they are documented differently: a data migration's rollback is **a restore**, and saying so
prevents the false confidence of a `down` script that recreates an empty column.

---

# 24. BACKUPS

The rule that costs one line and saves a company:

> **A migration that loses data is only recoverable if a backup exists that predates it.**

Practical discipline:

- back up before any migration that drops or rewrites (a `VACUUM INTO 'backup.db'` in SQLite, a
  snapshot in a hosted database);
- **test the restore**, not the backup — an untested backup is a hope;
- keep the previous release's schema so a rollback deploy is possible;
- for data migrations, prefer **soft deletes** (`archived_at`) so the destructive step can be
  deferred a week and then done with confidence.

---

# 25. NAMING AND NUMBERING

```text
001_create_users.sql
002_create_sessions.sql
003_add_city_to_users.sql
004_backfill_city.sql
005_validate_email.sql
```

Four conventions that make a directory readable:

1. **zero-padded, monotonic** — sorts as text and as version;
2. **verb first** — `add_`, `create_`, `drop_`, `backfill_`, `validate_`;
3. **name the object** — the file list tells the schema's history;
4. **never renumber an applied migration** — §5, enforced.

In a team, add the timestamp or the ticket id if merges are frequent (`20261227_005_validate_email`),
because the order must be unambiguous without a discussion.

---

# 26. THE LAB YOU RAN

`lesson_29.py` is a real migration runner (versions, checksums, one transaction each, batched
backfill, SQLite rebuild) applied to five migrations across five databases.

```text
1-2. APPLY, THEN APPLY AGAIN
  001 create users: users created
  002 create sessions: sessions created with its index
  003 add city: users.city added, nullable
  004 backfill city: backfilled in 0 batch(es)
  005 validate email: users rebuilt with a CHECK and an index recreated
  second run: nothing to do

3. AN EDITED MIGRATION IS REFUSED
  migration 003 was edited after it was applied (recorded 2c900ad0ade0, now b5987530d1d9)

4. OUT OF ORDER IS REFUSED
  migration 003 cannot run before 002

5. A FAILING MIGRATION LEAVES NOTHING
  migration 006 failed: no such table: missing_table
  half_done table exists: False

6. ROLLBACK
  005 reverted: users rebuilt without the CHECK

7. A BATCHED BACKFILL
  004 backfill city: backfilled in 3 batch(es)   (250 rows)

8. ADDING A CONSTRAINT CAN FAIL ON EXISTING DATA
  first attempt: migration 005 failed: CHECK constraint failed: email LIKE '%_@_%'
  rows intact: 250, CHECK present: False
  after fixing the data: 005 validate email: users rebuilt with a CHECK and an index recreated
  indexes after the rebuild: ['idx_users_email']

21/21 migration checks passed
```

**Two things this lab taught me while building it, both recorded into the sections above:**

1. **The checksum must cover the code, not a description of it.** My first version checksummed a
   `name` string, so editing the migration body changed nothing and the tamper test would have
   passed for the wrong reason. Checksumming the function source (§5) is what makes the guard real —
   and it is why `inspect.getsource` appears in a database lesson.
2. **The empty database reported "backfilled in 0 batch(es)"**, which is correct and is exactly the
   kind of output that would have let a bad assertion pass. The batch-count assertion therefore runs
   on a *seeded* database (§12, 3 batches for 250 rows), and the empty case is reported as-is.

A third, smaller one: my gap guard originally crashed with `KeyError` when the database recorded a
version the code did not contain. That is a real scenario (a migration file deleted in a merge), so
it became an explicit error instead: **a recorded version missing from the code is a migration too.**

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| schema changes by hand in a console | unreproducible environments | numbered migration files |
| editing an applied migration | drift between environments | new migration; checksum to enforce |
| one transaction per statement | half-applied schema | one transaction per migration |
| a `NOT NULL` column with a made-up default | silently wrong data | add nullable, backfill, constrain |
| one `UPDATE` over a million rows | lock, WAL growth, no progress | batched backfill with `LIMIT` |
| destructive change in one release | old code breaks during the deploy | expand, backfill, contract |
| migration importing application models | fresh databases differ from production | plain SQL or a frozen model |
| migrations run at application startup | N instances racing | a separate migration step |
| rebuild without recreating indexes | silent table scans | recreate and re-check the plan |
| rebuild without a transaction | a window with no table at all | one transaction around the dance |
| assuming `down` restores data | a restored schema with an empty column | say what is unrecoverable |
| no backup before a destructive migration | permanent loss | back up, and test the restore |
| `down` scripts never executed | they rot and fail when needed | test revert then re-apply |

---

# 28. CHEAT SHEET

```sql
-- bookkeeping
CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY, name TEXT NOT NULL,
    checksum TEXT NOT NULL, applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);

-- safe column addition, three releases
ALTER TABLE users ADD COLUMN city TEXT;                          -- 1 expand
UPDATE users SET city = 'unknown' WHERE city IS NULL AND id IN (
    SELECT id FROM users WHERE city IS NULL LIMIT 100);           -- 2 backfill, looped
-- 3 contract: rebuild with city TEXT NOT NULL (see below)

-- the rebuild dance
BEGIN;
CREATE TABLE users_new (...constraints...);
INSERT INTO users_new SELECT ... FROM users;
DROP TABLE users;
ALTER TABLE users_new RENAME TO users;
CREATE INDEX ... ;           -- recreate every index and trigger
COMMIT;

-- find violations before adding a constraint
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
```

```text
numbered files, never console commands
applied migrations are immutable; a checksum enforces it
one migration, one transaction, including the bookkeeping row
expand, backfill, contract - a deploy may not break the previous release
backfill in batches, resumably, with a progress count
a rebuild must recreate its indexes and triggers
back up before anything destructive, and test the restore
```

---

# 29. EXERCISES

1. **Add a migration** that adds `archived_at TEXT` to `users`, then one that backfills it for
   users with no sessions. Apply, revert, re-apply.
2. **Break the checksum.** Edit an applied migration and read the refusal. Then write the change as
   migration 006 instead.
3. **Rebuild for a constraint.** Take any table with a nullable column, backfill it, rebuild with
   `NOT NULL`, and confirm the index survived.
4. **Batch a backfill.** Time one big `UPDATE` against a batched loop on 100,000 rows. Record both.
5. **Write the expand/contract plan** for renaming a column, as three migrations across three
   releases.
6. **Test the restore.** Make a backup, delete a table, restore it. Time the whole operation; that
   number is your recovery budget.

---

# 30. ASSESSMENT

1. Why must an applied migration never be edited, and what enforces it?
2. Why does the bookkeeping row go inside the migration's transaction?
3. What does a gap guard prevent, and what can it not prevent?
4. Why is one big `UPDATE` a bad migration, in four costs?
5. What are the three releases of expand/contract, and what does each make safe?
6. Why can a `NOT NULL` column not be added with a default in a hurry?
7. Why did the `CHECK` migration fail the first time, and what fixed it?
8. What dies when you drop and rename a table, and how do you know it came back?
9. Why must migrations not run at application startup in a multi-instance deploy?
10. What is a data migration's rollback, honestly?

---

# 31. WHAT COMES NEXT

Day 30 — **Release `v1.0.0` and the final assessment.** The last day of the month: a tagged release,
a changelog written from the actual history, the repository's definition of done, and an assessment
that covers all five weeks — version control, clean code, testing, tooling and SQL.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
numbered files only; the console is not a migration
an applied migration is immutable, and a checksum says so
one migration, one transaction, bookkeeping included
versions are a total order; gaps are refused
expand, backfill, contract: a deploy must not break the previous release
add a NOT NULL column nullable first
backfill in batches, resumably, with a progress count
adding a constraint is a data quality audit: fix data first
a rebuild must recreate indexes and triggers, and be one transaction
back up before anything destructive, and test the restore
```

## The Two Questions Before Writing a Migration

1. Does the previous release's code still work against this schema?
2. What happens if this fails halfway, and what happens if the data violates the new constraint?

## Checklist

- [ ] Every schema change is a numbered, committed file.
- [ ] Each migration runs in one transaction with its bookkeeping row.
- [ ] Checksums are recorded and compared.
- [ ] Ordering gaps are refused.
- [ ] Destructive changes are written as expand → backfill → contract.
- [ ] `NOT NULL` columns are added nullable, backfilled, then constrained.
- [ ] Backfills are batched, resumable and counted.
- [ ] Constraint migrations were tested against seeded, realistic data.
- [ ] Rebuilds recreate every index and trigger, and re-check the query plan.
- [ ] Data migrations state what a rollback cannot restore.
- [ ] A backup exists, and a restore has been tested.
- [ ] `python lesson_29.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# A MIGRATION IS A COMMIT.

### Day 29 — Migrations

*Write it once.
Then write the next one.*

</div>
