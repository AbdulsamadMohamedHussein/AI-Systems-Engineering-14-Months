<div align="center">

<img src="https://img.shields.io/badge/MONTH_03-MATHEMATICS-7C3AED?style=for-the-badge" />

# DAY 04 — SPAN, BASIS, INDEPENDENCE, RANK

### HOW MUCH INFORMATION DOES A MATRIX KEEP?

<img src="https://img.shields.io/badge/LINEAR_ALGEBRA-RANK-7C3AED?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-01-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-03-DAY_04-16A34A?style=for-the-badge" />

<br>

**32 CHECKS · 1 TOLERANCE · 3 SOLUTION SETS · 0 LIBRARIES**

*Rank is how much information the matrix keeps.
Nullity is what it throws away.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What Rank Measures
3. Elimination as an Instrument
4. Pivot Columns Are the Independent Ones
5. Rank Invariants
6. Rank + Nullity = Number of Columns
7. The Nullspace Is the Loss
8. What a Basis Is
9. Coordinates Depend on the Basis
10. Independence: Three Equivalent Tests
11. Span: What a Set Reaches
12. Consistency: rank(A) Versus rank([A|b])
13. None, One, or Infinitely Many
14. The Solution Family
15. Redundant Features in Real Data
16. Multi-Collinearity
17. rank(X) = rank(XᵀX), and Why That Matters
18. The Rank of a Product
19. Low Rank Is Compression
20. Rank Is a Decision
21. Rank Deficiency in Machine Learning
22. This Explains Yesterday's Refusals
23. The Cost of Computing Rank
24. Reading Rank-Deficient Code
25. Testing Rank Claims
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

- Compute rank by elimination, and state the four things it is equal to.
- Produce a nullspace basis, and verify it is annihilated exactly.
- Decide whether `b` is in the span of `A`, and whether the solution is unique.
- Explain why a dependent feature is a real bug, not a curiosity.
- Show that rank is a *decision* about tolerance, with a matrix that gives two answers.

---

# 2. WHAT RANK MEASURES

$$\operatorname{rank}(A) = \text{the number of independent columns of } A$$

Five statements, all the same fact:

| Statement | Meaning |
|---|---|
| rank = number of independent columns | redundancy among features |
| rank = dimension of the column space | how much of the output space is reachable |
| rank = dimension of the row space | the same number, by a theorem |
| rank = number of non-zero pivots | the computational definition |
| rank = number of non-zero singular values | the numerically honest definition (Day 10) |

And its complement:

$$\underbrace{\operatorname{rank}(A)}_{\text{kept}} + \underbrace{\operatorname{nullity}(A)}_{\text{destroyed}} = \text{number of columns}$$

**A matrix can only lose information.** Rank counts what survived.

---

# 3. ELIMINATION AS AN INSTRUMENT

`rref` reduces to reduced row echelon form and reports the pivot columns:

```python
def rref(a):
    reduced, pivots, row = [list(r) for r in a], [], 0
    for column in range(columns):
        best = max(range(row, rows), key=lambda i: abs(reduced[i][column]))
        if abs(reduced[best][column]) <= tolerance_for(a):
            continue                      # no pivot here: this column is dependent
        ... normalise and eliminate ...
        pivots.append(column)
        row += 1
    return reduced, pivots
```

Two details that carry weight:

- **`continue` instead of raising.** Yesterday's `inverse` refuses when a pivot vanishes; today's `rref` *records* it, because the vanishing is the answer, not an error.
- **the tolerance scales with the matrix** (`1e-9 · max|A|`), so the same rule applies to features measured in thousands and in fractions.

---

# 4. PIVOT COLUMNS ARE THE INDEPENDENT ONES

```text
  identity 3x3              3
  [[1,2],[2,4]]             1   (row 2 is 2 x row 1)
  zero matrix               0
  [[1,2,3],[2,4,6]]         1
  diag(5, 0, 2)             2   (a zero loses one dimension)
  a 3x4 with a zero row     2
```

The pivot *positions*, not just the count, tell you which columns to keep. For the 3×4 matrix
`[[1,0,2,1],[0,1,3,1],[0,0,0,0]]` the pivots are columns 0 and 1 — so **columns 2 and 3 are
combinations of them**, and a model using all four has two redundant inputs.

This is the practical output of a rank computation: not a number, a **shortlist**.

---

# 5. RANK INVARIANTS

```text
  row rank == column rank   (2, 2)
  scaling rows by 1e9       1   (rank is scale-free)
```

| Invariant | Statement |
|---|---|
| transpose | `rank(Aᵀ) = rank(A)` — row rank equals column rank |
| scaling | `rank(cA) = rank(A)` for `c ≠ 0` |
| multiplication | `rank(AB) ≤ min(rank A, rank B)` |
| invertible factors | `rank(P A Q) = rank(A)` for invertible `P, Q` |
| addition | `|rank(A) − rank(B)| ≤ rank(A+B) ≤ rank(A) + rank(B)` |

Row rank = column rank is not obvious and is the theorem that makes "rank" well defined at all. The
scale invariance is what separates rank from the determinant: multiplying a row by `1e9` changes
`det` by `1e9` and changes `rank` not at all.

---

# 6. RANK + NULLITY = NUMBER OF COLUMNS

```text
  identity 3     rank 3, nullity 0, total 3
  dependent 2x2  rank 1, nullity 1, total 2
  wide 3x4       rank 2, nullity 2, total 4
```

The rank–nullity theorem, and the most useful inequality in linear algebra: **the columns are either
independent or there is a non-trivial combination of them that vanishes.** Every column is either
carrying new information or is a combination of the others; there is no third case.

Consequence for data: if `rank(X) = r < n` (fewer independent rows than columns), then some direction
in feature space is invisible — and an infinite set of parameter vectors gives identical predictions
(Day 06's least squares, Day 09's positive definiteness).

---

# 7. THE NULLSPACE IS THE LOSS

```text
  nullspace of [[1,2],[2,4]]  ['(-2.0000, 1.0000)']
  A times that vector         (0.0000, 0.0000)   (destroyed)
```

The nullspace is every `v` with `Av = 0` — the directions the matrix cannot see. Computing it from
`rref` is mechanical: one basis vector per free column, with the pivot variables solved in terms of it.

Note the sign convention: the lab returns `(−2, 1)`, and `(2, −1)` is equally valid. **A nullspace
basis is defined only up to scale** — which is exactly the kind of convention a test must not encode
as truth (§26).

Two uses:

1. **diagnosis** — a non-empty nullspace is a proof of redundancy, with the offending combination in
   hand;
2. **the solution family** — every solution of `Ax = b` is `xₚ + null(A)`, which is §14.

---

# 8. WHAT A BASIS IS

A basis of a space is a set of vectors that is:

- **independent** — no vector is a combination of the others;
- **spanning** — every vector in the space is a combination of them.

Two properties follow, and both are practical:

| Property | Consequence |
|---|---|
| minimal spanning set | no redundancy: you cannot drop one |
| maximal independent set | no gaps: you cannot add one |

```text
  the tilted basis is independent   True
```

The number of vectors in any basis of a space is the same — that number is the **dimension**. Which is
why "rank = dimension of the column space" is a statement about bases, not about entries.

---

# 9. COORDINATES DEPEND ON THE BASIS

```text
  v = (3,4)  in the standard basis   (3.0000, 4.0000)
  v = (3,4)  in the tilted basis     (3.5000, -0.5000)
  reconstructing from those coordinates  (3.0000, 4.0000)
```

The *vector* did not change. Its **coordinates** did — because coordinates are coefficients in a
chosen basis, not properties of the vector.

`(3,4)` in the basis `{(1,1), (1,−1)}` is `3.5·(1,1) − 0.5·(1,−1) = (3,4)`.

This is the whole idea behind change of basis, PCA (Day 11) and embeddings: **choose a basis in which
the data is simple, then all your numbers change while the objects do not.** Two consequences that
trip people up:

1. a distance computed in coordinates is basis-dependent unless the basis is orthonormal;
2. a model's weights are meaningless without the basis they were fitted in — which is why feature
   scaling changes the numbers but not the predictions.

---

# 10. INDEPENDENCE: THREE EQUIVALENT TESTS

| Test | Cost | When |
|---|---|---|
| `rank(A) == n` | `O(n³)` | the default, works for any data |
| `det(A) ≠ 0` | `O(n³)`, scale-sensitive | square and well-scaled only |
| `null(A)` is empty | `O(n³)` | when you also want the offending combination |

For a set of vectors, put them in as **columns** and ask whether the rank equals the count:

```python
rank(tuple(tuple(vector[column] for vector in vectors) for column in range(width)))
```

The lab uses this on the nullspace basis (rank 1 for one vector) and on the tilted basis (rank 2) —
a check that the thing just computed is itself well formed. **Verify your output with the same tool
you used to produce it**; it is cheap and catches convention errors.

---

# 11. SPAN: WHAT A SET REACHES

The span of the columns of `A` is the set of all `Ax` — everything the matrix can produce. Three
questions follow, and they are the three ways a system of equations fails:

| Question | Test |
|---|---|
| is `b` reachable? | `rank([A\|b]) == rank(A)` |
| if so, how many ways? | unique iff `rank(A) == n` (number of columns) |
| if not, how far off? | the residual (Day 06's least squares) |

---

# 12. CONSISTENCY: rank(A) VERSUS rank([A|b])

```text
  (3,6) reachable?   infinite    ranks (1, 1)
  (3,7) reachable?   none        ranks (1, 2)   (b is outside the span)
```

Appending `b` as a column can only **increase** the rank, and only by one. So:

- equal ranks → `b` adds no new direction → reachable;
- augmented rank one larger → `b` introduced a direction the columns cannot make → unreachable.

That is the entire theory of consistency, in one comparison of two integers. It is also why "the
system has no solution" and "b is not in the column space" are the same sentence.

---

# 13. NONE, ONE, OR INFINITELY MANY

```text
  identity system    unique   solution (5.0000, 6.0000)
  singular system    infinite, one solution (3.0000, 0.0000)
```

| Condition | Solution set |
|---|---|
| `rank(A) < rank([A\|b])` | empty |
| `rank(A) = rank([A\|b]) = n` | exactly one |
| `rank(A) = rank([A\|b]) < n` | infinitely many |

There is no case with exactly two solutions, and this is not an accident of small examples: the
solution set of a linear system is either empty or an **affine subspace**, and subspaces are either a
point or infinite.

For ML, the middle row is the case you want (unique fitted parameters) and the bottom row is the case
you usually get (more features than independent observations).

---

# 14. THE SOLUTION FAMILY

```text
  x = (3.0000, 0.0000)     A x = (3.0000, 6.0000)
  x = (1.0000, 1.0000)     A x = (3.0000, 6.0000)
  x = (8.0000, -2.5000)    A x = (3.0000, 6.0000)
```

Every solution is `xₚ + t·n` for the nullspace direction `n = (−2, 1)`. Three different parameter
vectors, three identical predictions.

This is the mathematical statement of a real problem: **a model can have infinitely many equally good
parameter sets, and the one you get depends on the solver's tie-breaking.** Consequences:

- coefficients are uninterpretable under collinearity (you cannot say "feature 1 matters most");
- `L2` regularisation (ridge) picks the smallest-norm member of the family, which is why it makes the
  answer stable and unique;
- reproducibility across libraries is not guaranteed without that tie-break.

---

# 15. REDUNDANT FEATURES IN REAL DATA

```text
  the 3x3 feature matrix has rank 2 of 3 columns
  column 3 as a combination of 1 and 2: unique, coefficients (2.0000, 1.0000)
```

Three features, two dimensions of information: `total = 2·study + 1·practice`. The lab *recovers the
coefficients*, which is the useful form of the diagnosis — "column 3 is redundant" is a hint, "column
3 = 2·column 1 + column 2" is a fix.

Where this comes from in practice, and it is always one of these:

| Source | Example |
|---|---|
| derived from others | `total = a + b` stored alongside `a` and `b` |
| duplicated join | two tables both contributing `user_id` |
| unit conversions | `height_cm` and `height_m` |
| one-hot with a dropped category | the reference category encoded twice |
| near-duplicate measurement | two sensors on the same signal |

Left in, they produce large or infinite coefficients, unstable rankings, and models that change when
you shuffle rows.

---

# 16. MULTI-COLLINEARITY

Exact dependence (`rank` drops) is rare; **near**-dependence is everywhere. It does not change the
rank — it changes the condition number (Day 12):

| Degree | Symptom |
|---|---|
| exact | rank deficiency, infinite solutions |
| near (`κ ~ 1e6`) | coefficients swing wildly between samples |
| moderate (`κ ~ 1e3`) | coefficients unstable, predictions fine |
| none | coefficients stable |

The important asymmetry: **predictions can be perfectly accurate while the coefficients are
meaningless.** Which is why a model can pass every test and still be useless for explanation — the
distinction Day 17 of Month 02 drew between a metric and a meaning.

---

# 17. rank(X) = rank(XᵀX), AND WHY THAT MATTERS

```text
  rank(X) = 1, rank(XᵀX) = 1   (equal, always)
```

Multiplying by `Xᵀ` can never increase rank, and for real `X` it never decreases it either. So the
normal equations `(XᵀX)θ = Xᵀy` have the same rank as `X` — **the same solutions, no new information.**

But `XᵀX` **squares the condition number**: `κ(XᵀX) = κ(X)²`. With `κ(X) = 1e8`, `κ(XᵀX) = 1e16`,
which is worse than float64 can represent. That is precisely why Day 06 will refuse to solve the
normal equations and use QR instead: same mathematics, one fewer squaring.

---

# 18. THE RANK OF A PRODUCT

```text
  rank(left) 6, rank(right) 1 -> rank(product) 1
```

`rank(AB) ≤ min(rank A, rank B)` — a product cannot create information, and one rank-1 factor limits
the whole chain. Two consequences:

1. **a bottleneck is total.** A `768 → 32 → 768` autoencoder cannot represent anything with rank above
   32, no matter how wide the outer layers are;
2. **low-rank adapters work.** LoRA updates `ΔW = BA` with `B` (d×r) and `A` (r×k); the update has
   rank ≤ r by construction, which is the entire point — few parameters, constrained direction.

---

# 19. LOW RANK IS COMPRESSION

If rank `r ≪ n`, a matrix can be stored and computed with `O(r·n)` instead of `O(n²)`.

The lab's product demonstration is the small version of the idea; Day 10 (SVD) makes it optimal: the
best rank-`r` approximation in the Frobenius norm is the truncation of the SVD.

| Use | Rank chosen by |
|---|---|
| image compression | reconstruction error threshold |
| recommender systems | latent factors |
| LoRA | parameter budget |
| PCA | variance explained |
| embedding search | dimensionality of the index |

Every one of these is the same sentence: **keep `r` directions, discard the rest, and measure what
that costs.**

---

# 20. RANK IS A DECISION

```text
  [[1,1],[1,1+0.001]]  rank 2
  [[1,1],[1,1+1e-06]]  rank 2
  [[1,1],[1,1+1e-16]]  rank 1
```

The same matrix family, three answers, all defensible: the tolerance decides. With a floor of `1e-9`,
`1e-6` is a real pivot and `1e-16` is not.

This is not a defect of the implementation — it is the nature of floating-point rank:

- **exact rank is a property of the real numbers you meant**, which you never have;
- **numerical rank is a property of the tolerance you chose**, which you must therefore document.

Which is why production code reports **numerical rank at a stated tolerance**, and why libraries
expose an `rcond` parameter instead of deciding silently. Day 03's pivot floor and today's tolerance
are the same decision, seen from two sides.

---

# 21. RANK DEFICIENCY IN MACHINE LEARNING

| Symptom | Cause | Fix |
|---|---|---|
| infinitely many fitted θ | more features than samples | ridge, or feature selection |
| coefficients change wildly | near-collinearity | drop, combine, or regularise |
| `LinAlgError: Singular matrix` | exact dependence | remove the duplicate |
| PCA reports `n_components = n` | fewer samples than features | that is the true rank |
| a layer has fewer effective directions than width | low-rank weights | it may be fine, or may be a bottleneck |

The general rule: **check the rank of the design matrix before fitting anything.** It takes one
`O(n³)` computation and prevents an afternoon of interpreting noise.

---

# 22. THIS EXPLAINS YESTERDAY'S REFUSALS

| Day 03 refusal | Today's explanation |
|---|---|
| `pivot 1 is 0.000e+00, singular` | rank < n: a column is a combination of others |
| `a 2x3 matrix has no inverse` | rank ≤ 2 for a map `R³ → R²`: it destroyed a dimension |
| `det = 0` | rank < n, so the volume collapsed |

The inverse exists **iff rank = n**. Everything else yesterday was a consequence of that one fact,
which is why today's lesson is the one that makes yesterday's code honest rather than lucky.

---

# 23. THE COST OF COMPUTING RANK

| Method | Cost | Note |
|---|---|---|
| elimination (`rref`) | `O(m n²)` | what the lab does |
| QR | `O(m n²)` | more stable, same order |
| SVD | `O(m n²)` | the numerically honest one, several times the constant |
| randomised SVD | `O(m n r)` | when only the top `r` matter |

For a 1,000×1,000 matrix, elimination is about `1e9` operations — seconds in Python, milliseconds in
LAPACK. Which is why the practical advice is: **compute rank once, at the boundary of your data, not
inside a training loop.**

---

# 24. READING RANK-DEFICIENT CODE

Four patterns to look for:

1. **`lstsq` where `solve` was expected** — someone found a singular matrix and switched to least
   squares instead of finding the redundancy;
2. **`pinv` in a hot path** — a pseudo-inverse per iteration is `O(n³)` per call;
3. **`+ 1e-8 * np.eye(n)`** — a hand-rolled ridge to escape rank deficiency, usually without the
   regularisation's statistical meaning;
4. **`drop_first=True` missing** in one-hot encoding — the most common source of exact dependence in
   tabular models.

Each is a place where the rank problem was papered over rather than measured. A single rank check
would have named the duplicate column.

---

# 25. TESTING RANK CLAIMS

| Claim | Test |
|---|---|
| "these columns are independent" | `rank(A) == n`, at a stated tolerance |
| "this nullspace vector is annihilated" | `matvec(A, v)` is within `1e-12` of zero |
| "b is reachable" | `rank(A) == rank([A\|b])` |
| "the solution is unique" | `rank(A) == n` |
| "column 3 = 2·col1 + col2" | solve for the coefficients and compare |

The second row is the one worth internalising: a nullspace vector is **defined up to scale**, so the
test must assert annihilation (invariant) rather than a particular vector (a convention).

---

# 26. THE LAB YOU RAN

`lesson_04.py` computes rank, nullspace, consistency and coordinates with one elimination routine.

```text
RANK
  identity 3: 3   [[1,2],[2,4]]: 1   zero: 0   [[1,2,3],[2,4,6]]: 1
  diag(5,0,2): 2  3x4 with a zero row: 2   row rank == column rank (2,2)
  scaling rows by 1e9: 1   (rank is scale-free)

RANK + NULLITY = NUMBER OF COLUMNS
  identity 3 rank 3 nullity 0 | dependent 2x2 rank 1 nullity 1 | wide 3x4 rank 2 nullity 2
  nullspace of [[1,2],[2,4]]: (-2, 1)   A times it: (0, 0)
  nullspace of the 3x4: two vectors in four columns

SPAN
  (3,6): infinite, ranks (1,1)      (3,7): none, ranks (1,2)
  identity system: unique (5,6)     singular system: infinite, one solution (3,0)
  family: (3,0), (1,1), (8,-2.5) - all give A x = (3,6)

REDUNDANT COLUMNS
  3x3 feature matrix: rank 2 of 3;  column 3 = 2*col1 + 1*col2 (coefficients recovered)

COORDINATES
  (3,4) standard (3,4)   tilted (3.5,-0.5)   reconstructed (3,4)   basis independent

RANK OF A PRODUCT
  rank 6 x rank 1 -> rank 1        rank(X) = rank(XᵀX) = 1

RANK IS A DECISION
  1e-3 -> 2    1e-6 -> 2    1e-16 -> 1

32/32 rank checks passed
```

**Two failures on the first run, and the fixes are the interesting part:**

1. **`FAIL the nullspace vector is (2,-1)`** — the code produced `(−2, 1)`. Both are correct bases for
   the same nullspace; my assertion had frozen one arbitrary scaling into a claim about truth. The fix
   keeps the concrete value as documentation and adds the **invariant** (annihilation) as the real
   check. This is the same error as asserting on a printed float: **a test that encodes a convention
   will fail on a correct refactor.**
2. **`FAIL a shape mismatch is refused`** — I asserted the message contained `2x1`, and it contains
   `1x2`. The refusal worked; my string check contradicted the message's own formatting convention.
   Testing prose is brittle by construction, which is why the check now looks for the shape the
   message actually prints.

Plus four `RUF059` lint findings (unpacked `rows` never used) that ruff refused to fix automatically,
because the fix is marked unsafe. The honest response is to edit the code rather than to enable
unsafe autofixes across the repository.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| assuming `n` features means `n` dimensions of information | unstable or infinite coefficients | compute the rank once |
| `det(A) != 0` as an independence test | scale-dependent, underflows | rank, with a stated tolerance |
| reporting rank without a tolerance | an answer that cannot be reproduced | state the floor |
| a test asserting a specific nullspace vector | fails on a correct refactor | assert annihilation |
| dropping rows to "fix" rank | deletes real observations | find and remove the duplicate column |
| ridge to hide exact dependence | the bug becomes a prior | remove the duplicate, then regularise if warranted |
| interpreting coefficients under collinearity | confidently wrong ranking of features | report the rank first |
| pinv inside a loop | `O(n³)` per iteration | factorise once |
| computing rank on raw unscaled features | the tolerance is meaningless | scale first, then state the floor |
| assuming fewer rows than columns is "broken" | it is the normal case for wide data | recognise rank ≤ min(m, n) |

---

# 28. CHEAT SHEET

```python
rref(A)        # reduced row echelon form, reports pivot columns
rank(A)        # len(pivots);  rank(A) == rank(A^T);  rank(cA) == rank(A)
nullspace(A)   # one basis vector per free column; verify with matvec(A, v) ~ 0
solve_summary(A, b)  # 'none' | 'unique' | 'infinite', by comparing ranks
coordinates_of(v, basis)  # solve B c = v; c depends on the basis, v does not
```

```
rank = independent columns = dimension of the column space = non-zero pivots
rank + nullity = number of columns
rank(A) <= min(m, n)
rank(AB) <= min(rank A, rank B)
rank(X) == rank(X^T X), but kappa(X^T X) == kappa(X)^2

b reachable      <=>  rank([A|b]) == rank(A)
unique solution  <=>  rank(A) == n  (columns)
otherwise        ->   x_p + t * null(A): infinitely many, all correct

inverse exists <=> rank(A) == n
numerical rank depends on your tolerance: state it
```

---

# 29. EXERCISES

1. **Recover a redundancy.** Build a 5-feature matrix with one derived column, find the rank, and have
   the code report the coefficients — not just the count.
2. **Solution families.** For a 3×2 system with rank 1, print five members of the solution family and
   verify all five.
3. **Tolerance sweep.** For `[[1,1],[1,1+ε]]`, find the `ε` at which the numerical rank changes, and
   relate it to `κ` (Day 12 preview).
4. **Change of basis.** Express `(1, 2, 3)` in the basis `{(1,1,0), (1,0,1), (0,1,1)}` and verify the
   reconstruction.
5. **Rank of a product.** Generate two random 10×10 matrices of rank 3 and measure the rank of their
   product over 20 trials. Explain the distribution.
6. **Your own data.** Take any real dataset, compute the rank, and list the redundant columns with
   their coefficients. Write one sentence on what each duplicate was.

---

# 30. ASSESSMENT

1. Give four equivalent definitions of rank.
2. What does the rank–nullity theorem say, and why is there no third case?
3. Why is a nullspace basis only defined up to scale, and how should a test handle that?
4. What two properties define a basis?
5. Why do coordinates change under a change of basis while the vector does not?
6. State the consistency test and the uniqueness test, in ranks.
7. Why can a model have infinitely many equally good parameter vectors, and what does ridge do about it?
8. Why is `rank(X) = rank(XᵀX)` but `κ` squared — and what does that imply for normal equations?
9. Why is rank a decision, and how should that decision be documented?
10. Why does a rank-1 factor cap the rank of a product?

---

# 31. WHAT COMES NEXT

Day 05 — **Systems of equations and Gaussian elimination.**
Everything today rested on elimination; tomorrow it becomes explicit: forward and backward
substitution, LU factorisation, why pivoting is needed, and what the algorithm costs at each size.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
rank = independent columns = non-zero pivots = dimension of the column space
rank + nullity = number of columns
rank(A^T) = rank(A);  rank(cA) = rank(A);  rank(AB) <= min(rank A, rank B)
b reachable <=> rank([A|b]) == rank(A)
unique solution <=> rank(A) == number of columns
otherwise the solutions are x_p + null(A), infinitely many and all correct
the inverse exists <=> rank = n
rank(X) == rank(X^T X), but the condition number squares
numerical rank depends on the tolerance: state it next to the code
a nullspace basis is defined up to scale: assert annihilation, not the vector
```

## The Two Questions Before Fitting Anything

1. What is the rank of the design matrix, at what tolerance?
2. If it is deficient, which columns are the redundancy, and why?

## Checklist

- [ ] Rank is computed once, at the data boundary, with a stated tolerance.
- [ ] Redundant columns are identified *with their coefficients*, not just counted.
- [ ] Consistency and uniqueness are decided by ranks, not by trial and error.
- [ ] The solution family is understood: `x_p + null(A)`.
- [ ] Tests assert invariants (annihilation) rather than conventions (a specific vector).
- [ ] Feature matrices are checked for derived or duplicated columns before fitting.
- [ ] `pinv` is not used inside a loop.
- [ ] Exact dependence is removed rather than regularised away.
- [ ] `python MONTH-03-MATHEMATICS/02-PYTHON-CODE/lesson_04.py` exits 0.
- [ ] `ruff check` passes, and Months 01–02 still pass.

---

<div align="center">

# RANK IS WHAT SURVIVES.

### Day 04 — Span, Basis, Independence, Rank

*Nullity is what the matrix threw away.
Both numbers are worth knowing.*

</div>
