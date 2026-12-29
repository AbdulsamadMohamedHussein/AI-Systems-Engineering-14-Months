<div align="center">

<img src="https://img.shields.io/badge/MONTH_03-MATHEMATICS-7C3AED?style=for-the-badge" />

# DAY 03 — MULTIPLICATION, TRANSPOSE, INVERSE

### COMPOSITION · ELIMINATION · DETERMINANT · "DON'T INVERT"

<img src="https://img.shields.io/badge/LINEAR_ALGEBRA-INVERSE-7C3AED?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-01-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-03-DAY_03-16A34A?style=for-the-badge" />

<br>

**30 CHECKS · 1 PIVOT FLOOR · 1e9 AMPLIFICATION · 0 LIBRARIES**

*Multiplication composes.
The inverse undoes it, in the reverse order.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Multiplication as Composition, Revisited
3. The Definition, and What It Costs
4. Associativity: Free Parenthesisation
5. The Transpose Product Rule
6. What an Inverse Means Geometrically
7. Gauss–Jordan, Step by Step
8. Partial Pivoting
9. The Pivot Floor
10. The Inverse Is Unique
11. The Reverse-Order Rule
12. Orthogonal Matrices: Inverse Equals Transpose
13. Rectangular Matrices Have No Inverse
14. The Determinant as a Product of Pivots
15. What the Determinant Means
16. det(AB) = det(A)·det(B)
17. det = 0 Means Singular
18. Solve, Do Not Invert
19. The Cost of Each Route, Measured
20. When Inverting Is the Right Answer
21. Conditioning: 1e9 Amplification
22. A Small Residual Is Not a Correct Answer
23. Ill-Conditioned Systems in Practice
24. What This Means for Machine Learning
25. Reading Inverse Code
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

- Derive `(AB)ᵀ = BᵀAᵀ` and `(AB)⁻¹ = B⁻¹A⁻¹` and explain why both reverse the order.
- Compute an inverse by Gauss–Jordan with partial pivoting, and name when it must refuse.
- Compute a determinant as a signed product of pivots, and read it geometrically.
- Decide between `solve` and `inverse·b`, with numbers, for one and for many right-hand sides.
- Explain why a near-singular system with a zero residual still has a useless answer.

---

# 2. MULTIPLICATION AS COMPOSITION, REVISITED

Yesterday: `(AB)v = A(Bv)` — the product is the composition, applied right to left. That single
identity is the source of everything today:

| Rule | Why it holds |
|---|---|
| `(AB)C = A(BC)` | both sides apply `C`, then `B`, then `A` |
| `(AB)ᵀ = BᵀAᵀ` | the map reverses direction when you transpose: `A` then `B` becomes `Bᵀ` then `Aᵀ` |
| `(AB)⁻¹ = B⁻¹A⁻¹` | to undo "then B, then A" you undo `A` first |

Note the pattern: **every operation on a product reverses the order.** It is the same fact as putting
on socks then shoes: you must remove the shoes first.

---

# 3. THE DEFINITION, AND WHAT IT COSTS

$$(AB)_{ij} = \sum_{k} A_{ik} B_{kj}$$

For `A` (m×n) and `B` (n×p): `m·n·p` multiplications. The inner dimensions must match — that `n` is
the only reason two matrices can be multiplied at all.

```python
matmul(A, B) = tuple(
    tuple(sum(A[i][k] * B[k][j] for k in range(n)) for j in range(p))
    for i in range(m)
)
```

Nothing here is deep; the depth is in what the product *means* (§2) and in what it costs (§19).

---

# 4. ASSOCIATIVITY: FREE PARENTHESISATION

$$(AB)C = A(BC)$$

Associativity is what lets you write `ABC` without brackets — and, more usefully, what lets you
**choose the cheapest bracketing**. For `A` (100×100), `B` (100×1), `C` (1×100):

| Bracketing | Cost |
|---|---|
| `(AB)C` | 100·100·1 + 100·1·100 = 20,000 |
| `A(BC)` | 100·1·100 + 100·100·100 = 1,010,000 → **1,000,000** |

Same result, **50× difference in work.** This is why compilers for numerical code, and the
`einsum`/`einsum_path` functions, plan the order of contractions: it is the same matrix, a different
amount of arithmetic.

---

# 5. THE TRANSPOSE PRODUCT RULE

$$(AB)^T = B^T A^T$$

```text
  (R·S)ᵀ     [(1.7321, 1.0000) | (-1.5000, 2.5981)]
  Sᵀ·Rᵀ     [(1.7321, 1.0000) | (-1.5000, 2.5981)]   (identical)
```

Proof in one line, using the definition and the fact that transposing swaps indices:

$$((AB)^T)_{ij} = (AB)_{ji} = \sum_k A_{jk} B_{ki} = \sum_k (B^T)_{ik} (A^T)_{kj} = (B^T A^T)_{ij}$$

Two consequences worth knowing:

- **`BBᵀ` and `BᵀB` are always symmetric** — which is why covariance, Gram matrices and `XᵀX` are
  symmetric, and why the algorithms that exploit symmetry apply to them (Day 09);
- **transpose twice is the identity**, so `(Aᵀ)ᵀ = A` is a free check in any test.

---

# 6. WHAT AN INVERSE MEANS GEOMETRICALLY

`A⁻¹` is the map that undoes `A`:

$$A A^{-1} = A^{-1} A = I$$

In transformation language: if `A` rotates by 30°, `A⁻¹` rotates by −30°. If `A` scales by `(2,3)`,
`A⁻¹` scales by `(1/2, 1/3)`. If `A` shears by `0.5`, `A⁻¹` shears by `−0.5`.

```text
  inverse(scaling 2,3)   [(0.5000, 0.0000) | (0.0000, 0.3333)]
  inverse(shear 0.5)     [(1.0000, -0.5000) | (0.0000, 1.0000)]   (shear -0.5)
```

**An inverse exists exactly when the map loses no information** — when it is invertible, when its
determinant is non-zero, when its columns are independent (Day 04). If the map flattens a direction,
nothing can unflatten it.

---

# 7. GAUSS–JORDAN, STEP BY STEP

Augment with the identity, eliminate, read the right half:

$$[A \mid I] \;\longrightarrow\; [I \mid A^{-1}]$$

```python
reduced, _, _, _ = _eliminate(_augment(a, identity(rows)), columns)
return tuple(tuple(row[columns:]) for row in reduced)
```

The four steps per column:

1. **choose a pivot row** (largest absolute value in the column, §8);
2. **swap it into place**;
3. **normalise** the pivot row so the pivot becomes 1;
4. **eliminate** the column from every other row, not just the ones below.

Step 4 is what makes it Gauss–*Jordan* rather than plain elimination: after the sweep, the left block
is the identity, so the right block is the inverse. Cost is `O(n³)` — for `n = 30` that is about
27,000 multiply-adds.

---

# 8. PARTIAL PIVOTING

```python
pivot_row = max(range(column, size), key=lambda index: abs(rows[index][column]))
```

Always pivot on the largest absolute value, never on whatever is in the current row. Two reasons:

1. **avoid dividing by something tiny** — a pivot of `1e-18` multiplies every subsequent rounding
   error by `1e18`;
2. **stay stable** on matrices that are fine mathematically but hostile in floating point.

The classic demonstration: `[[1e-20, 1], [1, 2]]` without pivoting divides by `1e-20`, and the answer
is wrong in every digit. With pivoting it swaps the rows first and is exact.

Pivoting does not fix an ill-conditioned matrix (§21) — it makes the errors *as small as the
conditioning allows*, which is a different and achievable goal.

---

# 9. THE PIVOT FLOOR

```python
PIVOT_FLOOR = 1e-12
if abs(rows[pivot_row][column]) < PIVOT_FLOOR:
    raise SingularMatrix(f"pivot {column} is {...:.3e}, so this matrix is singular")
```

A floating-point pivot is never exactly zero unless the data was exactly dependent. So "is this
matrix singular" becomes a *decision*: what is small enough to call zero?

```text
  inverse of a singular       pivot 1 is 0.000e+00, so this matrix is singular
  solve with a singular       pivot 1 is 0.000e+00, so this matrix is singular
```

Three honest positions:

| Position | Consequence |
|---|---|
| no floor, trust the arithmetic | you invert a singular matrix and get `1e16` entries, silently |
| a fixed floor (`1e-12`) | refusals on genuinely dependent data, correct for most work |
| a scaled floor (`eps · ‖A‖`) | what production libraries do, because scale matters |

The floor is a **modelling decision written as a number**, and it belongs next to the code with a
comment — the same way Day 12 of Month 02 demanded a written rationale for every lint suppression.

---

# 10. THE INVERSE IS UNIQUE

If `A` has an inverse, it has exactly one. Proof, three lines: if `AB = I` and `AC = I`, then

$$B = BI = B(AC) = (BA)C = IC = C$$

So computing *either* side suffices. The lab checks both anyway:

```text
  R·R⁻¹   [(1.0000, -0.0000) | (0.0000, 1.0000)]
  R⁻¹·R   [(1.0000, -0.0000) | (0.0000, 1.0000)]
  (R⁻¹)⁻¹ == R   True
```

The `-0.0000` is worth a second look: it is negative zero, which compares equal to `0.0` and prints
differently. A test asserting on the printed string would fail here; a test asserting on the value
would pass. That is Day 01's §22, in a new costume.

---

# 11. THE REVERSE-ORDER RULE

$$(AB)^{-1} = B^{-1} A^{-1}$$

```text
  (R·S)⁻¹   [(0.4330, 0.2500) | (-0.1667, 0.2887)]
  S⁻¹·R⁻¹   [(0.4330, 0.2500) | (-0.1667, 0.2887)]   (identical)
  R⁻¹·S⁻¹   [(0.4330, 0.1667) | (-0.2500, 0.2887)]   (wrong order)
```

The wrong order is not obviously wrong: same magnitudes, entries swapped in two positions, and it
produces a perfectly plausible-looking matrix. That is why the lab asserts **both** facts — the
correct rule **and** that the wrong one differs.

Proof in one line: `(B⁻¹A⁻¹)(AB) = B⁻¹(A⁻¹A)B = B⁻¹B = I`.

Where this bites in real code: undoing a pipeline. If you applied `standardise → rotate → scale`, the
undo is `scale⁻¹ → rotate⁻¹ → standardise⁻¹`. Written in the original order, the data comes back
subtly wrong — and no exception is raised.

---

# 12. ORTHOGONAL MATRICES: INVERSE EQUALS TRANSPOSE

If `AᵀA = I`, then `A⁻¹ = Aᵀ` — no elimination needed.

```text
  inverse(rotation 30°)    [(0.8660, 0.5000) | (-0.5000, 0.8660)]
  transpose(rotation 30°)  [(0.8660, 0.5000) | (-0.5000, 0.8660)]   (identical: orthogonal)
  Sᵀ == S⁻¹?               False   (only for orthogonal matrices)
```

| Matrix | Orthogonal | Inverse |
|---|---|---|
| rotation | yes | transpose, exactly |
| reflection | yes | transpose, exactly |
| permutation | yes | transpose, exactly |
| scaling (2,3) | **no** | `(1/2, 1/3)` |
| shear | **no** | shear `−k` |

Why it matters computationally: an orthogonal transform costs `n²` to invert instead of `n³`, and it
**cannot amplify errors** (all singular values are 1). Which is why good numerical algorithms are
built from orthogonal pieces: QR instead of normal equations (Day 06), SVD instead of eigen on
non-symmetric matrices (Day 10).

---

# 13. RECTANGULAR MATRICES HAVE NO INVERSE

```text
  inverse of a rectangle    a 2x3 matrix has no inverse: it is not square
```

A 2×3 matrix maps `R³ → R²`. It cannot be undone: information was thrown away (a whole dimension of
inputs collapses). The best you can do is a **pseudo-inverse** that returns the smallest-norm
solution, which is Day 06's least squares.

The refusal is the honest behaviour. Silent padding, transposing or "regularising" a rectangular
matrix is how a shape bug becomes a modelling assumption.

---

# 14. THE DETERMINANT AS A PRODUCT OF PIVOTS

$$\det A = (-1)^{\text{swaps}} \prod_i \text{pivot}_i$$

```text
  det [[3,8],[4,6]]   -14.0000   hand 3·6 - 8·4 = -14
  det 3x3             -306.0000  cofactor expansion -306
```

This is why the determinant is nearly free once you are already eliminating: the pivots are
intermediate values, and their product is the determinant.

Note the ordering subtlety the lab got wrong at first: **the pivots must be captured before the row
is normalised** (§26). After normalisation every pivot is 1 and the product is 1 — a wrong answer
that looks self-consistent, because every determinant came out as `1.0000`.

---

# 15. WHAT THE DETERMINANT MEANS

```text
  det(rotation)     1.0000   (1: it preserves area and orientation)
  det(reflection)  -1.0000   (-1: it flips orientation)
  det(singular)     0.0000   (0: information was destroyed)
  det(scaling)      6.0000   (sx·sy: area scaled by 6)
```

| Magnitude | Meaning |
|---|---|
| `|det| = 1` | volume preserved (rotation, reflection, shear) |
| `|det| = 6` | volumes multiplied by 6 |
| `|det| = 0` | a dimension was flattened: singular |
| `|det| < 1` | volumes shrink: the map compresses |
| sign | orientation: `+` preserves handedness, `−` flips it |

In 2-D, `|det|` is the area of the parallelogram the unit square maps to. In 3-D, the volume of the
parallelepiped. In `n`-D, the factor by which `n`-dimensional volume scales — which is why the
determinant of a change-of-basis matrix tells you how much a coordinate transform distorts measure.

---

# 16. det(AB) = det(A)·det(B)

```text
  det(R)=1.0000  det(S)=6.0000  det(R·S)=6.0000
```

The determinant is **multiplicative**, which makes it a homomorphism from matrices to scalars, and
gives four immediate corollaries:

| Corollary | Because |
|---|---|
| `det(A⁻¹) = 1/det(A)` | `det(A)det(A⁻¹) = det(I) = 1` |
| `det(Aⁿ) = det(A)ⁿ` | induction |
| `det(Aᵀ) = det(A)` | the same volume, described by rows instead of columns |
| similar matrices have equal determinants | `det(P⁻¹AP) = det(A)` |

That last one is why eigenvalues multiply to the determinant (Day 08) — and why a matrix that
represents the same transformation in two bases has the same determinant in both.

---

# 17. det = 0 MEANS SINGULAR

```text
  det(singular)   0.0000
  inverse of one  pivot 1 is 0.000e+00, so this matrix is singular
```

Zero determinant, no inverse, dependent columns, information destroyed, a non-trivial null space —
all the same statement in five vocabularies. Day 04 gives the general version (rank), Day 08 the
eigenvalue version (a zero eigenvalue).

The practical test in code is **not** `det == 0`: a determinant can underflow to zero for a
perfectly invertible matrix (`0.1·I` in 300 dimensions has determinant `1e-300`). Test the pivot
against a **scaled** floor, or ask for the condition number (Day 12).

---

# 18. SOLVE, DO NOT INVERT

To solve `Ax = b`, the textbook says `x = A⁻¹b`. The professional says `solve(A, b)`.

```python
def solve(a, b):
    augmented = [[*list(a[row]), float(b[row])] for row in range(rows)]
    _eliminate(augmented, columns)
    return tuple(row[columns] for row in augmented)
```

Elimination on the augmented system computes the same `x` **without ever forming `A⁻¹`**, and that
difference matters for two independent reasons:

1. **cost** — for a single right-hand side, `O(n³/3)` instead of `O(n³) + O(n²)`;
2. **accuracy** — forming the inverse means n additional elimination problems and a matrix product,
   each of which rounds.

The lab measures both, and the answer is more interesting than a slogan.

---

# 19. THE COST OF EACH ROUTE, MEASURED

```text
  n=30, 100 right-hand sides:

  one solve                    1.40 ms
  one inverse + matvec         4.12 ms
  100 solves                 175.16 ms
  one inverse + 100 matvecs   13.44 ms
```

Read the four lines as two verdicts:

| Situation | Winner | Ratio |
|---|---|---|
| one right-hand side | `solve` | ~3× |
| a hundred right-hand sides | inverse once, then `matvec` | ~13× |

Which is the real rule, and it is not "never invert":

> **Invert when you will reuse the factorisation; solve when you will not.**

The cost model: `solve` is `O(n³)` **each time**; the inverse route is `O(n³)` **once** plus `O(n²)`
per right-hand side. So the inverse wins at `m ≳ n/2` right-hand sides. In practice production code
does neither explicitly — it factorises once (LU, Cholesky, QR) and reuses the factors, which is the
inverse route without the accuracy loss.

Why the inverse is *less accurate* even when it wins on time: forming `A⁻¹` requires one elimination
per column of `I`, and then `A⁻¹b` multiplies two rounded quantities. A factorisation reuses exact
intermediate work.

---

# 20. WHEN INVERTING IS THE RIGHT ANSWER

Five cases where explicitly forming an inverse is correct:

1. **many right-hand sides** (§19), or the same matrix with different `b` over time;
2. **you need the inverse itself** — a covariance matrix's inverse for a Gaussian likelihood, a
   precision matrix, a Kalman gain;
3. **the inverse is cheap and structured** — diagonal, orthogonal (transpose, §12), triangular;
4. **teaching and testing** — the lab forms inverses constantly, and that is fine;
5. **small and well-conditioned** — a 3×3 rotation with determinant 1.

And the cases where it is a bug even though it runs: solving the normal equations `(XᵀX)⁻¹Xᵀy` for
least squares (Day 06 uses QR instead), inverting a matrix you know is near-singular (§21), and
inverting inside a loop.

---

# 21. CONDITIONING: 1e9 AMPLIFICATION

```text
  near-singular (epsilon 1e-9): det 1.00e-09, largest inverse entry 1.00e+09
  change b by 1e-9:  x moves by 1.000e+00  (amplification 1.0e+09)
```

The matrix `[[1,1],[1,1+1e-9]]` is invertible. Its inverse has entries of order `1e9`. So a change of
`1e-9` in the data moves the answer by `1` — **a relative error amplification of 1e9.**

That number has a name: the **condition number** `κ(A) = ‖A‖‖A⁻¹‖`, and the rule of thumb is

$$\frac{\|\delta x\|}{\|x\|} \lesssim \kappa(A)\frac{\|\delta b\|}{\|b\|}$$

For `κ = 1e9` in double precision (`~1e-16` machine epsilon), you keep about **7 useful digits**.
For `κ = 1e16`, you keep none: the answer is noise that happens to satisfy the equation.

This is a property of the **problem**, not of the algorithm. Pivoting, partial or complete, cannot fix
it; only better data, regularisation, or a different formulation can.

---

# 22. A SMALL RESIDUAL IS NOT A CORRECT ANSWER

```text
  residual from solve    0.00e+00
  residual from inverse  0.00e+00
  change b by 1e-9:      x moves by 1.000e+00
```

Both routes produce a **zero residual** on this near-singular system, and both answers are wrong by
however much the input data was wrong. Residual measures `‖Ax − b‖`, which is small whenever `x`
happens to satisfy the equation — and for an ill-conditioned matrix, an entire family of wildly
different `x` does.

The three diagnostics, and what each tells you:

| Measured | Tells you | Blind to |
|---|---|---|
| residual `‖Ax−b‖` | did the equation get solved | whether `x` is near the true one |
| error `‖x − x_exact‖` | how wrong the answer is | requires knowing `x_exact` |
| condition `κ(A)` | how wrong it *could* be | the actual data's noise |

Which is why production systems report `κ` or a residual **plus** a sanity check on `x`, and why
"the residual is zero" is not an argument.

---

# 23. ILL-CONDITIONED SYSTEMS IN PRACTICE

| Situation | Why the matrix is near-singular | Fix |
|---|---|---|
| collinear features in regression | two columns nearly equal | drop one, or ridge (Day 06) |
| polynomial fit at high degree | Vandermonde columns nearly dependent | orthogonal polynomials, or fewer terms |
| a covariance matrix with `n ≫ samples` | rank-deficient by construction | shrinkage, pseudo-inverse |
| a duplicated document in embeddings | identical rows | dedupe, or accept multiplicity |
| a calibration with a narrow input range | the design is almost constant | get better data |

The recurring theme: **the matrix is not the problem; the data collection is.** A condition number of
`1e12` is a sentence about how the experiment was designed, and the fix is upstream — which is the
least popular sentence in numerical computing, and the true one.

---

# 24. WHAT THIS MEANS FOR MACHINE LEARNING

| Place | Inverse appears | Practical rule |
|---|---|---|
| linear regression | `(XᵀX)⁻¹Xᵀy` | never; use QR or SVD (Day 06) |
| ridge regression | `(XᵀX + λI)⁻¹Xᵀy` | the `λI` is exactly a conditioning fix |
| Gaussian likelihood | `Σ⁻¹` | use a Cholesky factor of `Σ`, solve twice |
| Kalman filter | `S⁻¹` innovation | factorise; `S` is small, so it is tolerable |
| whitening | `Σ^{-1/2}` | eigen or Cholesky, not a literal inverse |
| attention | none, but `softmax(QKᵀ/√d)` | the `√d` is a scaling that keeps scores conditioned |

The last row is worth pausing on: the `1/√d` in scaled dot-product attention exists because the dot
products of `d`-dimensional random vectors have variance `d`, and unscaled they saturate the softmax.
It is a conditioning argument in a place where nobody expects one — which is the point of learning
this month.

---

# 25. READING INVERSE CODE

Four questions when you meet an inverse in a codebase:

1. **is it inside a loop?** Then it is a solve per iteration with a matrix product on top: replace it
   with one factorisation.
2. **is the matrix guaranteed invertible?** If not, what happens on the singular case — an exception,
   or `1e16` silently?
3. **what is `κ`?** If nobody knows, nobody knows whether the third digit is meaningful.
4. **could the inverse be structural?** Diagonal, triangular, orthogonal, block-diagonal: four cases
   that need no elimination at all.

The most expensive line of code in many numerical projects is `np.linalg.inv(...)` inside a loop,
because it looks like the mathematics and runs like a mistake.

---

# 26. THE LAB YOU RAN

`lesson_03.py` builds inverse, determinant and solve on one elimination routine.

```text
THE INVERSE
  inverse(rotation 30°)   [(0.8660, 0.5000) | (-0.5000, 0.8660)]
  transpose(rotation 30°) [(0.8660, 0.5000) | (-0.5000, 0.8660)]   (identical: orthogonal)
  inverse(scaling 2,3)    [(0.5000, 0.0000) | (0.0000, 0.3333)]
  inverse(shear 0.5)      [(1.0000, -0.5000) | (0.0000, 1.0000)]   (shear -0.5)
  R·R⁻¹ = R⁻¹·R = I, (R⁻¹)⁻¹ == R

THE REVERSE-ORDER RULE
  (R·S)⁻¹ = S⁻¹·R⁻¹   identical
  R⁻¹·S⁻¹             [(0.4330, 0.1667) | (-0.2500, 0.2887)]   (wrong order)
  (R·S)ᵀ = Sᵀ·Rᵀ       identical
  Sᵀ == S⁻¹?          False   (only for orthogonal matrices)

DETERMINANTS
  det [[3,8],[4,6]] = -14      hand -14
  det 3x3 = -306                cofactor -306
  det(R)=1  det(S)=6  det(R·S)=6   det(reflection)=-1   det(singular)=0

REFUSALS
  inverse of a singular    pivot 1 is 0.000e+00, so this matrix is singular
  inverse of a rectangle   a 2x3 matrix has no inverse: it is not square
  solve with a singular    pivot 1 is 0.000e+00, so this matrix is singular

SOLVE VERSUS INVERT
  one solve 1.40 ms        one inverse + matvec 4.12 ms
  100 solves 175.16 ms     one inverse + 100 matvecs 13.44 ms
  near-singular: det 1e-09, largest inverse entry 1e+09
  change b by 1e-9: x moves by 1.0  (amplification 1e+09)

30/30 matrix checks passed
```

**Three defects, all mine, all caught by a check rather than by reading the code:**

1. **Every determinant came out as `1.0000`.** I multiplied the diagonal of the *reduced* matrix —
   but Gauss–Jordan normalises each pivot to 1, so the product of the diagonal is always 1. The
   hand-computed `-14` caught it immediately. The fix is to capture pivots **before** normalising;
   the lesson is that a wrong answer which is self-consistent (`det(R)=1` is true!) is the hardest
   kind to notice.
2. **`determinant` crashed on a singular matrix** — `SingularMatrix` propagated out of the pivot
   check. But the determinant of a singular matrix is `0`, a perfectly good answer: the tool refused
   where the mathematics has a value. Fixed with a `refuse` flag, which is now the difference between
   `inverse` (must raise) and `determinant` (must answer).
3. **My amplification assertion was wrong**: I asserted `|Δx| > 1e5`, but the correct statement is
   about the *ratio* — `|Δx|/|Δb| = 1e9` while `|Δx| = 1.0`. Two different numbers, and only one of
   them is the condition number. §21 is now written from the correct one.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `inv(A) @ b` for a single solve | 3× the work, more rounding | `solve(A, b)` |
| `inv(A)` inside a loop | `O(m·n³)` instead of `O(n³ + m·n²)` | factorise once |
| inverting without a singularity check | `1e16` entries, no error | pivot floor, or a named exception |
| `det(A) == 0` as a singular test | underflows to 0 for invertible matrices | compare pivots, or condition number |
| `det` as a stability test | scale-dependent, misleading | `κ(A)` |
| trusting a zero residual | wrong `x`, confident answer | residual **and** `κ` **and** a sanity check |
| `A⁻¹B⁻¹` for `(AB)⁻¹` | plausible, wrong, silent | `B⁻¹A⁻¹` |
| computing the inverse of a rotation | `n³` instead of `n²`, and error | transpose it |
| asserting on `-0.0000` | a printed string, not a number | compare with a tolerance |
| "regularising" to hide a singular matrix | the bug becomes a modelling assumption | refuse, then fix the data |

---

# 28. CHEAT SHEET

```python
inverse(A)     # Gauss-Jordan on [A | I], partial pivoting, pivot floor
determinant(A) # (-1)^swaps * product of pivots BEFORE normalisation
solve(A, b)    # eliminate the augmented [A | b]; never form A^-1
```

```
[ A | I ]  -->  [ I | A^-1 ]

(AB)^T = B^T A^T        order reverses
(AB)^-1 = B^-1 A^-1     order reverses
A^T A = I  =>  A^-1 = A^T          rotations, reflections, permutations
det(A) = 0  <=>  singular  <=>  no inverse  <=>  dependent columns
det(AB) = det(A) det(B);  det(A^-1) = 1/det(A);  det(A^T) = det(A)

one right-hand side      -> solve          (~3x faster)
many right-hand sides    -> factor once    (~13x faster at m=100, n=30)
|det| = 1  rotation/reflection/shear       sign = orientation
kappa(A) ~ 1e9 in float64  ->  about 7 good digits
a zero residual does not mean x is right
```

---

# 29. EXERCISES

1. **Inverse by hand.** Take `[[4,7],[2,6]]`, run Gauss–Jordan on paper, and compare with the code.
2. **Break pivoting.** Change `max(...)` to `column` (no pivoting) and run the lab on
   `[[1e-20, 1], [1, 2]]`. Report the inverse both ways.
3. **Find the floor.** Binary-search the `epsilon` at which `near_singular` starts being refused, and
   compare it with the condition number at that point.
4. **Cost model.** Measure the crossover: for which `m` does the inverse route beat `m` solves at
   `n = 20, 30, 50`? Compare with `m ≈ n/2`.
5. **Inverse in your code.** Find every `inv(`/`linalg.inv` in a project. Classify each as: reuse,
   structural, needed, or bug.
6. **Scaling experiment.** Multiply a row of a matrix by `1e-6` and recompute `det`, `κ`, and the
   inverse. Explain what changed and what did not.

---

# 30. ASSESSMENT

1. Why does every operation on a product reverse the order?
2. State and prove `(AB)ᵀ = BᵀAᵀ` in one line.
3. What does Gauss–Jordan do that plain elimination does not?
4. Why pivot on the largest absolute value?
5. Why is a pivot floor a decision, and what are the three honest positions about it?
6. Why is `A⁻¹` unique, and which side suffices to check it?
7. Which matrices invert by transposing, and why does that save work and error?
8. How is the determinant computed during elimination, and which ordering mistake makes it always 1?
9. When is forming an inverse the right answer?
10. Why can a system with a zero residual still have a useless solution?

---

# 31. WHAT COMES NEXT

Day 04 — **Span, basis, independence, rank.**
The inverse exists only for maps that lose nothing. Tomorrow makes that precise: what a set of vectors
spans, what a basis is, how rank measures information, and why a rank-deficient matrix is not a
curiosity but the normal state of real data.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
(AB)v = A(Bv): composition is right to left
(AB)^T = B^T A^T and (AB)^-1 = B^-1 A^-1: products reverse
[ A | I ] -> [ I | A^-1 ] by Gauss-Jordan with partial pivoting
pivot on the largest absolute value, and define what "zero" means
det = (-1)^swaps * product of pivots before normalisation
det = 0 <=> singular <=> information destroyed
orthogonal matrices invert by transposing
one right-hand side: solve; many: factor once and reuse
a small residual does not mean a correct answer
kappa is a property of the problem, not of the algorithm
```

## The Two Questions Before Inverting

1. Will this inverse be reused, or am I paying `n³` for one right-hand side?
2. Is the matrix guaranteed invertible, and what happens when it is not?

## Checklist

- [ ] No `inv(A) @ b` where one `solve` would do.
- [ ] No inverse inside a loop; factorise once instead.
- [ ] Singular matrices are refused, with a named error and the pivot reported.
- [ ] The pivot floor is written down with a reason.
- [ ] Determinants use pivots before normalisation, and are checked against a hand value.
- [ ] Orthogonal transforms are inverted by transposing.
- [ ] `(AB)⁻¹` is written `B⁻¹A⁻¹`, and a test asserts the wrong order differs.
- [ ] Residuals are reported with a condition estimate, not instead of one.
- [ ] Float comparisons use a tolerance (`-0.0000` is not a string).
- [ ] `python MONTH-03-MATHEMATICS/02-PYTHON-CODE/lesson_03.py` exits 0.
- [ ] `ruff check` passes, and Months 01–02 still pass.

---

<div align="center">

# THE INVERSE UNDOES IT, IN REVERSE.

### Day 03 — Multiplication, Transpose, Inverse

*One right-hand side: solve.
A hundred: factor once.
Either way, know the condition number.*

</div>
