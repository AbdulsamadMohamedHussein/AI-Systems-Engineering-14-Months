<div align="center">

<img src="https://img.shields.io/badge/MONTH_03-MATHEMATICS-7C3AED?style=for-the-badge" />

# DAY 01 — VECTORS AND SIMILARITY

### NORMS · DOT PRODUCT · COSINE · THE TWO TRAPS

<img src="https://img.shields.io/badge/LINEAR_ALGEBRA-VECTORS-7C3AED?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-01-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-03-DAY_01-16A34A?style=for-the-badge" />

<br>

**28 CHECKS · 1,000 RANDOM PAIRS · 2 TRAPS · 0 LIBRARIES**

*A vector is a direction and a length.
Know which one your metric uses.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Vectors First
3. Three Views of the Same Object
4. Vector Spaces, Briefly
5. Dimension and the Mismatch
6. Arithmetic: What Is Allowed
7. Norms: Three Ways to Measure Length
8. Which Norm, When
9. Unit Vectors and Normalisation
10. The Zero Vector Has No Direction
11. The Dot Product, Three Ways
12. Cauchy–Schwarz
13. Angles
14. Cosine Similarity
15. Where Cosine Is Used
16. Trap One: Magnitude Versus Direction
17. Trap Two: 1 − Cosine Is Not a Distance
18. Projection
19. Nearest Neighbours, Measured
20. Floating Point Is Not the Real Line
21. Divide or Multiply by the Reciprocal
22. Comparing Floats in Tests
23. What "Similarity" Cannot Tell You
24. Embeddings: the Shape of the Problem
25. Speed: Why Dot Products Are Everywhere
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

- Write vector addition, scaling, dot product and three norms from scratch, and say what each does.
- Explain the dot product three ways and use each explanation on the right problem.
- Compute cosine similarity, and state exactly what it ignores.
- Show, with numbers, that cosine and Euclidean distance can rank the same candidates differently.
- Show that `1 − cos` is not a distance, with a counterexample you constructed.
- Explain why float comparisons in a maths test need a tolerance, and choose one.

---

# 2. WHY VECTORS FIRST

Because every object in a modern AI system is a vector before it is anything else:

| Object | Becomes |
|---|---|
| a document | a 1,536-dimensional embedding |
| an image | a tensor of pixel values |
| a user | a feature vector for a recommender |
| a token | a learned vector in a vocabulary |
| a model's parameters | one enormous vector |

So the first real question of an AI system is often a vector question: *which of these is closest?*
Today is about answering it correctly, and about the two places where the obvious answer is wrong.

---

# 3. THREE VIEWS OF THE SAME OBJECT

A vector $v \in \mathbb{R}^n$ is:

1. **a list of numbers** — what the computer stores: `(3.0, 4.0)`;
2. **an arrow** — a direction and a length, drawn from the origin;
3. **a function** — a thing you can add and scale, and whose behaviour under those operations is all
   that mathematics ever needs.

All three are the same object. Which view you use depends on the question:

- the list view is for computing;
- the arrow view is for intuition (angles, projections);
- the function view is for proofs (and for generalising to polynomials, functions, images).

Today's code is the list view; today's reasoning is the arrow view.

---

# 4. VECTOR SPACES, BRIEFLY

A set is a vector space if addition and scaling behave the way they obviously should:

| Axiom | Statement |
|---|---|
| closure | $u + v$ and $cv$ are in the space |
| associativity | $(u+v)+w = u+(v+w)$ |
| commutativity | $u+v = v+u$ |
| identity | $v + 0 = v$ |
| inverse | $v + (-v) = 0$ |
| distributivity | $c(u+v) = cu + cv$ |

Nothing here is surprising for lists of numbers — which is the point: **the axioms are a checklist
for whether a new object behaves like a vector**, and they are how you discover that functions,
polynomials and matrices are all vectors.

```text
  a + 0                 (1.0, 2.0, 3.0)   (the zero vector is the identity)
```

---

# 5. DIMENSION AND THE MISMATCH

Dimension is the number of components. Adding a 3-vector to a 2-vector is not "hard", it is
**undefined** — there is no element at the third position to add.

```text
  dimension mismatch    cannot combine a 3-dimensional vector with a 2-dimensional one
```

The code refuses rather than padding, because silent padding is how a bug becomes a modelling
assumption. In production this shows up as the worst error message in ML:

```text
ValueError: shapes (768,) and (1536,) not aligned
```

Which means: **you embedded the query with a different model than the documents.** The mismatch is
the symptom; the cause is a pipeline inconsistency. Today's guard is the cheap version of that
diagnosis.

---

# 6. ARITHMETIC: WHAT IS ALLOWED

```python
add(a, b)        # element-wise
subtract(a, b)   # element-wise
scale(a, 2.0)    # every component
```

```text
  a + b                 (5.0, -3.0, 9.0)
  a - b                 (-3.0, 7.0, -3.0)
  a + 0                 (1.0, 2.0, 3.0)
```

Two conventions in the code worth noticing:

- **everything returns a tuple of floats**, never a mix of `int` and `float`. Python will happily
  give you `(5, -3, 9)` from integers, and then `1/3` later surprises you;
- **nothing mutates its input**. Vectors are values; a function that edits its argument is a source
  of bugs that only appear at a distance.

---

# 7. NORMS: THREE WAYS TO MEASURE LENGTH

| Norm | Formula | Name | Reads as |
|---|---|---|---|
| $L_1$ | $\sum \lvert x_i \rvert$ | Manhattan | total movement along axes |
| $L_2$ | $\sqrt{\sum x_i^2}$ | Euclidean | straight-line distance |
| $L_\infty$ | $\max \lvert x_i \rvert$ | Chebyshev | the worst single component |

```text
  vector          L1      L2    Linf
  (3, 4)         7.0     5.0     4.0
  (3, -4, 12)   19.0    13.0    12.0
```

The second row is a Pythagorean quadruple: $3^2 + 4^2 + 12^2 = 169 = 13^2$, so the $L_2$ norm is an
exact integer. Numbers that come out exact are the easiest to check by hand — which is why the lab
uses them.

A norm has three properties: it is zero only for the zero vector, it scales as
$\lVert cv \rVert = \lvert c \rvert \lVert v \rVert$, and it satisfies the triangle inequality. All
three are what make "distance" a meaningful word.

---

# 8. WHICH NORM, WHEN

| Norm | Shows up in | Because |
|---|---|---|
| $L_2$ | embeddings, least squares, ridge regression | differentiable everywhere, punishes large errors |
| $L_1$ | Lasso, sparse features, robust statistics | indifferent to magnitude, pushes weights to zero |
| $L_\infty$ | worst-case bounds, adversarial robustness | one bad dimension is the whole story |

The choice is a **modelling decision, not a detail**: $L_2$ says "one huge error is worse than many
small ones", $L_1$ says "errors add up linearly, so outliers do not dominate". Same data, different
answer, and both defensible.

In tests, $L_\infty$ is often the right way to check a vector result: it tells you the worst
component error, which is what breaks a pipeline.

---

# 9. UNIT VECTORS AND NORMALISATION

```python
normalize(v) = v / ||v||
```

```text
  unit vector of (3, 4) (0.6000000000000001, 0.8)  length 1.000000000000000
```

The unit vector keeps the direction and discards the length. Normalising is what turns a similarity
into a pure angle question, and it is what embedding stores do internally so that a dot product
becomes a cosine.

Note the artefact in that line — `0.6000000000000001` — which is §21.

---

# 10. THE ZERO VECTOR HAS NO DIRECTION

```text
  normalising zero      the zero vector has no direction, so it cannot be normalised
```

Division by zero is the obvious problem; the deeper one is semantic. The zero vector points nowhere,
so there is no direction to preserve. Any code that normalises without a guard produces `nan`, and
`nan` then propagates silently through every subsequent comparison:

```python
nan > 0.5      # False
nan < 0.5      # False
nan == nan     # False
```

A `nan` similarity is not "very dissimilar" — it is a broken pipeline that will rank arbitrarily.
The guard belongs at the boundary, exactly as Month 02's Day 09 argued for errors.

---

# 11. THE DOT PRODUCT, THREE WAYS

$$\langle u, v \rangle = \sum_i u_i v_i$$

Three readings, all the same computation:

1. **algebraic** — multiply component-wise, sum. What the code does.
2. **geometric** — $\lVert u \rVert \lVert v \rVert \cos\theta$. What makes cosine possible.
3. **projection** — the dot product is the length of $u$'s shadow on $v$, times $\lVert v \rVert$.

```text
  (1,2,3) · (4,-5,6)    12.0
  (1,0) · (0,1)         0.0
```

Reading 3 is the one that explains why a dot product appears in attention, in regression and in
projections: **it measures agreement in a direction.** A positive dot product means the two vectors
point broadly the same way; zero means they are perpendicular; negative means they disagree.

---

# 12. CAUCHY–SCHWARZ

$$\lvert \langle u, v \rangle \rvert \le \lVert u \rVert \, \lVert v \rVert$$

The lab checks it empirically on random data:

```text
  |cos| maximum over 1,000 random pairs  0.985495750240  <= 1
```

Why it matters beyond the proof: it is the reason cosine similarity is bounded in $[-1, 1]$, which
is the reason it can be compared across queries, thresholds and models. An unbounded similarity
score is unusable as a decision threshold.

Note that a random check never *proves* the inequality — it can only falsify it. That is enough to
catch a broken implementation, which is the purpose here.

---

# 13. ANGLES

```text
  angle of 60 degrees   60.000000000000
  angle of 180 degrees  180.000000000000
```

$$\theta = \arccos\left(\frac{\langle u, v \rangle}{\lVert u \rVert \lVert v \rVert}\right)$$

Two practical notes:

- **clamp before `acos`**. Rounding can produce `1.0000000000000002`, and `acos` of that is a
  `ValueError` in Python. The code clamps to $[-1, 1]$, which is the difference between a maths
  library and a demo;
- **degrees are for humans, radians for code.** Every library takes radians; every review comment
  asks for degrees.

---

# 14. COSINE SIMILARITY

$$\cos(u, v) = \frac{\langle u, v \rangle}{\lVert u \rVert \lVert v \rVert}$$

```text
  cos(a, 7a)            1.000000000000000   (direction only)
```

| Value | Means |
|---|---|
| $1$ | same direction |
| $0$ | perpendicular |
| $-1$ | opposite |
| anything else | the angle between them |

The property that defines it: **scale invariance.** Multiply either vector by any positive number
and the cosine does not change. That is a gift when magnitude is noise (a long document versus a
short one) and a curse when magnitude is signal (§16).

---

# 15. WHERE COSINE IS USED

| System | Why cosine |
|---|---|
| vector search / RAG | embedding magnitude is arbitrary per model, direction is the signal |
| recommender systems | item popularity inflates magnitude, not direction |
| document similarity | tf-idf vectors differ in length by document length |
| attention (after scaling) | the alignment of query and key is the point |

The common thread: **the vectors come from a process that produces meaningless lengths.** If the
length is meaningful, cosine is throwing away information you paid for.

---

# 16. TRAP ONE: MAGNITUDE VERSUS DIRECTION

```text
  query (1, 0), three candidates:
    same_direction_small (0.9, 0.1)       cos 0.993884   L2 0.141421
    same_direction_huge  (10.0, 0.0)      cos 1.000000   L2 9.000000
    near_but_short       (1.0, 0.12)      cos 0.992877   L2 0.120000

  cosine ranking  ['same_direction_huge 1.0000', 'same_direction_small 0.9939', 'near_but_short 0.9929']
  L2 ranking      ['near_but_short 0.1200', 'same_direction_small 0.1414', 'same_direction_huge 9.0000']
```

The same query, the same three candidates, **two different "nearest" answers** — and both are
correct answers to different questions:

- cosine asks *which points the same way*, so the huge parallel vector wins;
- $L_2$ asks *which is physically closest*, so the short nearly-parallel vector wins.

Three consequences worth carrying:

1. **you cannot switch metrics without re-checking a threshold.** A cutoff of `0.8` on cosine is not
   a cutoff of `0.8` on distance;
2. **you cannot mix them in one system.** Storing cosine similarities and filtering by $L_2$ distance
   is a bug that looks like a ranking problem;
3. **whichever you pick, say why.** "We used cosine" is not a reason; "our embeddings come from a
   model whose norm correlates with document length, so we used cosine" is.

---

# 17. TRAP TWO: 1 − COSINE IS NOT A DISTANCE

Everyone converts similarity to distance as $d = 1 - \cos$. It is convenient and it is **not a
metric**, because the triangle inequality fails:

```text
  d(p, r)          1.500000
  d(p, q) + d(q,r) 1.000000
  the direct route is longer than the detour: the triangle inequality fails
```

With $p=(1,0)$, $q=(0.5, \sqrt{3}/2)$, $r=(-0.5, \sqrt{3}/2)$: each step is 60°, so the detour costs
$0.5 + 0.5 = 1.0$, while going straight is 120°, costing $1.5$.

Why you should care — spaces where the triangle inequality holds support:

- **metric trees and VP-trees** for fast nearest-neighbour search;
- **clustering guarantees** (k-means' objective is a sum of true distances);
- **bounds that prune** a search safely.

Cosine *angle* ($\arccos$ of the cosine) is a true metric. `1 − cos` is its monotone transform, and
monotone transforms break triangle inequalities. If a library says "cosine distance", check which one
it means.

---

# 18. PROJECTION

$$\operatorname{proj}_v(u) = \frac{\langle u, v \rangle}{\langle v, v \rangle} v$$

```text
  project (3,4) on x    (3.0, 0.0)
  project (1,2) on (2,4) (1.0, 2.0)   (already parallel)
```

Projection is the shadow: the closest point to $u$ on the line through $v$. Three things it explains:

1. **least squares** (Day 06): regression is a projection of $y$ onto the column space of $X$;
2. **attention**: each token's output is a weighted sum of value vectors — a projection onto a
   learned direction;
3. **Gram–Schmidt**: orthogonalisation is repeated projection, which is how QR decomposition works.

The second test is the interesting one: projecting a vector onto a parallel vector returns it
**exactly** in the lab, because the arithmetic collapses. When a general formula returns the input
unchanged in a special case, the formula is probably right.

---

# 19. NEAREST NEIGHBOURS, MEASURED

A five-line toy corpus, ranked by cosine against the query `(1, 0, 0)`:

```text
    linux      0.993884
    shell      0.929981
    baking     0.104685
    cooking    0.000000
  ranking: ['linux', 'shell', 'baking', 'cooking']
```

This is the whole of a retrieval system, with the embeddings replaced by vectors you can see. Every
production concern is already visible in miniature:

- **`linux` and `shell` are close, `cooking` is orthogonal.** Good embeddings put related things at
  small angles;
- **the ranking is total**, so ties need a tiebreaker (Month 02, Day 26: `ORDER BY` without one is
  non-deterministic);
- **the gap between 0.93 and 0.10 is the signal**, and a threshold belongs in that gap, not at a
  round number someone liked.

---

# 20. FLOATING POINT IS NOT THE REAL LINE

```text
  0.1 + 0.2                          0.30000000000000004
  0.1 stored as float32              0.10000000149011612
```

Binary floating point cannot represent `0.1` exactly, for the same reason decimal cannot represent
`1/3`. Three consequences that show up in every maths test you will ever write:

1. **`==` on floats is a bug**, not a style issue;
2. **summation order matters** — `1e16 + 1 - 1e16` is `0.0`;
3. **float32 is not a rounding of float64** — it is a different lattice of representable values,
   which is why a model trained in float32 and evaluated in float64 gives slightly different logits.

The honest response is not to avoid floats; it is to decide the tolerance and write it down.

---

# 21. DIVIDE OR MULTIPLY BY THE RECIPROCAL

The most instructive line in today's lab began as a failure. `normalize` was written as
`scale(v, 1/length)` and the check `unit == (0.6, 0.8)` failed:

```text
  3 / 5 versus 3 * (1 / 5)           (0.6, 0.6000000000000001)
```

Same formula on paper, different numbers in the machine:

- `3/5` rounds once, to the nearest float to `0.6`;
- `1/5` rounds first (to `0.200000000000000011...`), then `3 * that` rounds again.

Two roundings instead of one. Writing `x / length` per component is both clearer and more accurate,
and the lesson is general: **algebraic identities are not floating-point identities.** A refactor
that "simplifies" `a/b` into `a * (1/b)` can change results — which is why numerical code gets
tests, not reviews.

The lab now asserts that the two disagree, so the artefact is preserved rather than fixed away.

---

# 22. COMPARING FLOATS IN TESTS

The lab uses one comparison everywhere:

```python
def close(a: float, b: float, tolerance: float = 1e-12) -> bool:
    return abs(a - b) <= tolerance
```

How to choose the tolerance:

| Tolerance | Appropriate for |
|---|---|
| `1e-15` | exact arithmetic that should be exact (integers, one operation) |
| `1e-12` | a few operations in float64 — this month's default |
| `1e-9` | angles, trigonometry, `acos` near the boundary |
| `1e-6` | iterative methods, sums of many terms |
| relative, e.g. `1e-9 * max(1, |b|)` | quantities whose scale varies |

Two habits:

- **assert with a tolerance, report the error.** `print(abs(got - want))` turns a failing test into a
  measurement;
- **never assert on a printed string** of a float. `0.1 + 0.2` prints differently across languages
  and versions; assert on the number.

---

# 23. WHAT "SIMILARITY" CANNOT TELL YOU

A similarity score is a **number about vectors**, not a statement about meaning. Three limits:

1. **it is not calibrated.** 0.91 does not mean "91% the same"; the scale is a property of the model;
2. **it is not transitive.** A is close to B, B is close to C, and A can be far from C — which is
   exactly why `1-cos` fails the triangle inequality;
3. **it is symmetric, but meaning is not.** "dog" is as close to "cat" as "cat" is to "dog", yet
   "cat food" and "dog food" are not interchangeable in a query.

Which is why every serious retrieval system evaluates with **relevance labels**, not with scores:
Day 22 of Month 02's rule — *a metric without a label is a number without a meaning* — applies to
similarity itself.

---

# 24. EMBEDDINGS: THE SHAPE OF THE PROBLEM

An embedding model is a function

$$\text{text} \rightarrow \mathbb{R}^{1536}$$

whose only promise is that **distance in that space approximates some notion of relatedness** — and
the notion is whatever the model was trained on. Implications you can act on today:

| Question | Answer |
|---|---|
| Why 1536 dimensions? | a training choice; more dimensions cost memory and search time |
| Why is cosine the default? | the model's training objective normalises direction, not length |
| Why do scores cluster near 0.7? | the model was trained with a contrastive loss that pushes unrelated pairs apart, compressing the useful range |
| Can I compare scores across models? | no. Different spaces, different scales |

The practical consequence: **a similarity threshold is a property of one model version**, and must be
re-measured when the model changes. That is Day 01 of Month 03, and it is also the single most common
production bug in RAG systems.

---

# 25. SPEED: WHY DOT PRODUCTS ARE EVERYWHERE

A dot product of two $n$-vectors is $n$ multiplications and $n-1$ additions. For a query against a
corpus of $m$ documents, brute force costs $O(mn)$ — which is why:

- **vector databases** exist (approximate nearest neighbours, HNSW, IVF);
- **hardware has matrix-multiply units** (the same operation, batched);
- **cosine is cheaper than Euclidean** in one specific sense: with pre-normalised vectors they are
  monotonically related, so you can sort by dot product and skip the square roots.

That last point is the practical trick: **normalise once at write time, then use a raw dot product.**
You get cosine ordering for the price of a dot product. The lab's `nearest` recomputes norms each
call, which is correct and slow — the deliberate difference between a lesson and a library.

---

# 26. THE LAB YOU RAN

`lesson_01.py` builds a vector toolkit in pure Python and checks it against hand-computed values.

```text
VECTORS
  a + b                 (5.0, -3.0, 9.0)
  a - b                 (-3.0, 7.0, -3.0)
  a + 0                 (1.0, 2.0, 3.0)   (the zero vector is the identity)
  dimension mismatch    cannot combine a 3-dimensional vector with a 2-dimensional one

NORMS
  vector          L1      L2    Linf
  (3, 4)         7.0     5.0     4.0
  (3, -4, 12)   19.0    13.0    12.0
  unit vector of (3, 4) (0.6, 0.8)  length 1.000000000000000
  cos(a, 7a)            1.000000000000000   (direction only)
  normalising zero      the zero vector has no direction, so it cannot be normalised

GEOMETRY
  (1,2,3) · (4,-5,6)    12.0
  angle of 60 degrees   60.000000000000
  project (3,4) on x    (3.0, 0.0)
  project (1,2) on (2,4) (1.0, 2.0)   (already parallel)
  |cos| maximum over 1,000 random pairs  0.985495750240  <= 1

TRAP 1 — COSINE IGNORES LENGTH, SO RANKINGS DIFFER
  cosine ranking  ['same_direction_huge 1.0000', 'same_direction_small 0.9939', 'near_but_short 0.9929']
  L2 ranking      ['near_but_short 0.1200', 'same_direction_small 0.1414', 'same_direction_huge 9.0000']

TRAP 2 — 1 - COSINE IS NOT A DISTANCE
  d(p, r)          1.500000
  d(p, q) + d(q,r) 1.000000
  the direct route is longer than the detour: the triangle inequality fails

NUMERICS
  0.1 + 0.2                          0.30000000000000004
  0.1 stored as float32              0.10000000149011612
  3 / 5 versus 3 * (1 / 5)           (0.6, 0.6000000000000001)

28/28 vector checks passed
```

**Three defects this lab caught, all in my own work, all worth more than the passes:**

1. **`FAIL the unit vector of (3,4) is (0.6, 0.8)`** — `normalize` multiplied by `1/length`, which
   rounds twice and produced `0.6000000000000001`. The fix was `x / length`; the lesson became §21.
2. **`FAIL 1 - cosine breaks the triangle inequality`** — my first counterexample *satisfied* the
   inequality, so the check failed and told me the maths, not the timings, was wrong. A correct
   counterexample needs three points 60° apart. **A test that fails on a claim is how you discover
   the claim was false** — including mine.
3. **`FAIL the mirrored vector has cosine 1`** — the cosine of a negated vector is $-1$, a fact I had
   already asserted correctly three lines above. Sign errors survive review; assertions do not.

The pattern: **every one of the three was caught by a hand-computed expectation, and none by reading
the code.** That is Month 02 Day 26's rule, in a new subject.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `==` on floats | tests that fail for 1e-17 | compare with a tolerance, and report the error |
| normalising without a zero guard | `nan` propagating through rankings | raise at the boundary |
| padding vectors to "fix" a mismatch | silently wrong geometry | refuse, and diagnose the pipeline |
| switching cosine to `L2` without re-checking thresholds | ranks silently reorder | re-measure; thresholds are metric-specific |
| calling `1 - cos` a metric | broken ANN indexes, wrong cluster bounds | use angular distance if you need a metric |
| using cosine when magnitude matters | the retrieval misses the obvious answer | understand what produced the vectors |
| recomputing norms per comparison | $O(mn)$ instead of $O(mn)$ with fewer ops | normalise at write time |
| clamping missing before `acos` | `ValueError` on `1.0000000000000002` | clamp to $[-1, 1]$ |
| comparing scores across model versions | threshold drift, silent quality loss | thresholds belong to a model version |
| trusting a similarity score as a judgement | confident nonsense | evaluate against relevance labels |
| mutating input vectors in place | bugs visible only at a distance | return new tuples |
| mixing int and float in a vector | `1/3` surprises later | cast to float at construction |

---

# 28. CHEAT SHEET

```python
dot(u, v)      = sum(a * b for a, b in zip(u, v, strict=True))
norm_l1(v)     = sum(abs(x) for x in v)
norm_l2(v)     = sqrt(sum(x * x for x in v))
norm_linf(v)   = max(abs(x) for x in v)
normalize(v)   = tuple(x / norm_l2(v) for x in v)      # divide, do not multiply by 1/len
cosine(u, v)   = dot(u, v) / (norm_l2(u) * norm_l2(v))
angle(u, v)    = acos(clamp(cosine(u, v), -1, 1))
project(u, v)  = scale(v, dot(u, v) / dot(v, v))
distance(u, v) = norm_l2(subtract(u, v))
```

```text
a norm is length; a dot product is agreement in a direction
cosine keeps direction, discards length - so only use it when length is noise
cosine and L2 can rank the same candidates differently: pick one, and say why
1 - cos is not a metric; arccos(cos) is
floats need a tolerance: 1e-12 for a few operations, 1e-9 for trigonometry
3 / 5 != 3 * (1 / 5) in floating point
normalise at write time, then sort by a raw dot product
a similarity score is not a judgement; it needs labels to mean anything
```

---

# 29. EXERCISES

1. **Add $L_p$.** Implement a general $L_p$ norm and check that $p=1,2,\infty$ reproduce today's
   three numbers. Then plot (on paper) the unit circle for $p = 1, 2, 4, \infty$.
2. **Break the guard.** Remove the zero-vector check from `normalize`, run the lab, and read the
   failure. Then explain what `nan` would have done three steps later.
3. **Find a third ranking disagreement.** Construct three vectors where cosine and $L_2$ disagree in
   the *middle* of the ranking, not just the top.
4. **Time it.** Measure `nearest` against a 10,000-vector corpus, then with pre-normalised vectors
   and a raw dot product. Report both numbers.
5. **Cosine in your own project.** Find every place a similarity or distance is computed. For each,
   write one sentence: what produced these vectors, and is length meaningful?
6. **Construct a metric failure.** Find $p, q, r$ where `1 - cos` fails the inequality by less than
   1%, and explain why a small violation still breaks a pruning index.

---

# 30. ASSESSMENT

1. What are the three views of a vector, and which one does the code use?
2. Why is adding a 3-vector to a 2-vector undefined rather than an error to be worked around?
3. When is $L_1$ the right norm, and what does it imply about outliers?
4. Why does normalising the zero vector have no meaningful answer, beyond division by zero?
5. Give the three readings of the dot product and one use of each.
6. Why is cosine bounded, and why does that matter for thresholds?
7. State the exact difference in meaning between cosine and $L_2$ on the same candidate set.
8. Why is `1 - cos` not a metric, and which applications silently require one?
9. Why is `x / length` better than `x * (1 / length)`, beyond style?
10. What can a similarity score not tell you, and what has to supply the rest?

---

# 31. WHAT COMES NEXT

Day 02 — **Matrices as transformations.**
A vector is a point. A matrix is a *function* on points: rotate, scale, shear, project. Tomorrow
builds the matrix–vector product from the definition, composes transformations, and shows why
`A(Bx)` is (almost never) `B(Ax)` — the fact underneath every "why is my transform in the wrong
order" bug.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a vector is a list, an arrow, and a function: one object, three readings
dimension mismatches are pipeline bugs, so refuse them loudly
a norm is length; the dot product is agreement in a direction
the zero vector has no direction, and nan is not "very different"
cosine keeps direction and discards length
cosine and L2 rank differently; the metric is a modelling decision
1 - cos is not a metric; the triangle inequality is a requirement, not a nicety
clamp before acos
floating point breaks algebraic identities: 3/5 != 3 * (1/5)
tolerance in tests, and print the error when it fails
```

## The Two Questions Before Picking a Metric

1. What produced these vectors, and is their length meaningful?
2. Does anything downstream require a true metric (index, clustering bound, pruning)?

## Checklist

- [ ] Every vector operation checks dimensions and raises.
- [ ] Vectors are tuples of floats, and nothing mutates its input.
- [ ] Normalisation guards against the zero vector.
- [ ] `acos` is preceded by a clamp.
- [ ] Float comparisons use a stated tolerance, not `==`.
- [ ] The metric is documented, with the reason, next to the threshold.
- [ ] Thresholds are tied to a model version.
- [ ] Any use of `1 - cos` is checked for a metric requirement downstream.
- [ ] Pre-normalisation is used where speed matters.
- [ ] Similarity claims are evaluated against labels, not eyeballed.
- [ ] `python MONTH-03-MATHEMATICS/02-PYTHON-CODE/lesson_01.py` exits 0.
- [ ] `ruff check` passes, and Month 02 still passes.

---

<div align="center">

# KNOW WHICH ONE YOUR METRIC USES.

### Day 01 — Vectors and Similarity

*Same query, same candidates,
two correct answers to two different questions.*

</div>
