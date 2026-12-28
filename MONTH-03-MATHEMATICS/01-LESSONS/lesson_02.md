<div align="center">

<img src="https://img.shields.io/badge/MONTH_03-MATHEMATICS-7C3AED?style=for-the-badge" />

# DAY 02 — MATRICES AS TRANSFORMATIONS

### ROTATE · SCALE · SHEAR · REFLECT · COMPOSE

<img src="https://img.shields.io/badge/LINEAR_ALGEBRA-MATRICES-7C3AED?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-01-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-03-DAY_02-16A34A?style=for-the-badge" />

<br>

**32 CHECKS · 3 LINES OF 2×2 · 1.8e-15 ERROR · 0 LIBRARIES**

*A matrix is a function on points,
and functions do not commute.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. A Matrix Is a Function
3. Two Readings of the Product
4. Why Rows Are the Standard Reading
5. Linearity, and What It Buys
6. The Origin Is Fixed
7. Four Transformations, Three Lines of Arithmetic
8. Rotation
9. Rotation Preserves Length, Measured
10. Scaling
11. Shear
12. Reflection
13. Composition: Functions Do Not Commute
14. Order in Code: `compose(R, S)` Applies `S` First
15. The Fold-Direction Bug
16. Associativity
17. Transpose and Its Product Rule
18. Homogeneous Coordinates
19. Rotating About a Point
20. Shape Errors Are Pipeline Diagnosis
21. Where This Appears in AI
22. What a Matrix Destroys
23. The Cost of a Matrix Product
24. Reading Code That Uses Matrices
25. Testing a Transformation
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

- Write `matvec` and `matmul` from the definition, and explain the two readings of a product.
- Prove linearity numerically: `A(u+v) = Au + Av`, `A(cv) = c(Av)`.
- Apply rotation, scaling, shear and reflection, and say what each preserves.
- Explain why `R·S ≠ S·R` with a point that moves to two different places.
- Predict the result of `compose(A, B)` correctly, and avoid the fold-direction bug.
- Explain why a 2×2 matrix cannot translate, and use a 3×3 one to do it.

---

# 2. A MATRIX IS A FUNCTION

Yesterday a vector was a point. Today a matrix is **a function on points**:

$$A : \mathbb{R}^n \rightarrow \mathbb{R}^m, \qquad A(x) = Ax$$

Which means everything you know about functions applies: they compose, they do not always commute,
some are invertible, and the order you apply them in is part of what they mean.

That reframing is the day. A matrix is not a table of numbers that happens to be rectangular; it is a
**rule that moves every point of space somewhere** — and the table is just how the rule is written
down.

---

# 3. TWO READINGS OF THE PRODUCT

$$(Av)_i = \sum_j A_{ij} v_j$$

Two ways to read it, and both are correct:

**Rows of dots.** Each output component is the dot product of one row with $v$:

```text
  A = [[1,2,3],[4,5,6]]   v = (1,1,1)
  rows of dots           (6, 15)
```

The first output is `1+2+3`, the second is `4+5+6`.

**Weighted columns.** The output is a linear combination of $A$'s columns, weighted by $v$:

```text
  weighted columns       (6, 15)   (identical by definition)
  the third column alone (3, 6)   (weight 1 on column 3)
```

The second reading is the one that explains the world: **the columns of $A$ are where the basis
vectors land.** Feed `(1,0,0)` and you get column 1; feed `(0,0,1)` and you get column 3. A matrix is
therefore *completely described by where it sends the unit vectors* — which is why `rotation(90)`
needs only two facts to be written down.

The lab computes both readings and asserts they agree, because a disagreement would mean one of the
two implementations is wrong.

---

# 4. WHY ROWS ARE THE STANDARD READING

Both readings are used in practice, for different reasons:

| Reading | Natural for | Cost |
|---|---|---|
| rows of dots | a matrix as $m$ linear functionals | one dot product per output — cache-unfriendly |
| columns | a matrix as a transformation | one axpy per input column — cache-friendly |

An "axpy" is `y += a·x`: the inner loop of every BLAS library. The column reading is why a matrix
product on a CPU is a sequence of vector additions, and why GPUs (which do both well) became the
default for anything large.

So: **reason with rows, implement with columns.** The lab writes rows for clarity and columns to
prove they match.

---

# 5. LINEARITY, AND WHAT IT BUYS

A map is linear if it respects addition and scaling:

$$A(u + v) = Au + Av, \qquad A(cv) = c(Av)$$

```text
  A(3x)                  (4.5, 18)
  3(Ax)                  (4.5, 18)
  A(x + y)               (3, 12)
  Ax + Ay                (3, 12)
```

Two consequences that make everything else tractable:

1. **you only need to know where the basis vectors go.** The whole map follows by linearity, which
   is exactly the columns reading;
2. **you can decompose any input.** `v = 2·e₁ - 1·e₂` means `Av = 2·Ae₁ - 1·Ae₂` — no need to
   multiply the whole matrix.

Linearity is also the assumption most often violated by code that *looks* linear: a normalisation
step, a `max`, a batch-dependent statistic. Those are still functions, just not linear ones, and the
columns reading no longer describes them.

---

# 6. THE ORIGIN IS FIXED

The sharpest consequence of linearity: put $v = 0$.

$$A(0) = 0 \quad \text{for every matrix}$$

```text
  any 2x2 map sends (0,0) to    (0, 0)
  even shear·scale sends it to  (0, 0)
```

So **no 2×2 matrix can translate.** Translation moves the origin, and a linear map cannot. This is
not a limitation of the notation; it is a statement about what linear means.

Everything that *does* translate (moving a character in a font, offsetting a coordinate frame,
shifting an image) is therefore **affine**, not linear: a linear map plus an offset. §18 shows how a
third coordinate makes the offset part of the matrix, which is why every graphics API uses 4×4
matrices for 3-D work — the fourth coordinate is there to carry the translation.

---

# 7. FOUR TRANSFORMATIONS, THREE LINES OF ARITHMETIC

| Transformation | Matrix | Effect | Preserves |
|---|---|---|---|
| rotation by θ | $\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$ | turns | length, angle, area |
| scaling | $\begin{pmatrix}s_x & 0\\ 0 & s_y\end{pmatrix}$ | stretches axes | direction of the axes only |
| shear | $\begin{pmatrix}1 & k\\ 0 & 1\end{pmatrix}$ | slants | area, one axis |
| reflection | $\begin{pmatrix}-1 & 0\\ 0 & 1\end{pmatrix}$ | mirrors | length, area magnitude, flips orientation |

Note that the table's last column is what people actually reason with: **"what does this
transformation preserve?"** is a more useful question than "what are its entries?", and it is the one
that predicts behaviour on new data.

---

# 8. ROTATION

```text
  rotate  90°  (1,0) →   (0, 1)
  rotate 180°  (1,0) →   (-1, 0)
  rotate 360°  (0.3,-0.7) → (0.3, -0.7)
  rotate 30° then 45°    (0.2588, 0.9659)   equals rotate 75°  (0.2588, 0.9659)
```

Where the matrix comes from, in three steps:

1. the first column is where `(1,0)` goes: `(cos θ, sin θ)` — that is the definition of sine and cosine;
2. the second column is where `(0,1)` goes: it must be perpendicular and to the left, so
   `(-sin θ, cos θ)`;
3. the matrix is those two columns side by side.

That is the columns reading (§3) doing all the work: **you never derive the rotation matrix, you look
at where the basis vectors go.**

The composition result is worth a second look: rotating by 30° and then 45° equals rotating by 75°,
exactly (to 1e-16). Rotations form a group — closed under composition, with an identity and
inverses — which is why repeated small rotations do not accumulate error the way naive
repeated scaling would.

---

# 9. ROTATION PRESERVES LENGTH, MEASURED

```text
  rotation preserves length, worst error over 200 points: 1.78e-15
```

Two hundred random points, random angles up to 720°, and the maximum change in length is 1.8e-15 —
one part in a quadrillion, which is the floating-point noise floor for this arithmetic.

This is what a **float comparison with a tolerance** looks like when applied to a real invariant:
`==` would fail on almost every point, and a tolerance of `1e-12` passes while still catching a
genuinely broken rotation.

Rotations are the reason `1e-12` is this month's default tolerance: a correct implementation cannot
do better than a few ulps, so any tolerance tighter than ~1e-14 would be testing the hardware.

---

# 10. SCALING

```text
  scale (2,3)  (1,1) →   (2, 3)
```

Scaling is diagonal, which means it acts on the axes independently. Three practical notes:

- **non-uniform scaling changes angles.** `(3,1)` and `(1,0)` were at some angle; after scaling by
  `(2,1)` the angle changes. This is why "normalise your features" exists: gradient descent on
  unnormalised axes is descent in a space where "a step of the same size" means different things in
  different directions;
- **scaling by zero destroys information** — the matrix becomes singular, and no inverse exists
  (Day 03). `sx = 0` is how you flatten a space;
- **scaling does not commute with rotation**, which is §13 and the single most common bug in graphics
  and in ML preprocessing pipelines.

---

# 11. SHEAR

```text
  shear k=1    (1,0) →   (1, 0)   (0,1) → (1, 1)
```

Shear slides one axis along the other. It is worth understanding for one reason: **it is not a
rotation, although it can look like one.** A sheared square becomes a parallelogram with the same
area and the same base — the angles change, the heights do not.

Where it appears:

- **data augmentation** (a sheared image is a realistic variation);
- **the effect of correlated features**: a correlation matrix's off-diagonal entries apply a shear to
  the data's shape, which is exactly what PCA rotates away (Day 11);
- **`k` large** is numerically nasty: a matrix with a large off-diagonal has a large condition number
  (Day 12).

---

# 12. REFLECTION

```text
  reflect in y (2,5) →   (-2, 5)
```

Reflection flips one axis. Two facts:

1. **it preserves lengths and areas**, so it looks harmless in any distance-based metric — which is
   why it survives unnoticed in data;
2. **it reverses orientation**, and that is the one thing it does that rotation cannot. A rotation
   preserves handedness; a reflection swaps left and right.

The algebraic signature of that difference is the determinant's sign: rotations have `+1`, reflections
have `-1`. Day 07 makes this precise; today, the geometric statement is enough — **a reflection is
the transformation you cannot reach by turning.**

---

# 13. COMPOSITION: FUNCTIONS DO NOT COMMUTE

```text
  rotate 90° then scale (2,1)   (0, 1)
  scale (2,1) then rotate 90°   (0, 2)
```

The same two operations, the same point, two different results — and neither is an error. This is the
whole of the day in two lines.

Why they differ, geometrically:

- **rotate then scale (2,1)**: the rotated point lands on the y-axis, where the scale factor is 1, so
  it stays at length 1;
- **scale then rotate**: the point is stretched to length 2 along x *before* turning, so it arrives
  at length 2 on the y-axis.

The general rule: **matrix multiplication is composition, and composition reads right to left.**
`R·S` means "apply `S` first", because `(R·S)v = R(Sv)`.

| Statement | Truth |
|---|---|
| `R·S = S·R` | false in general |
| `R·S = S·R` for rotations only | true (they commute) |
| diagonal matrices commute with each other | true |
| a rotation and a non-uniform scale commute | **false** |

That third row is why `x += 1` and `x *= 2` cannot be reordered in code either.

---

# 14. ORDER IN CODE: `compose(R, S)` APPLIES `S` FIRST

The lab's helper is named for the composition it returns:

```python
def compose(*transformations):
    """compose(A, B) returns the single matrix that applies B first, then A."""
```

```text
  compose(R,S) applied to v     (0, 2)   (S first)
  compose(S,R) applied to v     (0, 1)   (R first)
```

Note that `compose(R, S)` returns the matrix `R·S`, and applying it applies `S` first. That
asymmetry between **the order you list arguments** and **the order things happen** is the source of
more bugs than any other convention in linear algebra code.

Two defences, both worth using:

1. **name it for the effect, not the algebra**: `rotate_then_scale(...)` or
   `compose(applied_last=R, applied_first=S)`, never a bare `compose(a, b)`;
2. **write one test with a point that distinguishes the orders**. `(1,0)` under `R` and `S(2,1)` gives
   `(0,1)` or `(0,2)` — a single assertion that fails the moment someone swaps the arguments.

The lab does both, and the second one is why the bug cannot silently return.

---

# 15. THE FOLD-DIRECTION BUG

```text
  folding [R,S,H] left to right (0.5, 1)
  folding [R,S,H] right to left (0, 2)
```

A list of transformations plus a `reduce` is the same problem in a different costume:

```python
for item in operations:              # left to right: first item touches the point first
    point = apply(item, point)

for item in reversed(operations):    # right to left: last item touches it first
    point = apply(item, point)
```

Both look reasonable, and they disagree. The rule that settles it: **decide what the list means
before writing the loop, and put it in the function name.** "Operations in the order they should be
applied" and "matrices in product order" are two different lists, and the second one runs backwards.

In ML this appears as a preprocessing pipeline: `STANDARDISE → PCA → MODEL`. Applying them in the
reverse order at inference time gives plausible-looking numbers and nonsense predictions, which is
why production pipelines store the *fitted* transformers as data rather than as code.

---

# 16. ASSOCIATIVITY

```text
  associativity (RS)H = R(SH)   True
```

Matrix multiplication is associative, which means **parenthesisation does not change the result** —
only order does. That is what makes it legal to write `R·S·H` without brackets, and it is the reason
a chain of transformations can be **collapsed into one matrix** that is applied once:

$$v \mapsto R(S(Hv)) = (R S H) v$$

This is a real optimisation, not a curiosity: for a million points and three transformations, you
either do three million matrix–vector products or **precompute one matrix** and do a million. The
cost matters the moment a rendering or inference loop appears.

---

# 17. TRANSPOSE AND ITS PRODUCT RULE

```text
  (A^T)^T == A                  True
  (B B^T)                       ((5, 11, 17), (11, 25, 39), (17, 39, 61))
  B·I == I·B == B               True
```

Three facts to keep:

1. **transpose flips rows and columns** — a linear map $\mathbb{R}^2 \to \mathbb{R}^3$ becomes one
   $\mathbb{R}^3 \to \mathbb{R}^2$;
2. **$(AB)^T = B^T A^T$** — the order reverses, exactly like composition;
3. **`B·Bᵀ` is always symmetric**, which is why covariance matrices, Gram matrices and
   `XᵀX` in regression are symmetric, and why the algorithms that exploit symmetry (Cholesky,
   eigen-decomposition) apply to them.

The measured example is worth reading: `B` is 3×2, `B·Bᵀ` is 3×3 and symmetric. That structure is
not a coincidence, it is enforced by the definition.

---

# 18. HOMOGENEOUS COORDINATES

```text
  a 3x3 translation handles it  (4, -1, 1)   (1,1,1) + (3,-2)
```

Add a third coordinate that is always 1:

$$(x, y) \rightsquigarrow \begin{pmatrix} x \\ y \\ 1 \end{pmatrix}, \qquad
T(dx,dy) = \begin{pmatrix} 1 & 0 & dx \\ 0 & 1 & dy \\ 0 & 0 & 1 \end{pmatrix}$$

Now translation *is* a linear map, in one dimension higher. The cost: one extra coordinate, one extra
row and column; the benefit: **rotation, scaling, shear, reflection and translation all live in the
same algebra**, so they compose, invert and concatenate with no special cases.

Why this matters beyond graphics:

| Use | Why homogeneous |
|---|---|
| graphics / CAD | every transform is one 4×4 matrix |
| robotics | frame transforms compose as matrix products |
| projective geometry | perspective divide is a homogeneous projection |
| neural rendering / NeRF | camera rays and poses as 4×4 matrices |

The invariant to remember: **the last coordinate stays 1 for points, and 0 for directions.** A
translation moves points but not directions — the difference between "where am I" and "which way am
I facing", encoded in one extra number.

---

# 19. ROTATING ABOUT A POINT

```text
  (2,1) rotated 90° about origin  (-1, 2, 1)
  (2,1) rotated 90° about (2,1)   (2, 1, 1)   (itself: the centre is fixed)
  (3,1) rotated 180° about (2,1)  (1, 1, 1)
```

Three matrices, in this order:

$$T(c) \; R(\theta) \; T(-c)$$

Read right to left: **move the centre to the origin, rotate, move it back.** That is the only way to
rotate about a point when your only rotation is about the origin.

Two checks that make the composition trustworthy:

- **the centre must not move.** `(2,1)` rotated about `(2,1)` returns `(2,1)` — a fixed point, and
  the digital equivalent of a sanity check;
- **a 180° rotation about `(2,1)` maps `(3,1)` to `(1,1)`** — halfway between them, which is what a
  half-turn about a centre means.

This construction is the standard argument for why composition order matters: written in the other
order (`R · T(c) · T(-c) = R`), the translation cancels and the point rotates about the origin — a
bug that produces a plausible image in the wrong place.

---

# 20. SHAPE ERRORS ARE PIPELINE DIAGNOSIS

```text
  matvec shape   cannot multiply a 2x2 matrix by a 3-dimensional vector
  matmul shape   cannot multiply a 1x2 matrix by a 1x2 one
```

Both messages name both shapes, which is the whole point: in a real system the error you will see is

```text
RuntimeError: mat1 and mat2 shapes cannot be multiplied (32x768 and 512x768)
```

and the diagnosis is immediate — **the layers were wired with an output width that does not match the
next layer's input width.** An error that names shapes is a diagnosis; "invalid operation" is a
support ticket.

The lab raises `ShapeError` rather than broadcasting, padding or transposing "helpfully". Silent
fixes are how a wrong model trains successfully and predicts nonsense.

---

# 21. WHERE THIS APPEARS IN AI

| Place | Matrix | What it does |
|---|---|---|
| a linear layer | `W` (out×in) | `y = Wx + b` — a learned linear map |
| attention | `QKᵀ` | scores are dot products between all pairs |
| embedding projection | `W` | maps one space into another |
| batch normalisation | diagonal | per-feature scaling and shift |
| PCA | rotation | changes basis to the principal directions |
| image augmentation | 3×3 | rotate, scale, shear, flip, translate |
| LoRA | low-rank `A·B` | an update constrained to a small subspace |

Every one of these is the same object: a function on points, composed with others, applied in the
order the code says. The difference between a working model and a mysterious one is usually whether
you can say **which space each matrix maps between**.

---

# 22. WHAT A MATRIX DESTROYS

A matrix can only lose information, never create it. The relevant question is **how much**:

| Matrix | Loses | Consequence |
|---|---|---|
| rotation | nothing | invertible, length preserved |
| scaling by `(2,3)` | nothing | invertible, stretches |
| scaling by `(2,0)` | everything along y | singular, no inverse |
| shear | nothing | invertible, area preserved |
| projection onto a line | everything off the line | singular |

A singular matrix cannot be inverted, which means the information is gone — and no amount of
algebra brings it back. Day 03 (inverse) and Day 04 (rank) make this precise; today the intuition is
enough: **flatten a space and you cannot unflatten it.**

This is also the honest way to think about compression, embeddings and low-rank adapters: they are
matrices that lose something on purpose, and the engineering question is *what* they lose.

---

# 23. THE COST OF A MATRIX PRODUCT

For `A` (m×n) and `B` (n×p), the naive product costs `m·n·p` multiplications.

| Case | Operations | Note |
|---|---|---|
| 4×4 × 4×4 | 64 | nothing to optimise |
| 768×768 × 768×768 | 4.5 × 10⁸ | one layer, one token |
| batch of 1,024 tokens × 768 × 768 | 4.6 × 10¹¹ | why GPUs exist |
| 1536-dim search over 10⁶ vectors | 1.5 × 10⁹ | why vector indexes exist |

Two consequences worth carrying:

1. **collapsing a chain into one matrix** turns `k` products into one (§16);
2. **the cost is in the multiplication, not the loop** — which is why the constant factor of an
   implementation is dominated by memory access, and why the column reading (§4) is faster than the
   row reading for the same arithmetic.

---

# 24. READING CODE THAT USES MATRICES

A procedure that works on any codebase:

1. **find the shapes.** Write the shape next to every matrix name; the product is only legal if the
   inner dimensions match;
2. **decide what space each one maps.** "768 → 512" is a projection into a smaller space; "512 → 768"
   is an expansion;
3. **check the order.** Which is applied first, and does the code say so in a name?
4. **check the offset.** Is there a `+ b`, and is it being broadcast correctly?
5. **look for the origin.** If the transform needs to translate, there must be a homogeneous
   coordinate somewhere — and if there is not, the translation is missing.

Point 5 catches a surprising number of bugs: a rotation applied to a mesh around the wrong pivot, a
camera transform that ignores the camera's position, an image augmentation that scales but does not
translate, so the object drifts out of frame.

---

# 25. TESTING A TRANSFORMATION

Four test shapes, in increasing order of value:

| Test | Catches |
|---|---|
| apply to a basis vector | the matrix is written correctly |
| an invariant (length, area, fixed point) | the transformation means what you claim |
| two orders give different results | a swapped argument |
| compose then apply equals apply then apply | an algebra bug in the composition |

```python
assert close_vector(matvec(rotation(90), (1, 0)), (0, 1))          # basis
assert close(length(moved), length(point))                          # invariant
assert not close_vector(lhs, rhs)                                    # order sensitivity
assert close_vector(matvec(compose(a, b), v), matvec(a, matvec(b, v)))  # composition
```

The third test is the one nobody writes, and it is the one that documents the convention. **A test
that asserts two orders differ is a test that explains the API.**

---

# 26. THE LAB YOU RAN

`lesson_02.py` is a 2×2 and 3×3 transformation toolkit in pure Python: `matvec` (twice, two readings),
`matmul`, `transpose`, `compose`, and the four transformations plus homogeneous translation.

```text
TWO READINGS OF THE SAME PRODUCT
  rows of dots           (6, 15)
  weighted columns       (6, 15)   (identical by definition)
  the third column alone (3, 6)   (weight 1 on column 3)

LINEARITY, CHECKED
  A(3x) (4.5, 18) = 3(Ax)   ·   A(x+y) (3,12) = Ax+Ay   ·   A·0 = (0,0,0)

THE TRANSFORMATIONS
  rotate  90°  (1,0) →   (0, 1)
  scale (2,3)  (1,1) →   (2, 3)
  shear k=1    (1,0) →   (1, 0)    (0,1) → (1, 1)
  rotation preserves length, worst error over 200 points: 1.78e-15
  rotate 30° then 45° (0.2588, 0.9659) = rotate 75°

ORDER IS THE WHOLE SUBJECT
  rotate 90° then scale (2,1)   (0, 1)
  scale (2,1) then rotate 90°   (0, 2)
  compose(R,S) applied to v     (0, 2)   (S first)
  R·S equals S·R?               False
  folding [R,S,H] left to right (0.5, 1)
  folding [R,S,H] right to left (0, 2)
  associativity (RS)H = R(SH)   True

TRANSPOSE AND IDENTITY
  (A^T)^T == A  True      (B·Bᵀ) symmetric  True      B·I == I·B == B  True

AFFINE: THE ORIGIN IS FIXED
  any 2x2 map sends (0,0) to (0,0); a 3x3 translation gives (4, -1, 1)

ROTATING ABOUT A POINT
  (2,1) about origin  (-1, 2, 1)      about (2,1)  (2, 1, 1)      (3,1) by 180°  (1, 1, 1)

REFUSALS
  matvec shape   cannot multiply a 2x2 matrix by a 3-dimensional vector
  matmul shape   cannot multiply a 1x2 matrix by a 1x2 one

32/32 transformation checks passed
```

**The first run failed 7 of 32 checks, and every failure was a wrong expectation, not a wrong
formula.** The record, because it is the day's real lesson:

| Failed check | What was actually wrong |
|---|---|
| a single column recovered with a unit weight | I fed `(1,0,0)` to a matrix whose third column I meant — `(0,0,1)` was the weight |
| every linear map fixes the origin | the matrix was 3×2, so the answer is a 3-tuple; I compared to a 2-tuple |
| shear fixes `(0,1)` and moves `(1,0)` | the labels were swapped: `k·y` added to `x` fixes `(1,0)`, not `(0,1)` |
| rotate-then-scale moves to `(2,0)` | it lands at `(0,1)`; I had composed the two operations in my head in the other order |
| scale-then-rotate moves to `(0,1)` | it lands at `(0,2)`; same mistake, mirrored |
| compose(R,S) applies S first | the code was right and my expected value was the *other* composition |
| compose(S,R) applies R first | same, mirrored |

Seven failures, one broken formula (none), three distinct mental errors — **weight on the wrong
column, arity of a result, and order of composition** — and the last two are precisely the mistakes
this lesson is about. A hand-computed expectation that disagrees with the code is the cheapest
possible way to find out you were reasoning backwards.

The two lessons, stated once:

1. **the tests were the only reason I noticed.** The printed output looked plausible in every case;
   `(0, 1)` versus `(0, 2)` is not something you spot by reading.
2. **a failed check is information, not an obstacle.** Three of the seven taught me the convention I
   had been about to document incorrectly.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `compose(a, b)` with no name for the order | silent reversed pipeline | name the effect, or use keywords |
| assuming `AB = BA` | wrong result, no error | one test asserting two orders differ |
| rotating about the origin when the centre matters | the model is in the wrong place | `T(c) R T(-c)`, and assert the centre is fixed |
| translating with a 2×2 matrix | impossible; the bug hides as "no effect" | homogeneous coordinates |
| broadcasting away a shape mismatch | wrong model trains successfully | raise, with both shapes named |
| `==` on transformed coordinates | tests fail at 1e-17 | tolerance, and print the error |
| recomputing a chain per point | k× the work | collapse to one matrix |
| forgetting that scaling changes angles | wrong normalisation assumptions | standardise before scaling-dependent steps |
| treating a singular matrix as "nearly fine" | inverse explodes | detect and refuse (Day 03) |
| applying a preprocessing list in reverse | plausible numbers, nonsense output | store the fitted transformers, in order |

---

# 28. CHEAT SHEET

```python
matvec(A, v)      = tuple(sum(a*x for a, x in zip(row, v, strict=True)) for row in A)
matmul(A, B)      = tuple(tuple(sum(A[i][k]*B[k][j] for k in range(n)) for j in cols) for i in rows)
transpose(A)      = tuple(zip(*A, strict=True))          # (AB)^T = B^T A^T
compose(A, B)     = matmul(A, B)                          # applies B first
matvec(compose(A, B), v) == matvec(A, matvec(B, v))       # the definition of composition
```

```
rotation(θ) = [[cos, -sin], [sin, cos]]     preserves length and orientation
scaling(sx, sy) = [[sx, 0], [0, sy]]        non-uniform scaling changes angles
shear(k) = [[1, k], [0, 1]]                 preserves area, slant the axis
reflection = [[-1, 0], [0, 1]]              preserves length, flips orientation
translate(dx, dy) needs 3x3 and (x, y, 1)

(AB)v = A(Bv):  right to left, always
AB != BA in general; rotations commute with each other only
A·0 = 0:  no 2x2 matrix can translate
(RS)H = R(SH): parenthesisation is free, order is not
```

---

# 29. EXERCISES

1. **Write the rotation matrix from its columns.** Without looking: where does `(1,0)` go under a
   30° rotation? Where does `(0,1)` go? Assemble the matrix, then check against the lab.
2. **Find the fixed point.** Which points does `shear(2)` leave unchanged? Prove it algebraically and
   with code.
3. **Build a mirror line at 45°.** Compose rotations and a reflection so that `(1,0)` maps to `(0,1)`
   and `(1,1)` stays `(1,1)`. Verify both facts.
4. **Rotate an image by hand.** Take a 3×3 grid of numbers, rotate it 90° with a matrix on
   coordinates, and confirm the result is the transpose-with-flip you would expect.
5. **Break the order.** In the lab, swap the arguments to `compose` in `rotate_about` and print the
   result. Explain the number you get.
6. **Measure the collapse.** Time 100,000 points through three transformations, then through one
   collapsed matrix. Report both.

---

# 30. ASSESSMENT

1. Why is a matrix better described as a function than as a table?
2. Give both readings of `Av` and one thing each explains.
3. What does linearity let you avoid computing, and what does it forbid?
4. Why can no 2×2 matrix translate the origin, and what is the workaround?
5. What does each of rotation, scaling, shear and reflection preserve?
6. Why does `R·S` apply `S` first?
7. Why is `(RS)H = R(SH)` useful in practice, not just in theory?
8. State the transpose product rule and one matrix that is symmetric because of it.
9. What does a homogeneous coordinate of 1 mean versus 0?
10. Why is `T(c) R T(-c)` the only way to rotate about a point?

---

# 31. WHAT COMES NEXT

Day 03 — **Matrix multiplication, transpose, and the inverse.**
Composition is multiplication; today that was asserted and used. Tomorrow it is derived properly:
why `(AB)ᵀ = BᵀAᵀ`, what an inverse means geometrically, how to compute one by elimination, and why
"just invert the matrix" is one of the most expensive sentences in numerical computing.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a matrix is a function on points, not a table
rows of dots for reasoning, weighted columns for implementing
columns of A are where the basis vectors land
linearity: A(u+v) = Au + Av, A(cv) = c(Av)
A·0 = 0, so no 2x2 matrix translates: use (x, y, 1)
rotation preserves length and orientation; reflection flips orientation
(AB)v = A(Bv): composition reads right to left
AB != BA; rotations commute with each other, nothing else does
(RS)H = R(SH): collapse a chain into one matrix
rotate about a point with T(c) R T(-c), and assert the centre is fixed
```

## The Two Questions Before Any Chain of Matrices

1. Which space does each matrix map between, and do the inner shapes match?
2. Which one is applied first, and does the code's name say so?

## Checklist

- [ ] Every matrix has its shape written down next to it.
- [ ] Composition order is named in the function, not implied by argument order.
- [ ] A test asserts that two orders give different results.
- [ ] Invariants are tested: length under rotation, area under shear, fixed point of a centre.
- [ ] Translation uses homogeneous coordinates where it is needed.
- [ ] Shape mismatches raise, with both shapes named.
- [ ] Float comparisons use a tolerance, and the error is printed when they fail.
- [ ] Chains of transforms are collapsed where the loop is hot.
- [ ] Singular transforms are detected rather than inverted.
- [ ] `python MONTH-03-MATHEMATICS/02-PYTHON-CODE/lesson_02.py` exits 0.
- [ ] `ruff check` passes, and Months 01–02 still pass.

---

<div align="center">

# FUNCTIONS DO NOT COMMUTE.

### Day 02 — Matrices as Transformations

*Same two operations, same point, two answers.
Neither of them is an error.*

</div>
