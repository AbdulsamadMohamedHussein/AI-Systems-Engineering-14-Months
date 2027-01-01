<div align="center">

<img src="https://img.shields.io/badge/MONTH_03-MATHEMATICS-7C3AED?style=for-the-badge" />

# DAY 06 — PROJECTIONS AND LEAST SQUARES

### THE BEST APPROXIMATION IS A SHADOW

<img src="https://img.shields.io/badge/LINEAR_ALGEBRA-PROJECTION-7C3AED?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-01-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-03-DAY_06-16A34A?style=for-the-badge" />

<br>

**HAND-WORKED THROUGHOUT · 2 ROUTES · 1 ANSWER · NO CODE TODAY**

*Most systems have no solution.
Least squares finds the closest thing to one — and calls it a shadow.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. The Problem: Tall Systems
3. What "Best" Means
4. Geometry: the Projection onto a Subspace
5. The Projection Matrix
6. Two Properties: Symmetric and Idempotent
7. The Normal Equations
8. A Line Fit, Worked Entirely by Hand
9. The Residual Is Orthogonal to the Column Space
10. R², and Everything It Does Not Mean
11. With Intercept, Without Intercept, and Centring
12. The Condition-Number Trap
13. QR as the Fix
14. Gram–Schmidt by Hand on the Same Fit
15. Why RᵀR = AᵀA
16. Solving with QR
17. Householder in One Paragraph
18. Polynomials and the Vandermonde Trap
19. Weighted Least Squares
20. Ridge Is Conditioned Least Squares
21. Leverage: Not Every Point Counts Equally
22. What Least Squares Assumes
23. The Residual Plot Is the Diagnosis
24. Degrees of Freedom and σ̂
25. Least Squares in Practice and in Libraries
26. Reading `lstsq` Code
27. Anti-Patterns
28. Cheat Sheet
29. Exercises, Worked by Hand
30. Assessment
31. What Comes Next
32. Revision Notes + Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Explain why a tall system usually has no solution, and what replaces "solution".
- Write the projection matrix, and verify `P² = P` and `Pᵀ = P` by hand on a 3×2 example.
- Derive the normal equations and solve a line fit with exact fractions.
- Verify that the residual is orthogonal to **both** columns of `A`.
- Explain why `κ(AᵀA) = κ(A)²` makes the normal equations a bad algorithm, and what QR does instead.
- Compute `RᵀR = AᵀA` and confirm both routes give the same coefficients.

---

# 2. THE PROBLEM: TALL SYSTEMS

Real data gives you more equations than unknowns: 1,000 observations, 2 parameters. Then

$$Ax = b, \qquad A \in \mathbb{R}^{m \times n}, \quad m > n$$

has **no solution in general** — `b` almost never lies in the `n`-dimensional column space of an
`m`-dimensional space.

Day 04 said this precisely: reachable iff `rank([A|b]) = rank(A)`. With `m > n` and full column rank,
adding `b` as a column raises the rank to `n+1` almost always. So the answer to "solve" is "cannot".

What replaces it is a different question:

> **Which `x` makes `Ax` as close to `b` as possible?**

That is least squares, and it is the mathematical content of "fit a model to data".

---

# 3. WHAT "BEST" MEANS

$$\hat{x} = \arg\min_x \; \lVert Ax - b \rVert_2^2$$

Three things to notice:

1. **the norm is chosen**, not given. `L2` is used because it is differentiable and its solution is
   linear in `b` — not because it is more correct. `L1` gives a different answer (Day 01's comparison,
   and the reason robust regression exists);
2. **squaring is monotone**, so minimising the sum of squares and the Euclidean norm are the same
   problem; the square is convenient because its derivative is linear;
3. **"best" is best for this norm.** A model that minimises squared error is not "the true model"; it is
   the best approximation under a stated criterion.

The residual is `r = b − Ax̂`, and least squares makes its length as small as possible.

---

# 4. GEOMETRY: THE PROJECTION ONTO A SUBSPACE

`Ax` ranges over the **column space** of `A` — a plane (if `n = 2`) inside `R^m`. `b` is usually
outside it.

The closest point on a plane to a point outside it is the **foot of the perpendicular**. So:

> `Ax̂` is the orthogonal projection of `b` onto `col(A)`.

And the residual `r = b − Ax̂` is perpendicular to that subspace. **That single geometric fact is the
whole derivation** — everything else is writing "perpendicular" in algebra.

For `n = 1` (a single column `a`), this is Day 01's projection formula `(aᵀb / aᵀa)·a` — least squares
is the same operation with more than one column.

---

# 5. THE PROJECTION MATRIX

Perpendicular to the column space means perpendicular to every column of `A`:

$$A^T(b - A\hat{x}) = 0 \quad\Longrightarrow\quad A^T A \hat{x} = A^T b$$

and therefore

$$\hat{x} = (A^T A)^{-1} A^T b, \qquad \hat{b} = A\hat{x} = \underbrace{A (A^T A)^{-1} A^T}_{P}\, b$$

`P` is the **projection matrix** onto `col(A)`: it takes any vector in `R^m` and returns its shadow on
the plane.

Note what `P` needs: `(AᵀA)⁻¹`, which exists iff `A` has full column rank (Day 04). With a redundant
column, `AᵀA` is singular and there is no unique projection — only a unique *projected point*, because
the shadow is still well defined even when the coefficients are not (Day 04's solution family).

---

# 6. TWO PROPERTIES: SYMMETRIC AND IDEMPOTENT

$$P^2 = P \qquad P^T = P$$

- **`P² = P`**: projecting a shadow again changes nothing. Algebraically,
  `A(AᵀA)⁻¹Aᵀ · A(AᵀA)⁻¹Aᵀ = A(AᵀA)⁻¹(AᵀA)(AᵀA)⁻¹Aᵀ = P`;
- **`Pᵀ = P`**: orthogonal projection, as opposed to an oblique one.

Two consequences worth remembering:

| Property | Consequence |
|---|---|
| `trace(P) = rank(A)` | the dimension of the space being projected onto |
| eigenvalues of `P` are `0` and `1` | every vector splits into "in the plane" + "perpendicular" |

The second is the honest statement of what a projection does: it keeps one component and destroys the
other, exactly. And `b = Pb + (I − P)b` is a decomposition into "explained" and "residual" — which is
the geometry behind `R²` (§10).

---

# 7. THE NORMAL EQUATIONS

$$A^T A \hat{x} = A^T b$$

Why "normal": the residual is *normal* (perpendicular) to the column space. The name is 200 years old
and still confuses people into thinking there is something normal about the equations.

Shape check, always: `A` is `m×n`, so `AᵀA` is `n×n` — **a small square system**, no matter how many
rows the data has. That is why least squares is cheap: a 1,000,000×2 problem becomes a 2×2 solve.

And why it is dangerous: `AᵀA` squares the condition number (§12).

---

# 8. A LINE FIT, WORKED ENTIRELY BY HAND

Data — three points, deliberately small enough to check in full:

| `x` | `y` |
|---|---|
| 1 | 1 |
| 2 | 2 |
| 3 | 4 |

Model `y = a + b·x`. Design matrix `A` (first column all ones, second the `x` values) and `b`:

```text
      [ 1  1 ]            [ 1 ]
  A = [ 1  2 ]        b = [ 2 ]
      [ 1  3 ]            [ 4 ]
```

**Step 1 — the normal equations.**

`AᵀA = [[1,1,1],[1,2,3]] · A = [[3, 6],[6, 14]]` (3 rows; `Σx = 6`; `Σx² = 1+4+9 = 14`).

`Aᵀb = (1+2+4, 1·1 + 2·2 + 3·4) = (7, 17)`.

**Step 2 — solve the 2×2.**

`det = 3·14 − 6·6 = 42 − 36 = 6`.

$$a = \frac{14·7 - 6·17}{6} = \frac{98-102}{6} = -\frac{2}{3}, \qquad
b = \frac{3·17 - 6·7}{6} = \frac{51-42}{6} = \frac{3}{2}$$

**So `ŷ = −2/3 + (3/2)x`.**

**Step 3 — predictions and residuals.**

| `x` | `y` | `ŷ` | `r = y − ŷ` |
|---|---|---|---|
| 1 | 1 | `5/6` | `+1/6` |
| 2 | 2 | `7/3` | `−1/3` |
| 3 | 4 | `23/6` | `+1/6` |

**Step 4 — the checks that make it a derivation rather than a guess.**

- **residuals sum to zero**: `1/6 − 1/3 + 1/6 = 0` (must hold when the model has an intercept);
- **residual orthogonal to column 1**: same sum, `0` ✓;
- **residual orthogonal to column 2**: `1·(1/6) + 2·(−1/3) + 3·(1/6) = 1/6 − 2/3 + 1/2 = 0` ✓;
- **`SSE = 1/36 + 4/36 + 1/36 = 6/36 = 1/6`**.

Note the sign pattern `+, −, +`: the line passes below the first point, above the second, below the
third. That alternation is what "the residual is orthogonal to `x`" *looks* like.

---

# 9. THE RESIDUAL IS ORTHOGONAL TO THE COLUMN SPACE

`Aᵀr = 0` is not a coincidence of this example; it is the definition of the answer.

| Statement | Reading |
|---|---|
| `Aᵀr = 0` | the residual has no component in any column direction |
| `r ⊥ col(A)` | geometrically: it is the perpendicular |
| `pᵀr = 0` for every fitted prediction | the errors are uncorrelated with the model's own outputs |

The third row is worth internalising because it is checkable on any dataset: **regress the residuals on
the fitted values and you must get zero coefficients.** If you do not, the fit has not converged, or
the model is misspecified in a linear way.

A wrong `x` fails this test immediately; a right one passes it exactly (to rounding).

---

# 10. R², AND EVERYTHING IT DOES NOT MEAN

$$R^2 = 1 - \frac{\text{SSE}}{\text{SST}}, \qquad \text{SST} = \sum_i (y_i - \bar{y})^2$$

For the worked fit: `ȳ = 7/3`, so

`SST = (1 − 7/3)² + (2 − 7/3)² + (4 − 7/3)² = 16/9 + 1/9 + 25/9 = 42/9 = 14/3`.

$$R^2 = 1 - \frac{1/6}{14/3} = 1 - \frac{1}{28} = \frac{27}{28} \approx 0.964$$

Four things `R²` does not mean:

| Misreading | Reality |
|---|---|
| "the model explains 96% of the phenomenon" | it explains 96% of the *variance in this sample* |
| "96% accurate" | accuracy depends on the scale of `y`; the same R² on a different range is a different error |
| "a good model" | `R²` cannot see bias, wrong functional form, or leakage |
| "comparable across datasets" | it compares a model to the *mean of that dataset only* |

And the trap that kills more analyses than any other: **adding any column increases `R²`, always**, even
a column of random noise. Which is why adjusted `R²` and cross-validation exist — and why Day 17 of
Month 02's rule applies: *a metric without a baseline is a number without a meaning*.

---

# 11. WITH INTERCEPT, WITHOUT INTERCEPT, AND CENTRING

Three variants, and they give different answers on the same data:

| Model | Normal equations | Residuals |
|---|---|---|
| `y = a + bx` | `[[n, Σx],[Σx, Σx²]]` | sum to zero |
| `y = bx` (no intercept) | `Σx² · b = Σxy` → `b = Σxy/Σx²` | do **not** sum to zero |
| centred `y − ȳ = b(x − x̄)` | `b = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)²` | sum to zero |

For the worked data without an intercept: `b = Σxy / Σx² = (1+4+12)/14 = 17/14 ≈ 1.214`, and
`SSE = (1 − 17/14)² + (2 − 34/14)² + (4 − 51/14)²`, which is strictly larger than `1/6` — **as it must
be, because the intercept model contains the no-intercept model as a special case** (`a = 0`).

That containment argument is a useful sanity check on any two nested models: **the larger model can
never have a larger SSE.** If it does, the solver or the feature construction is wrong.

Centring matters for a second reason: it makes the two columns orthogonal, so `AᵀA` becomes diagonal and
the coefficients decouple — the numerical version of "remove the correlation and the answer is stable".

---

# 12. THE CONDITION-NUMBER TRAP

$$\kappa(A^T A) = \kappa(A)^2$$

`AᵀA` squares the condition number, and Day 03 measured what that costs. In double precision
(`ε ≈ 2e-16`), the digits you keep are roughly `16 − log₁₀ κ`:

| `κ(A)` | `κ(AᵀA)` | Digits left from the normal equations |
|---|---|---|
| 10 | 100 | ~14 — fine |
| 10³ | 10⁶ | ~10 — fine |
| 10⁶ | 10¹² | ~4 — worrying |
| 10⁸ | 10¹⁶ | ~0 — **the answer is noise** |

And `κ = 10⁸` is not exotic: it is what you get from features measured in different units, or two
nearly collinear predictors with `ε = 1e-8` between them (Day 03's `[[1,1],[1,1+ε]]`, whose `κ` is
about `3e8`).

So the normal equations are *mathematically* correct and *numerically* the wrong algorithm. That
distinction is the one this month keeps making.

---

# 13. QR AS THE FIX

Factor `A = QR` with `Q` orthonormal columns and `R` upper triangular. Then

$$A^T A = R^T Q^T Q R = R^T R$$

so the normal equations become

$$R^T R \hat{x} = R^T Q^T b \quad\Longrightarrow\quad R\hat{x} = Q^T b$$

a triangular solve — cheap, and **without squaring the condition number**, because `Q` is orthogonal
and orthogonal transforms do not amplify error (Day 03, §12).

| Route | Work | Conditioning |
|---|---|---|
| normal equations | form `AᵀA` (`m·n²`), solve `n×n` | `κ(A)²` |
| QR | factor (`2m·n²`), two triangular solves | `κ(A)` |

Twice the work for the square root of the error. **This is why `numpy.linalg.lstsq` uses SVD by
default and QR when you ask for it — and why nobody serious calls `inv(A.T @ A)`.**

---

# 14. GRAM–SCHMIDT BY HAND ON THE SAME FIT

Columns: `a₁ = (1,1,1)`, `a₂ = (1,2,3)`.

**Step 1.** `‖a₁‖ = √3`, so `q₁ = (1,1,1)/√3`.

**Step 2.** `a₂ · q₁ = (1+2+3)/√3 = 6/√3 = 2√3`.

`v₂ = a₂ − (2√3)·q₁ = (1,2,3) − 2·(1,1,1) = (−1, 0, 1)`. Check orthogonality: `v₂ · q₁ = (−1+0+1)/√3 = 0` ✓.

`‖v₂‖ = √2`, so `q₂ = (−1, 0, 1)/√2`.

So

$$Q = \begin{pmatrix} 1/\sqrt3 & -1/\sqrt2 \\ 1/\sqrt3 & 0 \\ 1/\sqrt3 & 1/\sqrt2 \end{pmatrix}, \qquad
R = \begin{pmatrix} \sqrt3 & 2\sqrt3 \\ 0 & \sqrt2 \end{pmatrix}$$

`R`'s entries are exactly the two projections: `‖a₁‖` and `a₂·q₁` on the first row, `‖v₂‖` on the
diagonal. **`R` is a record of how much of each column was already present in the previous ones** — the
same "receipt" idea as `L` in Day 05.

---

# 15. WHY RᵀR = AᵀA

Check the worked factor:

$$R^T R = \begin{pmatrix} \sqrt3 & 0 \\ 2\sqrt3 & \sqrt2 \end{pmatrix}\begin{pmatrix} \sqrt3 & 2\sqrt3 \\ 0 & \sqrt2 \end{pmatrix} = \begin{pmatrix} 3 & 6 \\ 6 & 12+2 \end{pmatrix} = \begin{pmatrix} 3 & 6 \\ 6 & 14 \end{pmatrix}$$

which is §8's `AᵀA` exactly. This identity is a free test: **any QR implementation can be checked by
comparing `RᵀR` with `AᵀA`** — no reference answer needed, only the matrix you already have.

Notice also what `RᵀR` shows: `AᵀA`'s structure is *inherited* from `R`, and `R`'s condition number is
the square root of `AᵀA`'s. The squaring was hidden in the product, visible the moment you factor.

---

# 16. SOLVING WITH QR

$$Q^T b = \left(\frac{1+2+4}{\sqrt3},\ \frac{-1+0+4}{\sqrt2}\right) = \left(\frac{7}{\sqrt3},\ \frac{3}{\sqrt2}\right)$$

Then `R x̂ = Qᵀb`, bottom up:

- `√2 · b = 3/√2` → `b = 3/2` ✓
- `√3 · a + 2√3 · (3/2) = 7/√3` → multiply by `√3`: `3a + 9 = 7` → `a = −2/3` ✓

**Same coefficients as the normal equations, by a different route, with no `AᵀA` formed.** Two
independent derivations agreeing on `(−2/3, 3/2)` is the strongest evidence available without a
reference implementation — and it is exactly the kind of cross-check Day 05's §10 used for the
determinant.

---

# 17. HOUSEHOLDER IN ONE PARAGRAPH

Gram–Schmidt is easy to understand and **numerically fragile**: if a column is nearly a combination of
the previous ones, `v₂` is a difference of large nearly-equal quantities and loses digits.

Householder instead applies `n` reflections, each one chosen to zero out everything below the diagonal in
one column. Each reflection is orthogonal (`H = I − 2vvᵀ/vᵀv`, so `HᵀH = I`), so the transformation is
exactly stability-preserving, and it never subtracts nearly-equal quantities.

| Method | Cost | Stability |
|---|---|---|
| classical Gram–Schmidt | `2mn²` | poor when nearly dependent |
| modified Gram–Schmidt | `2mn²` | better, still not ideal |
| Householder | `2mn² − 2n³/3` | **backward stable — the standard** |

Which is why libraries use Householder, and why "I implemented QR with Gram–Schmidt and it works on my
example" is not evidence of correctness.

---

# 18. POLYNOMIALS AND THE VANDERMOND TRAP

Fitting a degree-`d` polynomial uses columns `1, x, x², …, x^d` — the **Vandermonde** matrix. Its
columns are nearly dependent as soon as `x` is in a narrow range, and `κ` grows exponentially in `d`.

| `d` | What happens |
|---|---|
| 1–3 | fine |
| 5 | coefficients start to swing |
| 9 | the fit can look perfect and the coefficients be meaningless |
| 15+ | catastrophic cancellation in `AᵀA`; the fit is noise |

Three fixes, in order of preference:

1. **use an orthogonal basis** (Chebyshev or Legendre) instead of powers of `x`;
2. **centre and scale `x`** first — turns a narrow range into `[−1, 1]` and cuts `κ` by orders of
   magnitude;
3. **regularise** (§20), accepting bias for stability.

Note that a high-`R²`, low-SSE fit with wild coefficients is the classic symptom of exactly this.

---

# 19. WEIGHTED LEAST SQUARES

If some measurements are more trustworthy, minimise `Σ wᵢ rᵢ²` instead:

$$A^T W A \hat{x} = A^T W b$$

which is the ordinary problem applied to `W^{1/2}A` and `W^{1/2}b` — **scaling the rows is the whole
trick**, and it is how you implement weighted least squares with an unweighted solver.

| Use | Weights |
|---|---|
| measurements with known variances | `wᵢ = 1/σᵢ²` |
| aggregated data (counts) | `wᵢ = nᵢ` |
| heteroscedastic noise | estimated variance per group |
| robust fitting | **wrong tool** — use `L1` or Huber, not weights |

The last row matters: down-weighting outliers is a soft version of deleting them, and it inherits the
same bias, silently.

---

# 20. RIDGE IS CONDITIONED LEAST SQUARES

$$\hat{x} = \arg\min_x \|Ax - b\|^2 + \lambda \|x\|^2 \quad\Longrightarrow\quad
(A^T A + \lambda I)\hat{x} = A^T b$$

The `λI` does one thing and one thing only: **it moves every eigenvalue of `AᵀA` up by `λ`**, so
`κ` drops from `σ²_max/σ²_min` to `(σ²_max + λ)/(σ²_min + λ)`.

| `λ` | Effect |
|---|---|
| 0 | ordinary least squares; singular if rank-deficient |
| small | stabilises the direction with the smallest singular value |
| large | shrinks all coefficients toward zero; bias grows |

Which reframes Day 04's "infinite solutions" problem: with `λ > 0` the solution is unique, and the one
you get is the **smallest-norm** member of the family — a tie-break chosen by the mathematics rather
than by the solver's mood.

It is also Day 03's "don't invert a nearly singular matrix" answered with a change of problem rather
than a change of algorithm: **regularisation fixes the question, not the arithmetic.**

---

# 21. LEVERAGE: NOT EVERY POINT COUNTS EQUALLY

The diagonal entries of `P` are the **leverages** `hᵢ = ∂ŷᵢ/∂yᵢ`: how much point `i` pulls its own
prediction.

For the worked fit, `P` is

```text
      [  5/6   1/3  -1/6 ]
  P = [  1/3   1/3   1/3 ]
      [ -1/6   1/3   5/6 ]
```

so `h = (5/6, 1/3, 5/6)`.

Three checks that make this believable:

- **`trace(P) = 5/6 + 1/3 + 5/6 = 2 = rank(A)`** ✓ — the number of parameters;
- **`P` is symmetric** ✓ — read the matrix, it is;
- **`P² = P`** — first entry: `(5/6)² + (1/3)² + (−1/6)² = 25/36 + 4/36 + 1/36 = 30/36 = 5/6` ✓.

And a fact that surprises everyone the first time: **the two extreme `x` values have leverage `5/6`, the
middle point only `1/3`.** Points far from the centre of the data have more say in the fit — which is
why an outlier at the edge can move a line dramatically while an outlier in the middle barely does.

`hᵢ` near `1` means the model is nearly interpolating that point, and `ℓ₂`-regularisation shrinks
exactly these.

---

# 22. WHAT LEAST SQUARES ASSUMES

Four assumptions, and the four ways real data breaks them:

| Assumption | Violation | Symptom |
|---|---|---|
| errors have mean zero | systematic bias | residuals do not sum to zero; fitted line too high |
| constant variance | heteroscedasticity | residual fan (§23) |
| errors uncorrelated | time or group structure | autocorrelated residuals |
| the model form is right | missing interaction, curvature | curved residual pattern |

Least squares is **optimal only under these assumptions**; otherwise it still gives *a* line, and the
word "best" quietly changes meaning. Concretely: with heavy-tailed noise, the `L2` fit is dragged by
outliers while an `L1` fit is not — Day 01's "the norm is a modelling decision", now with consequences.

---

# 23. THE RESIDUAL PLOT IS THE DIAGNOSIS

Look at `r` plotted against `ŷ` (or against `x`), not at `R²`:

| Pattern | Diagnosis |
|---|---|
| random scatter, constant width | assumptions roughly hold |
| a curve | the model is missing a term (add `x²`, or a transform) |
| a fan (wider to the right) | variance grows with the mean; log-transform, or weight |
| a few isolated points | outliers — investigate before deleting |
| a step or a gap | a missing categorical variable or a regime change |

`R² = 27/28` in §8 says nothing about which of these is true; the plot does. That is the same
argument as Day 17 of Month 02 (coverage is a signal, not a target), applied to a different metric.

Anscombe's quartet is the canonical demonstration: four datasets with identical means, variances,
correlations and fitted lines, four completely different pictures.

---

# 24. DEGREES OF FREEDOM AND σ̂

With `n` observations and `p` parameters:

$$\hat\sigma^2 = \frac{\text{SSE}}{n - p}$$

For the worked fit: `n = 3`, `p = 2`, so `σ̂² = (1/6)/1 = 1/6`, `σ̂ ≈ 0.408`.

Three points to take away:

1. **the denominator is `n − p`, not `n`** — you spent `p` degrees of freedom on the fit;
2. **`n = p` gives a division by zero**: a model with as many parameters as points fits exactly and tells
   you nothing (the interpolating case, and the reason `R²` is 1 and meaningless there);
3. **`σ̂` is in the units of `y`**, so it is the only error measure here you can talk about with a domain
   expert; `R²` is not.

---

# 25. LEAST SQUARES IN PRACTICE AND IN LIBRARIES

| Where | Form |
|---|---|
| linear regression | `lstsq(A, b)` — never `inv(AᵀA)` |
| polynomial fit | Vandermonde + QR, or an orthogonal basis |
| PCA reconstruction | `A ≈ U Σ Vᵀ`, and projection is `UUᵀ` |
| attention | `softmax(QKᵀ/√d)V` — a weighted projection, not a least-squares one |
| Kalman update | a weighted projection onto the observation space |
| neural network training | gradient descent on a loss, which for the squared loss has the same stationary point |

The last row is worth being precise about: **a converged linear model trained by gradient descent has
the same solution as the normal equations** — but the *path* is different, and that path is why
optimisation (Day 17) is a separate subject from linear algebra.

---

# 26. READING `lstsq` CODE

Five questions in order:

1. **is `A` full column rank?** If not, the answer depends on the solver's tie-break; know which
   (SVD → minimum norm; QR with pivoting → depends on `rcond`).
2. **is the intercept there?** Missing it is the most common cause of a "bad fit" that is a modelling
   error, not a solver error.
3. **are the columns on comparable scales?** Centring and scaling is `κ` management, not cosmetics.
4. **which algorithm ran?** `lstsq` (SVD), `qr`, or `inv(AᵀA)` — the third is the one to fix.
5. **is a residual reported?** Without it you cannot tell a good fit from a wrong sign.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `inv(AᵀA) @ Aᵀb` | `κ²`, silent garbage on collinear data | `lstsq` / QR |
| reporting `R²` as accuracy | compares to the mean, nothing else | report `σ̂` in units, plus a plot |
| adding features to raise `R²` | it always rises, even for noise | adjusted `R²`, or held-out data |
| no intercept when the data needs one | biased fit, residuals do not sum to zero | include it, or centre `y` |
| high-degree polynomial on raw `x` | Vandermonde conditioning | orthogonal basis, or centre/scale |
| down-weighting outliers to "fix" them | hides the observation, keeps the bias | investigate, or use a robust loss |
| deleting high-leverage points without a reason | removes the points carrying the most information | look at `hᵢ`, then decide |
| `σ̂` with denominator `n` | underestimates the noise | `n − p` |
| trusting the fit when `n ≈ p` | `R² = 1` and no information | more data, or fewer parameters |
| comparing `R²` across datasets | different baselines | compare `σ̂`, or cross-validated error |

---

# 28. CHEAT SHEET

```text
  minimise ||Ax - b||^2      (tall A, no exact solution)
  =>  A^T A x = A^T b        normal equations: small n x n system
  =>  P = A (A^T A)^-1 A^T   projection onto col(A):  P^2 = P, P^T = P
  =>  A^T r = 0              the residual is orthogonal to every column
```

```text
  A = QR          =>  R x = Q^T b        (no A^T A, so no kappa-squared)
  R^T R = A^T A                          (a free test for any QR)
  kappa(A^T A) = kappa(A)^2              digits lost ~ 16 - log10 kappa

  R^2 = 1 - SSE/SST      SST uses the mean of THIS data
  sigma^2 = SSE / (n - p)  units of y, the honest error
  leverage h_i = P_ii, sum h_i = rank(A) = p
```

```text
  with intercept:   [[n, Sx], [Sx, Sxx]] [a, b] = [Sy, Sxy]
  no intercept:     b = Sxy / Sxx    (SSE never smaller than with an intercept)
  ridge:            (A^T A + lambda I) x = A^T b   -> unique, smallest norm
  weighted:         minimise sum w_i r_i^2  ==  scale rows by sqrt(w_i)
```

---

# 29. EXERCISES, WORKED BY HAND

1. **The worked fit, again.** Redo §8 from scratch on paper. Confirm `(−2/3, 3/2)`, that the residuals
   sum to zero, and that `Σx·r = 0`.
2. **The projection matrix.** Verify one more entry of `P² = P` than §21 did, and check `trace(P) = 2`.
3. **Add a point.** Append `(4, 4)` to the data and re-solve. Predict first: the slope should drop,
   because the new point lies below the current line's extrapolation `−2/3 + 6 = 16/3 ≈ 5.33`.
4. **No intercept.** Compute the fit for `y = bx` on the same three points, and show its `SSE` is larger
   than `1/6`. Explain in one sentence why it had to be.
5. **QR by hand.** Run Gram–Schmidt on the columns of `A = [[1,0],[0,1],[1,1]]` and confirm `RᵀR = AᵀA`.
6. **Conditioning.** For `ε = 1e-6`, write down `AᵀA` for `A = [[1,1],[1,1+ε]]`, estimate `κ(A)`, and
   state how many digits the normal equations leave you.
7. **Leverage.** For a fifth point added at `x = 10`, compute its leverage and explain why it is close to
   1.

---

# 30. ASSESSMENT

1. Why does a tall system usually have no solution?
2. What replaces "solution", and what is being minimised?
3. State the geometric characterisation of the least-squares answer.
4. Write the projection matrix and prove `P² = P` in one line.
5. Derive the normal equations from "the residual is perpendicular to the column space".
6. What two things must always be true of the residuals of a fit with an intercept?
7. Why is `R²` not a measure of accuracy, and what should be reported instead?
8. State the condition-number theorem and its practical consequence.
9. Why does QR avoid the problem the normal equations have?
10. What does `λ` in ridge do to the eigenvalues, and to the solution you get?

---

# 31. WHAT COMES NEXT

Day 07 — **Determinants: volume, orientation, invertibility.**
Week 1 closes with the scalar that summarises a square matrix: what it measures geometrically, how
elimination produces it for free, and why it is a better intuition than a test.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
tall systems have no solution; least squares minimises ||Ax - b||^2
the answer is the projection of b onto col(A)
A^T A x = A^T b  <=>  the residual is perpendicular to every column
P = A (A^T A)^-1 A^T,  P^2 = P,  P^T = P,  trace(P) = rank(A)
with an intercept the residuals sum to zero, always
R^2 compares to this dataset's mean, and rises when you add any column
sigma_hat = sqrt(SSE/(n-p)) is the error in the units of y
kappa(A^T A) = kappa(A)^2, so solve with QR: R x = Q^T b
R^T R = A^T A is a free test of any QR factorisation
ridge adds lambda to every eigenvalue: unique, smallest-norm, biased
```

## The Two Questions Before Fitting

1. Is the design matrix full column rank, and are its columns on comparable scales?
2. Which algorithm ran — SVD, QR, or `inv(AᵀA)`?

## Checklist

- [ ] The model's design matrix includes an intercept when the data needs one.
- [ ] The solution comes from `lstsq`/QR, never from `inv(AᵀA)`.
- [ ] The residuals are checked to sum to zero (with intercept) and to be orthogonal to `A`.
- [ ] `R²` is reported next to `σ̂`, and neither is called "accuracy".
- [ ] The residual plot has been looked at, not just the numbers.
- [ ] Degrees of freedom `n − p` are used for the noise estimate.
- [ ] High-degree polynomial fits use an orthogonal basis or centred/scaled `x`.
- [ ] `A`'s rank is known before fitting, and the tie-break of a deficient solve is stated.
- [ ] Any regularisation is described as a bias, not as a fix.
- [ ] README banner reads `DAY 06 OF 30`.
- [ ] Months 01–02 still pass in CI (no code shipped today, so nothing new to break).

---

<div align="center">

# THE BEST FIT IS A SHADOW.

### Day 06 — Projections and Least Squares

*The residual is perpendicular to everything you fitted.
That is the answer, stated as a picture.*

</div>
