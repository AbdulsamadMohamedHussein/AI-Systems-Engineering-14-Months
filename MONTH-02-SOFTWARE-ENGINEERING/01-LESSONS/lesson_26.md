<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 26 — ADVANCED SQL

### CTEs · WINDOW FUNCTIONS · RECURSIVE CALENDARS

<img src="https://img.shields.io/badge/SQL-SQLITE-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-05_SQL_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_26-16A34A?style=for-the-badge" />

<br>

**6 QUERIES · 3 WINDOW NUMBERS FOR ONE QUESTION · 14 HAND-CHECKED RESULTS**

*A window function answers a question.
A wrong frame answers a different one.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why SQL Keeps Winning
3. Window Functions: the Anatomy
4. `PARTITION BY`, `ORDER BY`, Frame
5. Gap and Islands: Streaks
6. Running Totals
7. `RANK`, `DENSE_RANK`, `ROW_NUMBER`
8. `LAG` and `LEAD`
9. Frames: `ROWS` Versus `RANGE`
10. Two Mistakes in One Rolling Window
11. Aggregate Versus Window
12. CTEs: Naming a Step
13. CTE Versus Nested Subquery
14. CTE Versus Temporary Table
15. Recursive CTEs
16. The Calendar Table
17. Finding Missing Days
18. Beyond Streaks: Cohorts
19. What an ORM Cannot Express
20. NULL Semantics Inside Windows
21. Performance: Windows Need Sorts
22. Reading a Query Plan
23. Dialect Notes
24. Formatting SQL
25. Testing SQL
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

- Compute a streak of consecutive days with one query, and explain the island trick.
- Use `SUM`, `AVG`, `RANK`, `LAG` as window functions, and state which frame each needs.
- Explain why `ROWS` counts rows and `RANGE` counts values, and show the difference on real gaps.
- Rewrite nested subqueries as CTEs and measure the readability gain rather than asserting it.
- Build a calendar with a recursive CTE and use it to find missing days.
- Recognise the two ways a window query silently answers the wrong question.

---

# 2. WHY SQL KEEPS WINNING

Every few years someone reimplements SQL over documents, and every few years the relational
engine wins back the use case. The reason is not familiarity; it is that three operations are
extraordinarily hard to do in application code and trivial in SQL:

| Operation | In SQL | In application code |
|---|---|---|
| "consecutive days" | one window query | sort, loop, compare, handle gaps |
| "running total" | `SUM(...) OVER (...)` | a loop and a mutable accumulator |
| "top 3 per group" | `ROW_NUMBER()` + filter | group, sort each group, slice |

Today is about the third thing SQL gives you that an ORM does not: **the row can see its
neighbours**.

---

# 3. WINDOW FUNCTIONS: THE ANATOMY

```sql
SUM(s.minutes) OVER (
    PARTITION BY s.user_id
    ORDER BY s.day
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
)
```

Four parts, each with a job:

| Part | Answers |
|---|---|
| the function | what are we computing (`SUM`, `AVG`, `RANK`, `LAG`) |
| `PARTITION BY` | restart for each group |
| `ORDER BY` | in what order the rows see each other |
| the frame | which neighbours are included |

Without `OVER`, `SUM` collapses rows into one answer. With `OVER`, **every row keeps its identity
and gains a second value**: the aggregate over its window.

---

# 4. `PARTITION BY`, `ORDER BY`, FRAME

Three common confusions, resolved:

1. **`PARTITION BY` is not `GROUP BY`.** `GROUP BY` reduces; `PARTITION BY` annotates. You still
   get one output row per input row.
2. **`ORDER BY` inside `OVER` is not the query's `ORDER BY`.** The window's ordering decides who
   is "previous"; the outer one decides display order. They can differ, and often should.
3. **The frame has a default.** With `ORDER BY` present, the default frame is
   `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` — which is why a running total works
   without writing a frame, and why an `AVG` without an explicit frame surprises people.

Being explicit about the frame is not pedantry. §10 is entirely about what happens when you are
not.

---

# 5. GAP AND ISLANDS: STREAKS

The classic query, and the reason to care about windows:

```sql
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
```

```text
  Sam   5 day(s)
  Amir  3 day(s)
  Zoe   1 day(s)
```

The idea in one sentence: **within a run of consecutive days, `day − row_number` is constant**, so
grouping by that value turns "consecutive" into "same island".

Why the arithmetic works: consecutive days increase the date by 1 while `row_number` also increases
by 1, so the difference stays fixed. A gap increases the date by more than 1, so the difference
jumps — and a new island begins.

Note the `GROUP BY s.user_id, s.day`: a user with two sessions on one day must count as one day,
or the `row_number` arithmetic breaks and the streak is undercounted. **Deduplicate before
window functions, not after.**

---

# 6. RUNNING TOTALS

```sql
SUM(s.minutes) OVER (
    PARTITION BY s.user_id ORDER BY s.day
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
) AS running
```

```text
  2026-12-01  +30  → 30
  2026-12-02  +45  → 75
  2026-12-03  +20  → 95
  2026-12-04  +60  → 155
  2026-12-05  +15  → 170
  2026-12-08  +30  → 200
  2026-12-09  +50  → 250
```

Verified against hand arithmetic, which is the point: a running total is easy to write and easy to
get subtly wrong (missing `PARTITION`, wrong frame, ties ordered arbitrarily). The lab compares
against `[30, 75, 95, 155, 170, 200, 250]` computed by hand.

`UNBOUNDED PRECEDING` is the phrase to remember: "everything before me, then me".

---

# 7. `RANK`, `DENSE_RANK`, `ROW_NUMBER`

One tie, three different answers, measured at 20 minutes:

```text
   minutes  row_number   rank  dense  who
        50           1      1      1  Sam
        35           2      2      2  Amir
        30           3      3      3  Sam
        25           4      4      4  Zoe
        20           5      5      5  Sam
        20           6      5      5  Zoe
        15           7      7      6  Sam
        10           8      8      7  Amir
```

| Function | At the tie | After the tie | Answers |
|---|---|---|---|
| `ROW_NUMBER` | 5, 6 | 7 | "give me an arbitrary order" |
| `RANK` | 5, 5 | 7 | "who is better" (Olympic style) |
| `DENSE_RANK` | 5, 5 | 6 | "how many distinct levels" |

Choosing wrong is a silent product bug: paginate a leaderboard with `ROW_NUMBER` and two tied users
get different pages, so the same person appears twice or not at all across a page boundary.
`RANK` duplicates them; `DENSE_RANK` does not.

The lab's checks pin all three behaviours, because they differ only at the tie — which is exactly
the row your test data will not contain unless you put it there.

---

# 8. `LAG` AND `LEAD`

```sql
s.minutes - LAG(s.minutes) OVER (ORDER BY s.day) AS delta
```

```text
  2026-12-01   30  —
  2026-12-02   45  +15
  2026-12-03   20  -25
  ...
```

Two facts that trip people up:

1. **The first row's `LAG` is `NULL`, by definition.** Any arithmetic with it is `NULL`, not 0. If
   you want 0, write `COALESCE(..., 0)` — and then say in the query name that you did.
2. **`LAG` works on rows, not on days.** With a gap on 12-06 and 12-07, the "previous" row for
   12-08 is 12-05 — four days earlier. A `delta` label that reads as "day over day" is now a lie.

Point 2 is the thread that leads to the next section.

---

# 9. FRAMES: `ROWS` VERSUS `RANGE`

| Frame | Counts | `3 PRECEDING` means |
|---|---|---|
| `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW` | physical rows | the previous row, whatever its date |
| `RANGE BETWEEN ... PRECEDING` | value distance in the `ORDER BY` key | rows whose `ORDER BY` value is within that distance |
| a calendar join | actual days | the days that exist, including ones with no data |

`RANGE` with a numeric offset needs a numeric `ORDER BY` key. With dates stored as text, the
portable trick is to order by `julianday(day)` — an integer — and use
`RANGE BETWEEN 2 PRECEDING AND CURRENT ROW`, or to join a calendar (§16).

Whichever you choose, the decision is a **product** decision: "the last 3 sessions" and "the last 3
days" are different questions, and a missing day makes them different numbers.

---

# 10. TWO MISTAKES IN ONE ROLLING WINDOW

This section exists because my first version of the lab query was wrong, and the wrong version
looked fine.

Question: Sam's trailing 3-day average ending 2026-12-08.

```sql
-- mistake one: filtering inside the same query
SELECT day, minutes,
       AVG(minutes) OVER (ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
FROM sessions s JOIN users u ON u.id = s.user_id
WHERE u.name = 'Sam' AND day = '2026-12-08';
```

```text
  filter inside the query, then window      30.0   (frame saw 1 row)
  window first, filter outside              35.0   (3 rows: 60, 15, 30)
  trailing 3 calendar days, via a calendar  30.0   (only 12-08 exists)
```

Three numbers for one sentence, and each one is "correct" for a different sentence:

1. **`WHERE` runs before window functions.** Filtering `day = '2026-12-08'` inside the query leaves
   one row, so the frame has one row to average. The result is `30.0` — the day's own value. It is
   not an average of anything.
2. **Window first, filter outside** gives `35.0`: `(60 + 15 + 30) / 3` — the last three *sessions*,
   which span 12-04 to 12-08.
3. **The calendar version** gives `30.0`: only 12-08 falls in 12-06..12-08, so the "average over the
   last three days" is that single session.

And the third number is exactly what the first, broken query returned — **by luck**. Two different
mistakes agreeing is the most dangerous configuration in data work: it looks like confirmation.
The lab asserts both the equality and the fact that it is luck, so nobody mistakes it for a
correctness proof.

---

# 11. AGGREGATE VERSUS WINDOW

| | `GROUP BY` aggregate | Window function |
|---|---|---|
| Output rows | one per group | one per input row |
| Sees other rows | yes, all in the group | yes, the frame |
| Typical use | totals for a report | running values, ranks, deltas |
| Cannot be combined with | raw columns outside the group | — (they compose) |

You can have both in one query, and often do:

```sql
SELECT
    s.day,
    SUM(s.minutes) OVER (PARTITION BY s.user_id ORDER BY s.day) AS running,
    SUM(s.minutes) OVER ()                                     AS grand_total
FROM sessions s;
```

`OVER ()` — empty parentheses — means "the whole result set", which is how you compute a percentage
of total without a self-join.

---

# 12. CTEs: NAMING A STEP

```sql
WITH islands AS ( ... ),
     per_island AS ( ... )
SELECT ...
```

A CTE gives a subquery a name. That is all it does semantically — and it is worth a great deal:

- the query reads top-to-bottom as a sequence of steps;
- each step can be tested alone by running just its `SELECT`;
- the name documents intent (`islands`, not `t1`);
- the same CTE can be referenced twice without repeating the text.

The habit that makes SQL maintainable: **one CTE per step, named after what it produces, not after
what it selects.**

---

# 13. CTE VERSUS NESTED SUBQUERY

The lab runs the same running-total question both ways and compares:

```text
  identical results                True
  nesting depth, nested version    3
  nesting depth, CTE version       1
```

Identical results are the requirement — a rewrite that changes answers is a bug, not a
refactor. The measured difference is cognitive: three levels of nesting means the reader holds
three scopes at once.

The nested version also contains a correlated subquery, which is **quadratic**: for every outer row
it re-scans the inner table. The CTE version is a single window pass. On twelve rows the difference
is invisible; on twelve million it is the difference between a report and an outage (Day 28
measures this properly).

So the CTE is not just prettier — it is usually faster, for a structural reason.

---

# 14. CTE VERSUS TEMPORARY TABLE

| | CTE | Temp table |
|---|---|---|
| Lifetime | the statement | the session |
| Can be indexed | no | yes |
| Reusable across statements | no | yes |
| Visibility | the query | the connection |
| Cost | inlined or materialised by the planner | explicit write |

Rule: **CTE for readability and for one statement; a temp table when you need an index, statistics,
or to reuse the intermediate result.** In SQLite, CTEs are typically inlined, which is why the plan
matters more than the syntax.

---

# 15. RECURSIVE CTEs

```sql
WITH RECURSIVE calendar(day) AS (
    SELECT '2026-12-01'                        -- the seed
    UNION ALL
    SELECT date(day, '+1 day') FROM calendar    -- the step
    WHERE day < '2026-12-09'                    -- the stop
)
SELECT day FROM calendar;
```

Three parts, and forgetting the third is how you write an infinite loop:

1. **seed** — the starting row;
2. **step** — how to get the next row from the current one;
3. **stop** — the condition in `WHERE`, which the engine cannot infer.

Recursive CTEs are the right tool for: calendars, org charts, ancestry, bill-of-materials, and any
"walk until you cannot" problem. They are the wrong tool for a deep loop over millions of rows,
where the engine's iteration limit (SQLite: 1000 by default) will stop you.

---

# 16. THE CALENDAR TABLE

A calendar is the fix for every "missing period" problem, because it converts "absent" into "a row
with NULL":

```sql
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
```

```text
MISSING DAYS for Sam: 2026-12-06, 2026-12-07
```

Note the `AND s.user_id = 1` in the join condition rather than the `WHERE`. Putting it in `WHERE`
would turn the `LEFT JOIN` into an inner join and return nothing at all — Day 26's version of the
"one clause in the wrong place" lesson.

For production, materialise the calendar as a real table (one row per day, ten years forward). It
costs 3,650 rows and removes this CTE from every query that needs it.

---

# 17. FINDING MISSING DAYS

This is the same query with the filter removed, and it is the basis of a dozen product features:

- "you have not studied in 3 days" notifications;
- a heat map with empty squares;
- retention curves (Day 18's cohort analysis);
- data quality checks — a day with zero rows is either a holiday or an ETL failure, and you need to
  know which.

The general shape: **generate the complete domain, left join the data, filter the NULLs.** Any
question of the form "what is missing" becomes a query instead of a script.

---

# 18. BEYOND STREAKS: COHORTS

The same window machinery answers retention:

```sql
WITH first_seen AS (
    SELECT user_id, MIN(day) AS cohort FROM sessions GROUP BY user_id
),
activity AS (
    SELECT s.user_id, f.cohort,
           CAST(julianday(s.day) - julianday(f.cohort) AS INTEGER) AS day_number
    FROM sessions s JOIN first_seen f ON f.user_id = s.user_id
)
SELECT cohort, day_number, COUNT(DISTINCT user_id) AS active
FROM activity
GROUP BY cohort, day_number
ORDER BY cohort, day_number;
```

One CTE for "when did each user start", one for "how far from their start was each session", then a
plain group-by. Cohorts, funnels and streaks are the same three-step shape; once you see it, the
queries stop looking clever.

---

# 19. WHAT AN ORM CANNOT EXPRESS

| Feature | ORM reality |
|---|---|
| streak | a loop in application code, or raw SQL escape hatch |
| top-N per group | N+1 queries, or `ROW_NUMBER` in raw SQL |
| window frame | usually unsupported |
| recursive CTE | rarely supported |
| `EXPLAIN` | a separate tool |

The professional pattern: **let the ORM own CRUD and simple filters; write SQL for reporting and
analysis, and keep that SQL in version-controlled files with tests** (§25). The ORM is a
convenience for the 80% that is boring; it should not be the reason a report takes forty queries.

---

# 20. NULL SEMANTICS INSIDE WINDOWS

Three traps, in order of frequency:

1. **`LAG`/`LEAD` on the first/last row return `NULL`**, so any arithmetic with them is `NULL`.
2. **`ORDER BY` with ties is non-deterministic.** Two rows with the same `day` may be ordered either
   way, so a running total over them can differ between runs. Fix: add a tiebreaker
   (`ORDER BY day, id`).
3. **`PARTITION BY` treats `NULL` as one group**, which can silently merge "no user" rows.

Deterministic window results require a **total order**: always add a unique tiebreaker to the
`ORDER BY` inside `OVER`, exactly as you would for a pagination query.

---

# 21. PERFORMANCE: WINDOWS NEED SORTS

A window function is essentially: partition, sort, then a linear scan with the frame carried along.
So the cost is dominated by the sort, and the sort is what you index for.

Rules that follow:

- an index on `(user_id, day)` serves `PARTITION BY user_id ORDER BY day` directly;
- filtering **before** the window (in the CTE) is almost always faster than filtering after;
- a window over the whole table cannot use an index to reduce work — it must still sort everything;
- two windows with different `ORDER BY` need two sorts; sometimes a CTE plus a join beats one query
  with four windows.

Day 28 measures all of this with `EXPLAIN QUERY PLAN` and real timings.

---

# 22. READING A QUERY PLAN

```sql
EXPLAIN QUERY PLAN
SELECT ... ;
```

```text
SCAN sessions
USE TEMP B-TREE FOR ORDER BY
SEARCH users USING INTEGER PRIMARY KEY (rowid=?)
```

The three lines to recognise:

| Text | Means |
|---|---|
| `SCAN table` | reads every row — fine for a report, fatal in a loop |
| `SEARCH ... USING INDEX` | lookup by an index — what you want |
| `USE TEMP B-TREE FOR ORDER BY` | a sort that no index satisfied |
| `CO-ROUTINE` | a CTE being streamed rather than materialised |
| `MATERIALIZE` | a CTE copied into a temporary structure |

If a window query shows `USE TEMP B-TREE FOR ORDER BY` on a big table, the index you need is the one
that matches the window's `PARTITION BY` plus `ORDER BY`, in that order.

---

# 23. DIALECT NOTES

| Feature | SQLite | PostgreSQL |
|---|---|---|
| date arithmetic | `date(day, '+1 day')`, `julianday` | `day + interval '1 day'` |
| recursive CTE | `WITH RECURSIVE` | same |
| window frames | `ROWS`/`RANGE`/`GROUPS` | same, plus `EXCLUDE` |
| `FILTER` clause | supported | supported |
| ordered-set aggregates | limited | `percentile_cont` |
| strict typing | optional (`STRICT`) | always |

Two portability habits worth building now: **always name your CTEs**, and **never rely on implicit
ordering** — both survive any dialect. Date arithmetic never does, so isolate it.

---

# 24. FORMATTING SQL

```sql
WITH deduplicated AS (
    SELECT user_id, day, SUM(minutes) AS minutes
    FROM sessions
    GROUP BY user_id, day
),
islands AS (
    SELECT user_id, day,
           julianday(day) - ROW_NUMBER() OVER (
               PARTITION BY user_id ORDER BY day
           ) AS island
    FROM deduplicated
)
SELECT ...
```

Five rules that make SQL reviewable:

1. one CTE per step, comma at the end of the line, closing paren on its own line;
2. keywords uppercase, identifiers lowercase — the contrast is the syntax highlighting;
3. `PARTITION BY` / `ORDER BY` / frame on separate lines inside `OVER`;
4. never `SELECT *` in a CTE (the columns are part of the interface);
5. alias every table, and use the alias in every column reference.

A query is read far more often than written; formatting is not vanity.

---

# 25. TESTING SQL

SQL is code, so it gets the same treatment as Day 13:

| Test | What it catches |
|---|---|
| a query against a hand-built fixture | wrong frame, wrong join, wrong tie behaviour |
| hand-computed expected rows | the query answering a different question |
| a tie in the fixture | `RANK` vs `ROW_NUMBER` mistakes |
| a gap in the fixture | `ROWS` vs `RANGE` and calendar errors |
| an empty result test | `INNER` vs `LEFT` join mistakes |
| a property: totals match a `GROUP BY` | aggregate drift between two implementations |

The lab is exactly this: twelve hand-written rows, a gap, a tie, and fourteen hand-computed
expectations. Note that **the fixture contains the features the query must handle** — a gap and a
tie — because a fixture without them passes every version of the query.

---

# 26. THE LAB YOU RAN

`lesson_26.py` seeds the Day 25 schema, then runs six queries whose results are compared against
hand arithmetic.

```text
STREAKS: consecutive days, despite the gaps
  Sam   5 day(s)
  Amir  3 day(s)
  Zoe   1 day(s)

RUNNING TOTAL for Sam
  2026-12-01  +30  → 30
  2026-12-02  +45  → 75
  2026-12-03  +20  → 95
  2026-12-04  +60  → 155
  2026-12-05  +15  → 170
  2026-12-08  +30  → 200
  2026-12-09  +50  → 250

RANKING course 1: the tie at 20 minutes
   minutes  row_number   rank  dense  who
        20           5      5      5  Sam
        20           6      5      5  Zoe
        15           7      7      6  Sam

THE WINDOW TRAP: rows are not days, and WHERE runs first
  filter inside the query, then window      30.0   (frame saw 1 row)
  window first, filter outside              35.0   (3 rows: 60, 15, 30)
  trailing 3 calendar days, via a calendar  30.0   (only 12-08 exists)

MISSING DAYS for Sam: 2026-12-06, 2026-12-07

CTE VERSUS NESTED SUBQUERY
  identical results                True
  nesting depth, nested version    3
  nesting depth, CTE version       1

14/14 query checks passed
```

**The defect this lab actually contained, and it is the best lesson of the day.** My first version
of the rolling-window query put `AND day = '2026-12-08'` in the `WHERE` clause, and it returned
`30.0`. I had written the expectation as `22.5` from a mental model of "two preceding rows", so the
check failed — and the failure revealed two separate facts: `WHERE` runs before windows, so the
frame had one row; and the "correct" calendar answer for that day is also `30.0`, meaning my broken
query agreed with the right answer by luck.

Had I written the expectation *from the output* instead of from the question, the bug would have
been locked in as correct. That is why §25 says the expected rows must be hand-computed: a test
whose expectation comes from the implementation is a mirror, not a check.

**One fixture decision that mattered:** Sam's data has a gap (12-06, 12-07 missing) and course 1 has
a tie at 20 minutes. Without those two features, `ROWS` vs `RANGE` and `RANK` vs `DENSE_RANK` all
produce the same numbers, and the lab would pass while teaching nothing.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| filtering inside a windowed query | the frame collapses to the filter | window in a CTE, filter outside |
| `ROWS` when you meant days | off-by-gap averages | `RANGE` on `julianday`, or a calendar join |
| forgetting `PARTITION BY` | one global running total instead of per user | partition by the owner |
| `ROW_NUMBER` for a leaderboard | tied users duplicated or skipped on pages | `RANK` or `DENSE_RANK` |
| `LAG` treated as 0 | arithmetic silently `NULL` | `COALESCE`, and name the query for it |
| no tiebreaker in `OVER (ORDER BY ...)` | non-deterministic results between runs | add `, id` |
| correlated subquery for a running total | quadratic cost | window function |
| one giant nested query | unreviewable, untestable | one named CTE per step |
| recursive CTE without a stop condition | hangs until the iteration limit | always include `WHERE` |
| user filter in `WHERE` after a `LEFT JOIN` | turns it into an inner join; empty result | put it in the `ON` clause |
| expectations copied from output | the test becomes a mirror | hand-compute expected rows |

---

# 28. CHEAT SHEET

```sql
-- running total
SUM(x) OVER (PARTITION BY u ORDER BY day ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)

-- last 3 rows, versus last 3 days
AVG(x) OVER (ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)
AVG(x) OVER (ORDER BY julianday(day) RANGE BETWEEN 2 PRECEDING AND CURRENT ROW)

-- ranks
ROW_NUMBER() OVER (ORDER BY score DESC)   -- arbitrary tiebreak
RANK()       OVER (ORDER BY score DESC)   -- ties share, gaps after
DENSE_RANK() OVER (ORDER BY score DESC)   -- ties share, no gaps

-- yesterday's value
x - LAG(x) OVER (ORDER BY day)

-- consecutive days (islands)
julianday(day) - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day) AS island

-- a calendar
WITH RECURSIVE cal(day) AS (
    SELECT '2026-12-01'
    UNION ALL SELECT date(day, '+1 day') FROM cal WHERE day < '2026-12-31'
)
```

```text
windowing happens after WHERE and GROUP BY; filter before it, in a CTE
a frame counts rows unless you ask for values
every window needs a total order, or results change between runs
one CTE per step, named after what it produces
generate the full domain, left join the data, filter the NULLs
```

---

# 29. EXERCISES

1. **A streak with a twist.** Compute the longest streak of days with at least 30 minutes. (Hint:
   de-duplicate, then islands, then filter islands by average.)
2. **Top 2 per course.** Use `ROW_NUMBER` with a tiebreaker, then filter in an outer query. Confirm
   the tie behaves the way you decided it should.
3. **Fix a rolling window.** Take a "last 7 days" average written with `ROWS`, convert it to
   `RANGE` on `julianday`, and show both numbers for a day after a gap.
4. **Build a calendar table.** Create a real table of dates for three years. Rewrite the missing-days
   query against it and compare the plan.
5. **Retention.** Write the cohort query from §18 and explain the `day_number` column to someone.
6. **Prove the mirror.** Write an expectation from the output of a wrong query, then fix the query
   and watch the "correct" test fail. Keep the note.

---

# 30. ASSESSMENT

1. What does `PARTITION BY` do that `GROUP BY` does not?
2. Why is `julianday(day) - ROW_NUMBER()` constant within a run of consecutive days?
3. Which of `RANK`, `DENSE_RANK`, `ROW_NUMBER` would you use to paginate a leaderboard, and why?
4. What is `LAG`'s value on the first row, and what follows from that?
5. Why did `WHERE day = '2026-12-08'` inside the query return 30.0 instead of 35.0?
6. Why is a tiebreaker needed in `OVER (ORDER BY ...)`?
7. What does `ROWS BETWEEN 2 PRECEDING` count, and what can make that the wrong question?
8. Why does a correlated subquery for a running total scale badly?
9. What three parts must a recursive CTE have, and which one does the engine not infer?
10. Why must expected rows in a SQL test be hand-computed?

---

# 31. WHAT COMES NEXT

Day 27 — **Transactions, isolation and locking.**
The queries now answer correct questions about correct data. Tomorrow asks what happens when two
connections answer them at the same time: `BEGIN`, `COMMIT`, `ROLLBACK`, the isolation levels, and a
concurrency demonstration with real competing writers — including the lost update that SQLite
prevents and the one it does not.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a window keeps every row and adds a second value
GROUP BY reduces; PARTITION BY annotates
WHERE runs before windows; filter in a CTE, not in the same query
frames count rows unless you use RANGE or a calendar
every window needs a total order, so add a tiebreaker
RANK shares and gaps; DENSE_RANK shares only; ROW_NUMBER never shares
LAG is NULL on the first row, and NULL poisons arithmetic
islands: day minus row_number is constant inside a run
recursive CTE needs seed, step and stop
hand-compute the expectations, or the test is a mirror
```

## The Two Questions Before Writing a Window

1. Which rows should this row see — and is that a count of rows, or a span of time?
2. What breaks the tie, so the answer is the same on every run?

## Checklist

- [ ] Every `OVER` has an explicit `PARTITION BY` where it matters, and a tiebreaker.
- [ ] Every frame is explicit unless the default is exactly what I mean.
- [ ] Filters run in a CTE, before the window.
- [ ] Ties in the data are covered by a test.
- [ ] Gaps in the data are covered by a test.
- [ ] Ranks use the right function for the product question.
- [ ] Missing periods come from a generated calendar, not a loop.
- [ ] Recursive CTEs have a stop condition.
- [ ] Queries are one named CTE per step, no `SELECT *`.
- [ ] Expected rows were computed by hand.
- [ ] `python lesson_26.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# A WRONG FRAME ANSWERS A DIFFERENT QUESTION.

### Day 26 — CTEs and Window Functions

*Three numbers for one sentence.
Only one of them is the sentence you asked.*

</div>
