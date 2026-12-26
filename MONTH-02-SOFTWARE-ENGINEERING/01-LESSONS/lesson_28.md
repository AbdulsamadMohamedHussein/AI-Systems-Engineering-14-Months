<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 28 — PERFORMANCE

### QUERY PLANS · INDEXES · N+1 · SELECTIVITY · WRITE COST

<img src="https://img.shields.io/badge/SQL-PERFORMANCE-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-05_SQL_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_28-16A34A?style=for-the-badge" />

<br>

**50,000 ROWS · 279x · 1551x · 13x · 4.9x · 15 CHECKS**

*The plan tells you the answer before the timer does.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Performance Is a Measurement, Not an Opinion
3. `EXPLAIN QUERY PLAN`: the Six Lines You Need
4. `SCAN` Versus `SEARCH`
5. The Foreign Key Index
6. The Measured Lookup
7. Indexes and Window Functions
8. When the Plan Improves and the Clock Does Not
9. The N+1 Problem
10. Counting Statements, Not Guessing
11. Fixing N+1: One Query
12. When N+1 Is Acceptable
13. Selectivity
14. Composite Index Order
15. Covering Indexes
16. The Write Cost of Indexes
17. The Transaction Cost Dwarfs Everything
18. `ANALYZE` and Statistics
19. Reading a Plan You Do Not Understand
20. Pagination: `LIMIT` and `OFFSET`
21. Measuring Properly
22. A Performance Budget
23. What Beats an Index
24. The Lab You Ran
25. Anti-Patterns
26. Cheat Sheet
27. Exercises
28. Assessment
29. What Comes Next
30. Revision Notes + Checklist
31. Appendix: the Six Lines in Full

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Read an `EXPLAIN QUERY PLAN` and say which access path each table uses.
- Add the index that removes a `SCAN`, and prove the speedup with a ratio.
- Count the statements an endpoint issues, then collapse an N+1 into one query.
- Explain selectivity with two indexed queries that differ by 164x.
- Predict the write cost of an index, and the far larger cost of 5,000 separate transactions.
- Explain why a better plan can produce no measurable speedup, and what to do about it.

---

# 2. PERFORMANCE IS A MEASUREMENT, NOT AN OPINION

Three rules that decide whether this lesson is useful:

1. **Measure before changing anything.** A "slow query" is a number, not a feeling.
2. **Measure the right thing.** A query is not slow in isolation; the endpoint is slow, and the
   database may be 2% of it.
3. **Measure ratios, not milliseconds.** 40 ms on my laptop may be 400 ms on yours; "12x faster" is
   portable.

Today's lab obeys all three: fifty thousand rows, `perf_counter`, best-of-five, and assertions on
ratios.

---

# 3. `EXPLAIN QUERY PLAN`: THE SIX LINES YOU NEED

```sql
EXPLAIN QUERY PLAN
SELECT COUNT(*) FROM sessions s JOIN users u ON u.id = s.user_id WHERE u.email = ?;
```

```text
SEARCH u USING COVERING INDEX sqlite_autoindex_users_1 (email=?)
SCAN s
```

Six line shapes cover almost everything:

| Line | Means | Verdict |
|---|---|---|
| `SCAN table` | read every row | fine once, fatal in a loop |
| `SEARCH table USING INDEX (col=?)` | index lookup | what you want |
| `SEARCH ... USING COVERING INDEX` | answered from the index alone | better: no table read |
| `USE TEMP B-TREE FOR ORDER BY` | an uncovered sort | add the matching index |
| `CO-ROUTINE` / `MATERIALIZE` | how a CTE is executed | usually fine, sometimes the problem |
| `SUBQUERY` | an inner query per outer row | suspect N+1 or quadratic work |

The habit: **before optimising, read the plan and point at the line you intend to remove.** If you
cannot name the line, you are guessing.

---

# 4. `SCAN` VERSUS `SEARCH`

`SCAN` is not always wrong. It is wrong when:

- it happens inside a loop (N+1);
- the table is large and the filter is selective;
- it is the inner side of a join, so it runs many times.

`SCAN` is correct when:

- the query genuinely needs every row (a report, a full export);
- the table is tiny (a lookup table of twelve rows);
- the predicate is not selective, so an index would read most of the table anyway (which is exactly
  §13, measured).

So the professional question is not "why is there a SCAN" but **"how many times does this SCAN
run"**. A scan once at 50,000 rows is 2 ms. The same scan 50 times is 100 ms — and that is N+1.

---

# 5. THE FOREIGN KEY INDEX

The most common missing index in application schemas:

```sql
CREATE INDEX idx_sessions_user ON sessions(user_id);
```

Why it is missing so often: ORMs create the foreign key **constraint**, and a constraint is not an
index. PostgreSQL, MySQL and SQLite all require you to add the index separately for the child
column.

It pays three times:

1. joins from parent to child (`users` → `sessions`);
2. `DELETE FROM users WHERE id = ?` — the engine must check for children, and without an index that
   check is a full scan per delete;
3. any `WHERE user_id = ?` filter, which is the most common filter in any user-facing query.

Rule: **every foreign key column gets an index, unless it is already the leading column of one.**

---

# 6. THE MEASURED LOOKUP

```text
  before    2.1 ms  SEARCH u USING COVERING INDEX sqlite_autoindex_users_1 (email=?) | SCAN s
  after    0.01 ms  SEARCH u USING COVERING INDEX sqlite_autoindex_users_1 (email=?) | SEARCH s USING COVERING INDEX idx_sessions_user (user_id=?)
  speedup  279x
```

One line of DDL, 279x. Note the shape of the change: the outer side (the user lookup by email) was
already fine — `UNIQUE` gave it an index. The inner side was a `SCAN`, and it ran once per outer
row. **The join was not slow because of the join; it was slow because of one missing index on the
inner side.**

Two transferable observations:

- the `UNIQUE` constraint silently provided an index, which is why the *outer* side was fast;
- `sessions.user_id` had no constraint that implied an index, so it had none.

---

# 7. INDEXES AND WINDOW FUNCTIONS

Day 26's window query needs rows in `PARTITION BY` + `ORDER BY` order:

```text
  without (user_id, day)  SCAN sessions USING INDEX idx_sessions_user | USE TEMP B-TREE FOR LAST TERM OF ORDER BY
  with    (user_id, day)  SCAN sessions USING INDEX idx_sessions_user_day
```

The `USE TEMP B-TREE` line disappears once the index provides the order. That is the whole rule:
**an index whose column order matches `PARTITION BY` then `ORDER BY` removes the sort.**

The column order matters: `(user_id, day)` works, `(day, user_id)` does not — the engine cannot scan
the second one grouped by user.

---

# 8. WHEN THE PLAN IMPROVES AND THE CLOCK DOES NOT

```text
  without (user_id, day)    116.3 ms
  with    (user_id, day)    108.6 ms
```

The plan improved. The time moved by 7%.

This is the most important measurement of the day, because it teaches the difference between **the
plan** and **the query's total cost**:

- the sort of 50,000 rows is not the bottleneck — producing 50,000 output rows is;
- the query returns every row to Python, so the transfer and tuple-building dominate;
- the index removed a real cost, and that cost was small relative to the rest.

What to do when this happens:

1. **believe the plan, not the clock**: the sort would matter at 5 million rows;
2. **measure the whole path** (fetch time included), then optimise the largest term — here, the
   number of rows returned;
3. **do not remove the index** because "it did not help"; it will help the day the data grows, and
   it is the reason the plan is stable.

A plan improvement with no timing improvement is not a failure. It is information: the bottleneck is
somewhere else.

---

# 9. THE N+1 PROBLEM

```python
for user in users:                          # 1 query
    sessions = query("... WHERE user_id = ?", user.id)   # N queries
```

Fifty users, fifty-one statements, and the pattern is invisible in code review because the loop
looks necessary.

It is the single most common cause of "our app is slow" that is fixed by changing twenty lines of
code. It also scales *linearly with page size*, so it survives small tests and appears in production
when someone changes `page_size` from 20 to 200.

---

# 10. COUNTING STATEMENTS, NOT GUESSING

The lab counts statements with a trace callback, which is the technique to remember:

```python
def count_statements(connection, run):
    seen = []
    connection.set_trace_callback(lambda s: seen.append(s))
    run()
    connection.set_trace_callback(None)
    return len(seen)
```

```text
  N+1        51 statements       2.5 ms
  one query   1 statements       0.2 ms
  a page of 200 instead of 50: 201 statements
```

Statement counts are **deterministic**, unlike timings, so they make excellent assertions: "this
endpoint must issue exactly 3 statements" is a test that never flakes and catches the regression the
day someone adds a loop.

---

# 11. FIXING N+1: ONE QUERY

```sql
SELECT u.id, COUNT(s.id)
FROM users u
LEFT JOIN sessions s ON s.user_id = u.id
GROUP BY u.id
LIMIT 50;
```

```text
  speedup 12.8x
```

Three notes on the fix:

1. `LEFT JOIN` matters: an inner join silently drops users with no sessions, which is a correctness
   bug that looks like a performance fix.
2. `COUNT(s.id)` rather than `COUNT(*)`: with the `LEFT JOIN`, `COUNT(*)` counts the null row and
   returns 1 for a user with no sessions.
3. If the aggregate is expensive, consider a maintained counter with a transaction (Day 27) or a
   materialised view — but measure first; the join is usually fast enough.

---

# 12. WHEN N+1 IS ACCEPTABLE

Honesty: N+1 with N=3 and a 0.1 ms indexed query is *fine*. The pattern is a problem when:

- N is unbounded (a page size, a list a user controls);
- each query is a `SCAN`;
- the endpoint is on a hot path;
- it runs inside a transaction (Day 27: locks held for the duration).

The rule: **N+1 is a bug when N grows with the data.** A fixed three queries in a serialiser is a
design choice; a loop over query results is a defect.

---

# 13. SELECTIVITY

```text
  kind = 'a' (half the table)   0.77 ms  SEARCH events USING COVERING INDEX idx_events_kind (kind=?)
  payload = one row            0.00 ms   SEARCH events USING COVERING INDEX sqlite_autoindex_events_1 (payload=?)
  ratio 164x
```

Both used an index. Both plans are "good". One is 164x slower, because the predicate selects 25,000
rows instead of 1.

Selectivity is `distinct values / rows`, and it decides whether an index can help:

| Predicate | Rows selected | Index worth it |
|---|---|---|
| `id = ?` | 1 | always |
| `email = ?` | 1 | always |
| `day = ?` on one year of data | ~137 | yes |
| `kind = ?` with two values | 50% | barely |
| `is_active = true` | 90% | probably not |

This is why **an index on a boolean is usually useless**: the engine can choose between reading 90%
via the index with a lookup per row, or scanning the table once. SQLite often picks the scan, and it
is right.

The corollary for schema design (Day 25): the columns you index are the columns with many distinct
values *and* a frequent equality filter.

---

# 14. COMPOSITE INDEX ORDER

For `WHERE user_id = ? ORDER BY day`, the index `(user_id, day)` is right and `(day, user_id)` is
not usable for the sort.

The rule, in order:

1. **equality columns first** — they pin the scan to a slice;
2. **then the range or sort column** — it keeps the remaining slice ordered;
3. the leftmost prefix is what matters: `(a, b, c)` serves `a`, `a,b`, `a,b,c`, but not `b`.

So one `(user_id, day)` index serves: join by user, sessions of a user ordered by day, and the window
function's sort. That is three jobs from one index, which is why index design is about **query
shapes**, not about columns.

---

# 15. COVERING INDEXES

```text
  covered by (user_id, day)   SEARCH sessions USING COVERING INDEX idx_sessions_user_day (user_id=?)
```

A covering index contains every column the query needs, so the engine never reads the table. Two
wins: fewer pages, and no row lookups.

```sql
SELECT user_id, day FROM sessions WHERE user_id = 500;          -- covered by (user_id, day)
SELECT user_id, day, minutes FROM sessions WHERE user_id = 500; -- needs minutes too
```

The cost: wider indexes take more space and slow writes (§16). The judgement: cover the queries
that run constantly, and accept table reads for the rest.

---

# 16. THE WRITE COST OF INDEXES

```text
  5,000 inserts, one transaction               9.7 ms
  5,000 inserts, one transaction, 3 indexes   47.5 ms
  index cost 4.91x
```

Every insert now writes four structures: the table, plus one b-tree per index. So:

- indexes are a **read-time investment paid for at write time**;
- a table with nine indexes has nine times the write maintenance;
- the indexes nobody queries still cost the writes.

Practical discipline: after a month, check which indexes are never used (SQLite has no statistics
for this; PostgreSQL has `pg_stat_user_indexes`) and drop the dead ones. **An unused index is a
write tax with no read benefit.**

---

# 17. THE TRANSACTION COST DWARFS EVERYTHING

```text
  5,000 inserts, one per transaction    15000.9 ms
  5,000 inserts, one transaction             9.7 ms
  transaction speedup 1550x
```

Fifteen seconds versus ten milliseconds: **1551x**, and the only difference is where the
transaction boundaries are. This is the largest number in the whole month, and it is not about
indexes, SQL or the engine's speed — it is a **commit per row**, which means an fsync per row.

The lessons, in order of importance:

1. **Batch writes belong in one transaction.** This is Day 27's unit of work, now with a number.
2. A "slow insert script" is almost always this, and it is fixed by one `BEGIN`/`COMMIT`.
3. The same applies to ORMs: `session.add()` in a loop without a transaction boundary is 5,000
   commits.
4. Bulk-load tips (drop indexes, load, recreate; wrap in one transaction) all reduce to this
   measurement.

Note also what this did to my own experiment: the index-cost measurement was **invisible** at 15
seconds, because fsync noise dominated. Only after fixing the transaction did the 4.9x index cost
appear. **A measurement taken in the wrong regime measures the wrong thing.**

---

# 18. `ANALYZE` AND STATISTICS

```sql
ANALYZE;
```

This collects statistics (`sqlite_stat1`) that the planner uses to choose between a scan and an
index. Without it, SQLite guesses from the schema alone; with it, it knows that `kind = 'a'` matches
half the table.

Run it after bulk loads, and after big changes in distribution. Symptoms of stale statistics: a plan
that changes for no reason, or an index that is ignored although it clearly applies.

Note the limitation: SQLite's statistics are coarse (counts per index prefix, not histograms). On
PostgreSQL, `EXPLAIN ANALYZE` plus `pg_stat_statements` give you the real picture; the habit of
looking is the same.

---

# 19. READING A PLAN YOU DO NOT UNDERSTAND

A procedure that works every time:

1. **Read from the innermost indentation out.** The deepest line runs most often.
2. **Count expected executions.** A `SCAN` under a `SEARCH` on 1,000 rows runs 1,000 times.
3. **Name the line you want gone**, then add the index that removes it.
4. **Re-run the plan.** If the line is still there, the index does not apply to that predicate — the
   column order or the expression is wrong.
5. **Only then measure time**, and expect the improvement to be proportional to the work removed,
   not to your hope.

A plan you cannot explain is a query you cannot maintain. The lab's `plan()` helper prints a single
line so the diff is visible.

---

# 20. PAGINATION: `LIMIT` AND `OFFSET`

```sql
SELECT * FROM sessions ORDER BY day LIMIT 20 OFFSET 20000;
```

`OFFSET` still reads and discards 20,000 rows. Page 1,000 of a list is slow **by construction**, and
it gets slower as the user scrolls — which is why infinite scroll degrades on long sessions.

The fix is keyset pagination:

```sql
SELECT * FROM sessions WHERE (day, id) > (?, ?) ORDER BY day, id LIMIT 20;
```

Now every page is an index seek, the cost is constant, and it is stable under concurrent inserts
(Day 27: `OFFSET` pagination can skip or repeat rows when someone writes between two page loads).
Composite comparison `(day, id) > (?, ?)` needs SQLite 3.15+ and a `(day, id)` index.

---

# 21. MEASURING PROPERLY

The lab's method, worth copying:

| Decision | Why |
|---|---|
| 50,000 rows | big enough that the engine must work, small enough to build in a second |
| best of 5 runs | the minimum is the least noisy estimator of the real cost |
| ratios, not milliseconds | portable across machines |
| statement counts for N+1 | deterministic, so they can be asserted exactly |
| `EXPLAIN QUERY PLAN` for structure | explains *why* the number is what it is |
| separate databases per write experiment | no cross-contamination between runs |

What it deliberately avoids: micro-benchmarks of single statements (too noisy), and any claim of
absolute performance (meaningless without the machine).

---

# 22. A PERFORMANCE BUDGET

A budget turns performance into a gate (Day 18):

| Path | Budget | Gate |
|---|---|---|
| a user-facing page | 100 ms of database time | assert statement count, not ms |
| an API endpoint | ≤ 3 statements | test the count |
| a background batch | 1 transaction per batch | code review |
| a report | 2 s, off the request path | measure, then cache |

Note that the enforceable gates are the **structural** ones — statement counts, transaction
boundaries, index presence — because they are deterministic. Milliseconds belong in dashboards, not
in CI.

---

# 23. WHAT BEATS AN INDEX

In order of impact, when a query is slow:

1. **fetch fewer rows** (filter in SQL, not in Python; paginate);
2. **fix the N+1** (one query instead of N);
3. **one transaction instead of N** (1551x in §17);
4. **add the missing index** (279x in §6);
5. **make the index cover the query**;
6. **rewrite the query** (window instead of correlated subquery, Day 26);
7. **cache** the result (with an invalidation plan);
8. **denormalise** (with a measurement and a mechanism, Day 25).

An index is item four, not item one. Most "we need an index" conversations start at four and should
have started at one.

---

# 24. THE LAB YOU RAN

`lesson_28.py` builds 1,000 users, 50,000 sessions and 50,000 events, then measures six things.

```text
1. A JOIN WITH NO INDEX ON THE FOREIGN KEY
  before    2.1 ms  SEARCH u USING COVERING INDEX ... | SCAN s
  after    0.01 ms  SEARCH u USING COVERING INDEX ... | SEARCH s USING COVERING INDEX idx_sessions_user
  speedup  279x

2. THE WINDOW FUNCTION'S SORT
  without (user_id, day)  116.3 ms  ... | USE TEMP B-TREE FOR LAST TERM OF ORDER BY
  with    (user_id, day)  108.6 ms  ... (no temp b-tree)

3. N+1 VERSUS ONE QUERY
  N+1        51 statements    2.5 ms
  one query   1 statements    0.2 ms
  speedup  12.8x

4. SELECTIVITY: BOTH USE AN INDEX, ONE SELECTS 25,000 ROWS
  kind = 'a'      0.77 ms
  payload = one   0.00 ms
  ratio 164x

5. THE WRITE COST
  5,000 inserts, one per transaction        15000.9 ms
  5,000 inserts, one transaction                9.7 ms
  5,000 inserts, one transaction, 3 indexes    47.5 ms
  transaction speedup 1551x, index cost 4.91x

6. A COVERING INDEX
  covered by (user_id, day)   SEARCH sessions USING COVERING INDEX idx_sessions_user_day (user_id=?)

15/15 performance checks passed
```

**Three defects found while building it, all instructive:**

1. **`AssertionError: UNIQUE constraint failed: sessions.id`** — my timing helper ran the insert
   five times with the same primary keys. Fixing it by generating fresh ids per run is what makes
   the write-cost numbers honest.
2. **The index-cost measurement was 1.0x and meaningless**, because every insert was its own
   transaction (15 seconds of fsync). Only when the batch moved into one transaction did the true
   4.91x index cost appear — **a measurement taken in the wrong regime measures the wrong thing**,
   and this became §17, the biggest lesson of the day.
3. **Two plan assertions failed on real plan text.** I expected `SCAN sessions`, and SQLite prints
   `SCAN s` because the query uses an alias. The lesson is not the alias: it is that **plan text is
   engine output, not an API** — assert on the shape (`SCAN`/`SEARCH`/`TEMP B-TREE`) and on
   statement counts, never on a full string you hope is stable.

A fourth, subtler one: the selectivity section originally compared two queries on a 1,000-row table
and both finished in 0.01 ms — no difference to measure. Moving it to the 50,000-row `events` table
produced 164x. **A benchmark that cannot fail cannot inform** (Day 14's rule, applied to timing).

---

# 25. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| optimising without a plan | guesses, and regression risk | read `EXPLAIN QUERY PLAN` first |
| no index on a foreign key | a `SCAN` per parent row | index every FK column |
| `COUNT(*)` with `LEFT JOIN` | counts the null row: 1 for empty | `COUNT(child.id)` |
| `INNER JOIN` when fixing N+1 | drops rows with no children | `LEFT JOIN` |
| index on a boolean | reads most of the table anyway | index the selective column |
| composite index in the wrong order | unusable for the sort | equality first, then range |
| `OFFSET` pagination | page 1,000 reads 20,000 rows | keyset pagination |
| one transaction per row | 1551x slower, measured | one transaction per batch |
| indexes nobody queries | write tax, no read benefit | audit and drop |
| asserting on full plan text | breaks on alias or version change | assert on `SCAN`/`SEARCH`/counts |
| benchmarking in the wrong regime | measures fsync, not the index | isolate the variable |
| treating 40 ms as "fast" | ignores the 12x left on the table | measure ratios |

---

# 26. CHEAT SHEET

```sql
EXPLAIN QUERY PLAN SELECT ...;         -- read this before optimising

CREATE INDEX idx_sessions_user ON sessions(user_id);            -- foreign key
CREATE INDEX idx_sessions_user_day ON sessions(user_id, day);   -- equality then sort
CREATE INDEX idx_sessions_cover ON sessions(user_id, day, minutes);  -- covering

ANALYZE;                                -- refresh planner statistics

-- keyset pagination
SELECT * FROM sessions WHERE (day, id) > (?, ?) ORDER BY day, id LIMIT 20;
```

```text
SCAN once is fine; SCAN inside a loop is N+1
SEARCH USING INDEX is the line you want; COVERING is better
TEMP B-TREE means add the index that matches PARTITION BY + ORDER BY
one transaction per batch: 1551x, measured
count statements for N+1: deterministic, so assertable
selectivity decides whether an index can help at all
```

---

# 27. EXERCISES

1. **Find your slowest endpoint.** Log statement counts for a day. The one with a loop is the N+1.
2. **Read three plans.** For three queries in a project, write down every line and what it costs.
   Then add one index and re-read.
3. **Break the index.** Drop `(user_id, day)` and confirm the `TEMP B-TREE` line returns in the
   window query.
4. **Measure your insert path.** Time 1,000 inserts one-per-transaction, then in one transaction.
   Multiply by your real batch size.
5. **Convert a page.** Change one `OFFSET` query to keyset pagination and measure page 1 versus page
   500 both ways.
6. **Find an unused index.** List every index in a project and the query that needs it. Drop the
   ones you cannot justify — in a branch, with a benchmark.

---

# 28. ASSESSMENT

1. What is the difference between `SCAN` and `SEARCH`, and when is a `SCAN` correct?
2. Why does a foreign key constraint not give you an index?
3. Why did the window query's plan improve while its time barely moved?
4. How do you count the statements an endpoint issues, and why is that better than timing it?
5. Why does `COUNT(*)` differ from `COUNT(s.id)` after a `LEFT JOIN`?
6. What is selectivity, and why is an index on a boolean usually useless?
7. In `(user_id, day)`, why does the order matter for `ORDER BY day`?
8. Why is one transaction per row 1551x slower than one transaction per batch?
9. What does `ANALYZE` change, and when should you run it?
10. Why is `OFFSET` pagination slow, and what replaces it?

---

# 29. WHAT COMES NEXT

Day 29 — **Migrations.**
The schema is correct, concurrent-safe and indexed. Now it has to *change* without losing data: a
versioned migration system, forward and backward steps, backfills in batches, and the discipline of
never editing an applied migration.

---

# 30. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
read the plan before you change anything
SCAN once is fine; SCAN per row is N+1
index every foreign key
equality columns first, then the sort column
an index matching PARTITION BY + ORDER BY removes the sort
selectivity decides whether an index can help
cover the queries that run constantly
one transaction per batch, not per row
a plan improvement with no timing change means the bottleneck is elsewhere
count statements in tests; measure milliseconds in dashboards
```

## The Two Questions Before Adding an Index

1. Which plan line disappears, and how many times does it currently run?
2. What does this index cost every insert, and which query pays for it?

## Checklist

- [ ] Every foreign key column is indexed.
- [ ] Every window query's plan has no `USE TEMP B-TREE FOR ORDER BY`.
- [ ] Every endpoint has an asserted statement count in tests.
- [ ] No `SELECT` inside a loop over query results.
- [ ] Batch writes run in one transaction.
- [ ] `LEFT JOIN` used where children may be absent, with `COUNT(child.id)`.
- [ ] Pagination is keyset, not `OFFSET`, on large tables.
- [ ] `ANALYZE` runs after bulk loads.
- [ ] Indexes are justified by a query; unused ones are dropped.
- [ ] Plan assertions test shape, not full text.
- [ ] `python lesson_28.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

# 31. APPENDIX: THE SIX LINES IN FULL

For reference, the plans this lab actually printed:

```text
SEARCH u USING COVERING INDEX sqlite_autoindex_users_1 (email=?)
SCAN s
SEARCH s USING COVERING INDEX idx_sessions_user (user_id=?)

CO-ROUTINE (subquery-2)
SCAN sessions USING INDEX idx_sessions_user_day
USE TEMP B-TREE FOR LAST TERM OF ORDER BY

SEARCH events USING COVERING INDEX idx_events_kind (kind=?)
SEARCH events USING COVERING INDEX sqlite_autoindex_events_1 (payload=?)
```

Read them in order and you can predict all six measurements above before running a timer. That is
the skill this day is for.

---

<div align="center">

# THE PLAN TELLS YOU BEFORE THE TIMER DOES.

### Day 28 — Performance

*Fifteen seconds or ten milliseconds,
and the only difference is where the commit goes.*

</div>
