<div align="center">

<img src="https://img.shields.io/badge/MONTH_03-MATHEMATICS-7C3AED?style=for-the-badge" />

# DAY 05 — SYSTEMS OF EQUATIONS AND GAUSSIAN ELIMINATION

### FORWARD ELIMINATION · BACK SUBSTITUTION · LU · PIVOTING

<img src="https://img.shields.io/badge/LINEAR_ALGEBRA-SOLVERS-7C3AED?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-01-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-03-DAY_05-16A34A?style=for-the-badge" />

<br>

**HAND-WORKED THROUGHOUT · 3 SOLVERS · LU REUSE · NO CODE TODAY**

*Elimination is not one algorithm.
It is the instrument behind the inverse, the rank and the determinant.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What a Linear System Is
3. Three Geometries in Two Dimensions
4. Four Geometries in Three Dimensions
5. The Three Legal Row Operations
6. Why Row Operations Preserve the Solution Set
7. Forward Elimination
8. Back Substitution
9. A Complete 3×3, Worked by Hand
10. Reading the Result: Pivots Are the Whole Story
11. Pivoting: Choose the Largest
12. A Worked Example Where Naive Order Fails
13. What Pivoting Cannot Fix
14. LU Factorisation
15. Why Reuse Is the Point
16. Forward and Back Substitution with L and U
17. Permutations: PA = LU
18. The Cost of Elimination
19. Memory Is the Other Cost
20. Singular Systems: What Elimination Reports
21. Over- and Under-Determined Systems
22. Residual and Error Are Different
23. Elimination Is the Instrument Behind Day 03 and Day 04
24. Direct, Sparse and Iterative Solvers
25. Reading Elimination Code
26. Anti-Patterns
27. Cheat Sheet
28. Exercises, Worked by Hand
29. Assessment
30. What Comes Next
31. Why There Is No Script Today
32. Revision Notes + Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Solve a 3×3 system by hand with forward elimination and back substitution.
- State why the three row operations preserve the solution set exactly.
- Explain partial pivoting, and show on a small system what goes wrong without it.
- Write down `A = LU` for a worked example and say what the reuse buys.
- Give the operation count of elimination, and scale it to `n = 10, 100, 1000`.
- Predict whether a system has no solution, one, or infinitely many, from the pivots alone.

---

# 2. WHAT A LINEAR SYSTEM IS

$$Ax = b$$

Three readings, all of which you have now seen:

| Reading | Question it answers |
|---|---|
| rows | which point satisfies every equation at once? |
| columns | which combination of the columns makes `b`? |
| function | which input does the map `A` send to `b`? |

The **rows** reading is the one to hold today: each equation is a line (2-D), a plane (3-D), or a
hyperplane, and solving means **finding the intersection of all of them**.

---

# 3. THREE GEOMETRIES IN TWO DIMENSIONS

Two lines in the plane can only meet in three ways:

| Case | Rank picture | Solutions |
|---|---|---|
| they cross | `rank(A) = 2` | exactly one point |
| parallel, distinct | `rank(A) = 1`, inconsistent | none |
| the same line twice | `rank(A) = 1`, consistent | infinitely many (a line) |

Note that "infinitely many" is not a failure of arithmetic — it is the honest description of a system
with one redundant equation. Day 04 gave the algebra (`x = xₚ + t·n`); today gives the picture.

---

# 4. FOUR GEOMETRIES IN THREE DIMENSIONS

Three planes:

| Intersection | Rank | Solutions |
|---|---|---|
| a single point | 3 | one |
| a line | 2 | infinitely many (one free variable) |
| a plane (all three coincide) | 1 | infinitely many (two free variables) |
| empty (three parallel or two parallel + one crossing) | ≤ 2, inconsistent | none |

Which is why "3 equations, 3 unknowns" guarantees nothing: the count of equations is not the count of
information. **Rank is the count of information** (Day 04).

---

# 5. THE THREE LEGAL ROW OPERATIONS

1. **Swap** two rows.
2. **Multiply** a row by a non-zero constant.
3. **Add a multiple of one row to another.**

Each one is a transformation of the *equations*, not of the solution. If `x` satisfied the original
system, it satisfies the transformed one, and vice versa.

What you may **not** do: add a multiple of a *column* to another column (that changes the variables),
or multiply a row by zero (that destroys an equation).

---

# 6. WHY ROW OPERATIONS PRESERVE THE SOLUTION SET

Each operation is **invertible**, and that is the entire argument:

| Operation | Undo |
|---|---|
| swap rows `i, j` | swap them back |
| multiply row `i` by `c ≠ 0` | multiply by `1/c` |
| add `c × row i` to row `j` | subtract `c × row i` from row `j` |

So the transformed system has **exactly the same set of solutions** — not "similar", not "approximate".
This matters because it means elimination is a *proof*, not a heuristic: whatever we read off the
triangular form is true of the original system.

In matrix language, each operation is left-multiplication by an invertible matrix `E`, so
`Ex` satisfying `EAx = Eb` is equivalent to `x` satisfying `Ax = b`.

---

# 7. FORWARD ELIMINATION

Goal: turn `A` into an upper-triangular `U`, so the last equation has one unknown, the second-last
has two, and so on.

For each column `k` from 1 to `n−1`:

```text
  choose a pivot row in column k          (partial pivoting, section 11)
  for every row i below it:
      m = A[i][k] / A[k][k]               the multiplier
      row i  <-  row i  -  m * row k      which zeroes A[i][k]
```

The multipliers `m` are not waste: they are exactly the entries of `L` (§14).

The work is `O(n³)`, and the constant is small: about `n³/3` multiply-adds, because the loops shrink
(`n³/3 − n/3` to be exact).

---

# 8. BACK SUBSTITUTION

From the triangular system, solve from the bottom up:

```text
  x[n] = b[n] / U[n][n]
  for i = n-1 down to 1:
      x[i] = ( b[i] - sum over j > i of U[i][j] * x[j] ) / U[i][i]
```

Cost: `O(n²)` — an order cheaper than the elimination that produced `U`. Which is why the expensive
part is done once and the cheap part repeated (§15).

The division by `U[i][i]` is where a zero pivot becomes visible: **a zero on the diagonal of `U` means
the system has no unique solution**, and the algorithm must say so rather than divide (Day 03's pivot
floor).

---

# 9. A COMPLETE 3×3, WORKED BY HAND

Solve:

$$2x + y - z = 8, \qquad -3x - y + 2z = -11, \qquad -2x + y + 2z = -3$$

**Step 0 — write the augmented matrix**

```text
[  2   1  -1 |   8 ]
[ -3  -1   2 | -11 ]
[ -2   1   2 |  -3 ]
```

**Step 1 — pivot on column 1.** The largest absolute value in column 1 is `3` (row 2), so swap rows
1 and 2:

```text
[ -3  -1   2 | -11 ]
[  2   1  -1 |   8 ]
[ -2   1   2 |  -3 ]
```

**Step 2 — eliminate column 1.**
Multipliers: `m21 = 2/(−3) = −2/3`, `m31 = (−2)/(−3) = 2/3`.

`R2 ← R2 − m21·R1 = R2 + (2/3)R1`
→ `(0, 1 − 2/3, −1 + 4/3 | 8 − 22/3)` = `(0, 1/3, 1/3 | 2/3)`

`R3 ← R3 − m31·R1 = R3 − (2/3)R1`
→ `(0, 1 + 2/3, 2 − 4/3 | −3 + 22/3)` = `(0, 5/3, 2/3 | 13/3)`

```text
[ -3  -1    2  | -11  ]
[  0  1/3  1/3 |  2/3 ]
[  0  5/3  2/3 | 13/3 ]
```

**Step 3 — pivot on column 2.** Largest is `5/3` (row 3), so swap rows 2 and 3:

```text
[ -3  -1    2  | -11  ]
[  0  5/3  2/3 | 13/3 ]
[  0  1/3  1/3 |  2/3 ]
```

**Step 4 — eliminate column 2.** `m32 = (1/3)/(5/3) = 1/5`.

`R3 ← R3 − (1/5)R2`
→ z coefficient: `1/3 − (1/5)(2/3) = 1/3 − 2/15 = 3/15 = 1/5`
→ right side: `2/3 − (1/5)(13/3) = 10/15 − 13/15 = −1/5`

```text
[ -3  -1    2  | -11  ]
[  0  5/3  2/3 | 13/3 ]
[  0   0   1/5 |  -1/5 ]
```

**Step 5 — back substitution.**

Row 3: `z/5 = −1/5` → `z = −1`.
Row 2: `(5/3)y + (2/3)(−1) = 13/3` → `(5/3)y = 15/3` → `y = 3`.
Row 1: `−3x − 3 + 2(−1) = −11` → `−3x = −6` → `x = 2`.

**Step 6 — verify by substitution into the original three equations.**

`2(2) + 3 − (−1) = 8` ✓   `−3(2) − 3 + 2(−1) = −11` ✓   `−2(2) + 3 + 2(−1) = −3` ✓

The solution is `(2, 3, −1)`.

*This example is worth keeping exactly as it happened: the first hand pass had a sign slip in the
third row's z coefficient (`2 − 4/3` written as `2 + 4/3`, giving `10/3`), which produced the wrong
system and the wrong answer `(18/5, 7/5, 3/5)`. Nothing about that wrong answer looked wrong — the
arithmetic was self-consistent all the way to the end. **Step 6 is what caught it, and step 6 is the
only step that touches the original problem.***

---

# 10. READING THE RESULT: PIVOTS ARE THE WHOLE STORY

| What you see in `U` | Meaning |
|---|---|
| `n` non-zero pivots | unique solution, `rank = n` |
| a zero pivot, consistent right-hand side | infinitely many solutions; a free variable |
| a zero pivot, inconsistent right-hand side | no solution |
| a pivot below the tolerance | treat as zero (Day 04's decision) |

You never need to compute the determinant or the rank separately: **the diagonal of `U` is the
determinant** (up to sign from the swaps) and **the number of non-zero pivots is the rank** (Day 03,
Day 04). One elimination, three answers.

A check that is worth running once, because it catches sign errors in `det` immediately: §9 and §14
eliminate **the same matrix in two different pivot orders**, and both must give the same determinant.

| Run | Pivots | Swaps | `det = (−1)^swaps · ∏pivots` |
|---|---|---|---|
| §9 (pivot −3 first) | `−3, 5/3, 1/5` | 2 | `−1` |
| §14 (pivot 2 first) | `2, 2, 0.25` | 1 | `−1` |

Two different factorisations, one determinant. Anything else would mean one of the two runs has an
arithmetic error — which is exactly how the error in §9 was found.

---

# 11. PIVOTING: CHOOSE THE LARGEST

At step `k`, do not use `A[k][k]`. Use `max |A[i][k]|` over `i ≥ k`, and swap it into place.

Why: the multiplier `m = A[i][k]/A[k][k]` is the amplification factor for everything that row will
contribute. A tiny pivot makes `m` enormous, and every subsequent subtraction cancels most of the
available digits.

Three strategies:

| Strategy | Multipliers bounded by | Cost |
|---|---|---|
| none | unbounded | fastest, unusable in general |
| **partial** (rows only) | 1 | negligible extra work — the standard |
| complete (rows and columns) | 1, and better error bounds | `O(n³)` search, rarely used |

Only partial pivoting is in everyday use: it costs almost nothing and buys almost all of the stability.

---

# 12. A WORKED EXAMPLE WHERE NAIVE ORDER FAILS

Solve with `ε = 1e-20`:

$$\varepsilon x + y = 1, \qquad x + y = 2$$

**Exact solution.** From the second, `y = 2 − x`. Substituting: `εx + 2 − x = 1` → `x(1 − ε) = 1` →
`x = 1/(1−ε) ≈ 1.000…`, `y = 2 − x ≈ 1.000…`. So the true answer is **`(1, 1)`**.

**Naive elimination.** `m = 1/ε = 1e20`.

```text
  row 2  <-  row 2 - 1e20 * row 1
  y coefficient:  1 - 1e20  ->  -1e20     (the 1 is lost: 1 - 1e20 == -1e20 in float64)
  right side:     2 - 1e20  ->  -1e20     (same loss)
```

Then `y = (−1e20)/(−1e20) = 1`, and back substitution gives `x = (1 − y)/ε = 0/ε = 0`.

**Answer: `(0, 1)`. True answer: `(1, 1)`. The error is 100% in `x`, and no warning is produced.**

**Pivoting on the same system.** Swap the rows first:

```text
[ 1     1 |  2 ]
[ 1e-20 1 |  1 ]
```

Now `m = 1e-20`, and `row 2 ← row 2 − 1e-20·row 1` gives `y` coefficient `1 − 1e-20`, which rounds to
`1` — nothing is lost, because the two terms differ in scale by exactly the amount that survives
subtraction. Back substitution: `y = 1`, `x = 2 − 1 = 1`. Correct.

Three lessons from eight lines of arithmetic:

1. **the failure is silent.** A wrong answer with a small residual (§22) is the normal shape of
   numerical bugs;
2. **the fix costs one comparison per column**;
3. **`1 − 1e20 == −1e20`** is not a rounding curiosity — it is the arithmetic of a fixed 53-bit
   mantissa, and it is why "mathematically equivalent" and "computationally equivalent" are different
   sentences.

---

# 13. WHAT PIVOTING CANNOT FIX

Pivoting makes the errors in elimination **as small as the conditioning allows**. It does not change
the conditioning (Day 03, §21):

- if `κ(A) = 1e12`, you keep about 4 digits — with or without pivoting;
- if `κ(A) = 1e17`, you keep none, and the answer is noise that satisfies the equations.

Which is why the honest report of a solver is not "solved" but "solved, with a residual of X and a
condition estimate of Y".

---

# 14. LU FACTORISATION

Elimination, recorded:

$$A = LU$$

- `L` is **lower triangular with ones on the diagonal** — the multipliers, in the order they were used;
- `U` is the upper-triangular result.

Worked from §9's system (with the row swap applied as a permutation, §17):

```text
A (rows 2 and 3 swapped)      L                  U
[  2   1  -1 ]            [ 1    0     0 ]   [ 2  1   -1 ]
[ -2   1   2 ]            [-1    1     0 ]   [ 0  2    1 ]
[ -3  -1   2 ]            [-1.5  0.25  1 ]   [ 0  0   0.25 ]
```

Check the second row of the product: `−1·(2,1,−1) + 1·(0,2,1) = (−2,1,2)` ✓ — the second row of the
swapped `A`. Third: `−1.5·(2,1,−1) + 0.25·(0,2,1) + (0,0,0.25) = (−3,−1,2)` ✓.

The multipliers are `−1`, `−1.5`, `0.25` — the same numbers that appeared during elimination. **`L` is
a receipt.**

---

# 15. WHY REUSE IS THE POINT

Solving `Ax = b` in two stages:

| Stage | Cost | When |
|---|---|---|
| factorise `A = LU` | `~n³/3` | once per matrix |
| solve `Ly = b`, then `Ux = y` | `~2n²` | per right-hand side |

For one right-hand side, this is the same cost as elimination on the augmented matrix — and slightly
more code. For `m` right-hand sides it is the difference between `m·n³/3` and `n³/3 + m·2n²`.

That is Day 03's measurement explained: the inverse route won at `m = 100, n = 30` because **it
amortised a factorisation** — and LU does the same thing with better accuracy, because it never forms
`A⁻¹`.

| Task | Right tool |
|---|---|
| one solve | elimination on `[A|b]` |
| a few solves, same `A` | `LU` once, then two substitutions each |
| many solves, same `A` | `LU` once (this is what `A⁻¹b` was pretending to be) |
| `A` symmetric positive definite | Cholesky (Day 09): half the work, and no pivoting needed |

---

# 16. FORWARD AND BACK SUBSTITUTION WITH L AND U

Given `A = LU` and a right-hand side `b`:

1. **forward**: solve `Ly = b` — top down, because `L` is lower triangular with unit diagonal, so
   `y[i] = b[i] − Σ_{j<i} L[i][j]·y[j]`, no division needed;
2. **backward**: solve `Ux = y` — bottom up, dividing by the pivots.

Worked on §9's numbers (`Pb = (8, −3, −11)` after the same row swap):

```text
  y1 = 8
  y2 = -3 - (-1)(8)            = 5
  y3 = -11 - (-1.5)(8) - 0.25(5) = -0.25
```

which is exactly the transformed right-hand side from the elimination — as it must be.

Back: `0.25z = −0.25` → `z = −1`; `2y + z = 5` → `y = 3`; `2x + y − z = 8` → `x = 2`.

This is §9's system solved again, with rows 2 and 3 swapped first — the same answer by a different
route. The factorisation is about `A`, and `A` does not care how you ordered the equations.

---

# 17. PERMUTATIONS: PA = LU

With pivoting, the factorisation is of a **row-permuted** matrix:

$$PA = LU$$

where `P` is a permutation matrix — the identity with some rows swapped. `P` is **orthogonal** and
`P⁻¹ = Pᵀ` (Day 03, §12), so `A = PᵀLU`, and solving is:

$$Ax = b \iff LUx = Pb$$

which is why the right-hand side must be permuted **the same way the rows were**. Forgetting `P` is
the most common bug in hand-written LU code: the factorisation is right and every answer is wrong.

In practice `P` is stored as a list of row indices — an `int8` array — not as a matrix.

---

# 18. THE COST OF ELIMINATION

| `n` | `n³/3` multiply-adds | Feasible? |
|---|---|---|
| 10 | 333 | trivially |
| 100 | 333,333 | milliseconds |
| 1,000 | 3.3 × 10⁸ | about a second in optimised code |
| 10,000 | 3.3 × 10¹¹ | minutes, and 800 MB for the matrix |
| 1,000,000 | 3.3 × 10¹⁷ | **never** — 8 TB of memory alone |

Three consequences that shape real system design:

1. **`n³` is the wall.** Doubling the number of variables multiplies the work by eight;
2. **memory grows as `n²`**, and for dense problems memory usually binds first;
3. **structure is the only escape** — sparsity (§24), low rank (Day 10), or never forming the matrix
   at all (matrix-free methods).

In Python, each of those multiply-adds is roughly 50–100× slower than in a compiled loop, which is why
"just use NumPy" is the correct advice for anything above `n ≈ 50`.

---

# 19. MEMORY IS THE OTHER COST

A dense `n × n` matrix of float64:

| `n` | Size |
|---|---|
| 1,000 | 8 MB |
| 10,000 | 800 MB |
| 100,000 | 80 GB |

LU in place needs `n²` (it overwrites `A`), which is why library solvers are **in-place**: the call
looks like it returns one array, but it destroys the input.

Two practical notes:

1. **copy `A` before factorising** if you still need it — a very common source of "the solver changed
   my data" bugs;
2. **sparse matrices store `O(nnz)`**, and a 10⁶ × 10⁶ matrix with 5 non-zeros per row is `40 MB`, not
   terrabytes. Which is why the same problem is either impossible or routine depending on the data
   structure chosen.

---

# 20. SINGULAR SYSTEMS: WHAT ELIMINATION REPORTS

```text
  a zero pivot in column k
    -> if the right-hand side is consistent there:  free variable, infinitely many
    -> if it is not consistent:                     no solution
```

Elimination does not fail on a singular system — it **reveals** it, and the reveal is more informative
than the determinant:

| Output | Read as |
|---|---|
| zero pivot, zeros to its right and zero on the right-hand side | free variable |
| zero pivot, zeros to its right, non-zero right-hand side | inconsistency |
| zero pivot, non-zero entry to its right | a column swap is needed before you can conclude |

The third row is why "zero on the diagonal of `U`" is not by itself a verdict in a hand-written
implementation: without column pivoting, a singular matrix can hide its structure. Production
factorisations use `PA = LU` and read the rank off `U`.

---

# 21. OVER- AND UNDER-DETERMINED SYSTEMS

| Shape | `rank` | Situation | Tool |
|---|---|---|---|
| `m = n`, full rank | `n` | one solution | elimination (§7) |
| `m > n` (tall, full column rank) | `n` | no exact solution; the best fit | least squares (Day 06) |
| `m > n`, deficient | `< n` | infinitely many fits | ridge / QR with pivoting |
| `m < n` (wide) | `≤ m` | infinitely many exact solutions | minimum-norm solution |

Elimination handles the first row; the others need the next lesson's machinery. But the diagnosis is
always elimination's: compute pivots, compare to `n`, decide.

---

# 22. RESIDUAL AND ERROR ARE DIFFERENT

$$r = b - A\hat{x} \qquad e = x - \hat{x}$$

| Quantity | What it measures | Available in practice? |
|---|---|---|
| residual `‖r‖` | did the computed `x` satisfy the equations | yes |
| error `‖e‖` | how far from the true answer | no — you do not know `x` |
| bound | `‖e‖/‖x‖ ≲ κ(A)·‖r‖/‖b‖` | yes, with a condition estimate |

Day 03 measured the pathological case: for `[[1,1],[1,1+1e-9]]`, a residual of exactly zero coexisted
with a 1e9 amplification of the input noise. **A zero residual means the equations were satisfied, not
that the answer is right.**

So the honest output of a solver is a triple: the solution, the residual, and a condition estimate.

---

# 23. ELIMINATION IS THE INSTRUMENT BEHIND DAY 03 AND DAY 04

| Yesterday's concept | Today's mechanism |
|---|---|
| determinant = signed product of pivots | the pivots are `U`'s diagonal |
| rank = number of non-zero pivots | the pivots are `U`'s diagonal |
| inverse by `[A \| I]` | `n` right-hand sides at once |
| pivot floor `1e-12` | the tolerance in §11 |
| `(AB)⁻¹ = B⁻¹A⁻¹` | two factorisations, reversed substitutions |
| consistent / unique / infinite | read off `U` and the transformed right-hand side |

Which is the point of putting this lesson in the middle of Week 1: **one algorithm, four answers**, and
the rest of the month is variations on it.

---

# 24. DIRECT, SPARSE AND ITERATIVE SOLVERS

Three families, chosen by the structure of `A`, not by taste:

| Family | Cost | Use when |
|---|---|---|
| dense direct (`LU`, Cholesky) | `n³/3` | `n` up to a few thousand, dense `A` |
| sparse direct | `O(nnz · fill)` | banded, block, or graph-like `A` |
| iterative (CG, GMRES, multigrid) | `O(nnz · iterations)` | very large, sparse, and a good preconditioner exists |

The decision rule that works in practice:

1. is `A` sparse? if not and `n` is large, you have a modelling problem, not a solver problem;
2. is `A` symmetric positive definite? then Cholesky, which halves the work and never needs pivoting;
3. do you need many right-hand sides? factorise once (§15);
4. if iterative, does it converge, and how do you know? — the residual curve is the evidence.

---

# 25. READING ELIMINATION CODE

Five things to check in any hand-written solver:

1. **is there pivoting?** A `A[k][k]` with no `max(...)` is a bug waiting for the wrong data;
2. **is the tolerance scaled?** `1e-12` absolute is meaningless for a matrix in the thousands;
3. **is `P` applied to `b`?** Since `PA = LU`, the right-hand side must be permuted too;
4. **is the input mutated?** In-place elimination destroys `A`; callers rarely expect it;
5. **is the residual computed?** A solver that returns a vector and no residual cannot be audited.

Every one of these is checkable by reading; none is checkable by testing a single example.

---

# 26. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| eliminating without pivoting | silent 100% errors on bad data | partial pivoting, always |
| `det == 0` as the singularity test | underflow, scale sensitivity | read the pivots |
| forgetting to permute `b` | all answers wrong, no error raised | `PA = LU`, then `Pb` |
| re-factorising inside a loop | `m·n³/3` instead of `n³/3` | factorise once |
| assuming the solver did not touch `A` | mystery corruption | copy, or read the docs |
| dividing by a pivot without a floor | `inf`/`nan` propagation | tolerance, scaled to `‖A‖` |
| testing a solver on one friendly example | pivoting bugs invisible | include a `1e-20` pivot case |
| reporting success without a residual | an unauditable claim | return the residual |
| dense storage for a sparse problem | 8 TB instead of 40 MB | choose the data structure |
| trusting `n` equations to mean `n` pieces of information | singular systems solved "successfully" | check the pivots |

---

# 27. CHEAT SHEET

```text
  FORWARD ELIMINATION            BACK SUBSTITUTION
  for k = 1..n-1                 for i = n..1
    pivot = max |A[i][k]|          x[i] = ( b[i] - sum_{j>i} U[i][j] x[j] ) / U[i][i]
    swap rows
    for i = k+1..n
      m = A[i][k] / A[k][k]
      row i -= m * row k
```

```text
A = LU                 L: unit lower triangular, the multipliers
PA = LU                with pivoting; P^-1 = P^T
Ax = b  <=>  LUx = Pb

cost:  eliminate n^3/3      substitute 2n^2      each extra b: 2n^2
memory: n^2 float64 = 8n^2 bytes

pivots of U tell you:  n non-zero -> unique
                       zero + consistent -> infinitely many
                       zero + inconsistent -> none

|pivot| <= tol  ->  treat as zero, and say what tol is
residual r = b - Ax  measures the equation, not the answer
```

---

# 28. EXERCISES, WORKED BY HAND

1. **A fresh 3×3.** Solve by elimination, then verify by substitution:

   `x + y = 3`, `y + z = 5`, `x + 2z = 7`.
   The answer is `(1, 2, 3)` and the determinant is `3`, so the solution is unique; note where a
   swap is needed in column 2. Then try the tempting variant `x + 2y + 3z = 14`, `2x − y + z = 3`,
   `−x + 3y + 2z = 11`: it also has `(1, 2, 3)` as a solution, its determinant is `0`, and `(1,2,3)`
   is therefore **not** the only one — an exercise in noticing that a verified solution is not a
   proven unique one.

2. **A near-singular pair.** For `ε = 1e-8`, solve `εx + y = 1`, `x + y = 2` twice: without pivoting
   and with it. Compute the exact answer with fractions and report both relative errors.

3. **Write `A = LU`** for `A = [[4,3],[6,3]]`. Verify by multiplying, then solve `Ax = (10,12)` in two
   substitutions.

4. **Three planes.** Give one example each of three planes meeting in a point, a line, and not at all.
   For each, state the rank of the coefficient matrix and the augmented matrix.

5. **Cost.** How many multiply-adds for `n = 500`? How long at 1 ns per operation? How much memory for
   the matrix?

6. **Find the silent bug.** Take any hand-written elimination you can find (a tutorial, a colleague's
   notebook) and list which of §25's five items it violates.

---

# 29. ASSESSMENT

1. What are the three legal row operations, and why is each reversible?
2. Why does reversibility imply the solution set is unchanged?
3. Describe forward elimination and back substitution in one sentence each.
4. In the worked example, which pivot was chosen in column 1, and why?
5. What exactly is lost in `1 − 1e20`, and why does pivoting avoid it?
6. What does `L` store, and where do those numbers come from?
7. Why must `b` be permuted when the rows were?
8. Give the operation count for elimination, and one reason it matters at `n = 10⁶`.
9. How do the pivots of `U` tell you none / one / infinitely many solutions?
10. Why is a zero residual not evidence that the answer is correct?

---

# 30. WHAT COMES NEXT

Day 06 — **Projections and least squares.**
Most real systems are tall: more equations than unknowns, no exact solution. Tomorrow builds the
answer — `x` that minimises `‖Ax − b‖` — as a **projection onto the column space**, and solves it with
QR rather than the normal equations, for the reason Day 04 §17 gave: the condition number squares.

---

# 31. WHY THERE IS NO SCRIPT TODAY

Every other day in this month ships a runnable script that asserts its own numbers. Day 05 does not,
by request, and the honest accounting is:

- **what is lost** — the numbers in §9, §12, §14 and §16 are worked by hand, so they are *derivations*
  rather than *measurements*. They are still checkable: every one is verified by substitution, and two
  of them (§9, §14) disagree with the tidy answer I expected, which is why they are written as they
  came out;
- **what is kept** — nothing here depends on the missing script: elimination is already implemented in
  `lesson_03.py` (`_eliminate`, used by `inverse`, `determinant`, `solve`) and in `lesson_04.py`
  (`rref`). Both are executed by CI, and both would fail if the algorithm in this lesson were wrong;
- **what a reader should do** — implement `lu(A)` against §14's numbers. If your factors reproduce the
  product in that section, your implementation agrees with this text.

A lesson without a script is a lesson with one fewer proof. It is stated here rather than glossed over,
because the whole month's claim is that **claims are checkable** — including this one.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
row operations are invertible, so the solution set is unchanged
forward elimination makes U; back substitution reads x from the bottom
pivot on the largest absolute value in the column, always
L stores the multipliers; U is the result; PA = LU when rows were swapped
permute b the same way you permuted the rows
one factorisation, many right-hand sides: n^3/3 once, 2n^2 each
cost is n^3/3 multiply-adds and n^2 memory: doubling n costs 8x
pivots of U give rank, determinant and the solution count at once
a small pivot must be compared with a scaled tolerance, and said out loud
a small residual does not mean a correct answer
```

## The Two Questions Before Solving

1. Is the pivot strategy partial, and is the tolerance stated?
2. Will this matrix be solved more than once? If so, factorise.

## Checklist

- [ ] The system is written in augmented form before any arithmetic.
- [ ] A pivot is chosen per column, by largest absolute value.
- [ ] Multipliers are recorded, not discarded.
- [ ] The right-hand side is permuted with the rows.
- [ ] The answer is verified by substituting into every original equation.
- [ ] A zero or tiny pivot is treated as a decision, with a stated tolerance.
- [ ] The operation count is known before the matrix is built.
- [ ] Memory is considered: `8n²` bytes for a dense `n × n` float64 matrix.
- [ ] A residual is reported alongside any solution.
- [ ] Reuse is checked: one factorisation, or one per iteration?
- [ ] Month 02 still passes: `lesson_03.py` and `lesson_04.py` exit 0 in CI.
- [ ] README banner reads `DAY 05 OF 30`.

---

<div align="center">

# ONE ALGORITHM, FOUR ANSWERS.

### Day 05 — Systems and Gaussian Elimination

*Pivots give you the rank, the determinant, the inverse and the solution.
Ask for all four, and check the answer.*

</div>
