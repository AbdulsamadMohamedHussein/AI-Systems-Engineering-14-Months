"""
MONTH 03 — DAY 01: VECTORS, NORMS, DOT PRODUCT, COSINE SIMILARITY
A vector toolkit in pure Python, and the two traps that matter in practice.

    arithmetic   add, scale, subtract, with a dimension check that raises
    norms        L1, L2, L-infinity, unit vector, the zero-vector guard
    geometry     dot product, angle, projection, Cauchy-Schwarz on random data
    similarity   cosine, and the counterexample where it disagrees with L2
    numerics     0.1 + 0.2, float32 rounding, and why comparisons use a tolerance

Every number is compared against a value computed by hand, so the toolkit is
verified rather than admired. No third-party packages: the point is to see the
arithmetic, not to import it.

Usage
    python lesson_01.py

Exit code
    0  every vector result matched the hand-computed answer
    1  the toolkit disagreed with this lesson
"""

from __future__ import annotations

import math
import random
import struct
import sys
from collections.abc import Iterable, Sequence

Vector = tuple[float, ...]
TOLERANCE = 1e-12


class DimensionError(ValueError):
    """Raised when two vectors cannot be combined."""


def vector(values: Iterable[float]) -> Vector:
    return tuple(float(value) for value in values)


def _check(a: Sequence[float], b: Sequence[float]) -> None:
    if len(a) != len(b):
        raise DimensionError(f"cannot combine a {len(a)}-dimensional vector with a {len(b)}-dimensional one")


def add(a: Sequence[float], b: Sequence[float]) -> Vector:
    _check(a, b)
    return tuple(x + y for x, y in zip(a, b, strict=True))


def subtract(a: Sequence[float], b: Sequence[float]) -> Vector:
    _check(a, b)
    return tuple(x - y for x, y in zip(a, b, strict=True))


def scale(a: Sequence[float], factor: float) -> Vector:
    return tuple(factor * x for x in a)


def dot(a: Sequence[float], b: Sequence[float]) -> float:
    _check(a, b)
    return sum(x * y for x, y in zip(a, b, strict=True))


def norm_l1(a: Sequence[float]) -> float:
    return sum(abs(x) for x in a)


def norm_l2(a: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in a))


def norm_linf(a: Sequence[float]) -> float:
    return max((abs(x) for x in a), default=0.0)


def normalize(a: Sequence[float]) -> Vector:
    length = norm_l2(a)
    if length == 0.0:
        raise ValueError("the zero vector has no direction, so it cannot be normalised")
    return tuple(x / length for x in a)


def normalize_by_reciprocal(a: Sequence[float]) -> Vector:
    """The same formula, written as multiply-by-1/length. Not the same numbers."""
    length = norm_l2(a)
    if length == 0.0:
        raise ValueError("the zero vector has no direction, so it cannot be normalised")
    return scale(a, 1.0 / length)


def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    _check(a, b)
    denominator = norm_l2(a) * norm_l2(b)
    if denominator == 0.0:
        raise ValueError("cosine similarity is undefined when either vector is zero")
    return dot(a, b) / denominator


def angle_degrees(a: Sequence[float], b: Sequence[float]) -> float:
    return math.degrees(math.acos(max(-1.0, min(1.0, cosine(a, b)))))


def project(a: Sequence[float], onto: Sequence[float]) -> Vector:
    """The shadow of `a` on `onto`."""
    _check(a, onto)
    length_squared = dot(onto, onto)
    if length_squared == 0.0:
        raise ValueError("cannot project onto the zero vector")
    return scale(onto, dot(a, onto) / length_squared)


def distance(a: Sequence[float], b: Sequence[float]) -> float:
    return norm_l2(subtract(a, b))


def close(a: float, b: float, tolerance: float = TOLERANCE) -> bool:
    return abs(a - b) <= tolerance


def nearest(query: Vector, corpus: dict[str, Vector], metric: str) -> list[tuple[str, float]]:
    """Rank the corpus by similarity: higher is closer for cosine, lower for L2."""
    scored = []
    for name, candidate in corpus.items():
        if metric == "cosine":
            scored.append((name, cosine(query, candidate)))
        elif metric == "l2":
            scored.append((name, distance(query, candidate)))
        else:
            raise ValueError(f"unknown metric: {metric}")
    scored.sort(key=lambda item: (-item[1] if metric == "cosine" else item[1]))
    return scored


def main() -> int:
    findings: dict[str, object] = {}

    # ---- arithmetic -------------------------------------------------------
    a = vector([1, 2, 3])
    b = vector([4, -5, 6])
    findings["sum"] = add(a, b)
    findings["difference"] = subtract(a, b)
    findings["scaled"] = scale(a, 2)
    findings["identity"] = add(a, (0.0, 0.0, 0.0))
    findings["is_tuple_of_floats"] = isinstance(findings["sum"], tuple) and all(
        isinstance(value, float) for value in findings["sum"]
    )
    try:
        add(a, vector([1, 2]))
        findings["dimension_error"] = "no error"
    except DimensionError as error:
        findings["dimension_error"] = str(error)

    # ---- norms ------------------------------------------------------------
    sample = vector([3, 4])
    findings["norms"] = (norm_l1(sample), norm_l2(sample), norm_linf(sample), norm_l2(vector([3, -4, 12])))
    findings["unit"] = normalize(sample)
    findings["unit_length"] = norm_l2(findings["unit"])  # type: ignore[arg-type]
    findings["scale_invariance"] = cosine(sample, scale(sample, 7))
    try:
        normalize((0.0, 0.0))
        findings["zero_normalise"] = "no error"
    except ValueError as error:
        findings["zero_normalise"] = str(error)

    # ---- geometry ---------------------------------------------------------
    findings["dot"] = dot(a, b)
    findings["dot_orthogonal"] = dot(vector([1, 0]), vector([0, 1]))
    findings["angle_60"] = angle_degrees(vector([1, 0]), vector([0.5, math.sqrt(3) / 2]))
    findings["angle_180"] = angle_degrees(vector([1, 0]), vector([-1, 0]))
    findings["projection_x"] = project(vector([3, 4]), vector([1, 0]))
    findings["projection_parallel"] = project(vector([1, 2]), vector([2, 4]))

    range_random = random.Random(20261228)
    worst = 0.0
    for _ in range(1_000):
        u = vector(range_random.uniform(-10, 10) for _ in range(5))
        v = vector(range_random.uniform(-10, 10) for _ in range(5))
        worst = max(worst, abs(dot(u, v)) / (norm_l2(u) * norm_l2(v)))
    findings["cauchy_schwarz_worst"] = worst

    # ---- the two traps ----------------------------------------------------
    query = vector([1, 0])
    trap = {
        "same_direction_small": vector([0.9, 0.1]),
        "same_direction_huge": vector([10, 0]),
        "near_but_short": vector([1.0, 0.12]),
    }
    findings["cosine_ranking"] = nearest(query, trap, "cosine")
    findings["l2_ranking"] = nearest(query, trap, "l2")

    corpus = {
        "linux": vector([0.9, 0.1, 0.0]),
        "shell": vector([0.8, 0.3, 0.1]),
        "cooking": vector([0.0, 0.1, 0.9]),
        "baking": vector([0.1, 0.0, 0.95]),
    }
    findings["toy_ranking"] = [name for name, _ in nearest(vector([1, 0, 0]), corpus, "cosine")]

    # cosine is not a metric: 1 - cos violates the triangle inequality
    p = vector([1, 0])
    q = vector([0.5, math.sqrt(3) / 2])
    r = vector([-0.5, math.sqrt(3) / 2])
    d = lambda x, y: 1 - cosine(x, y)  # noqa: E731
    findings["triangle"] = (d(p, r), d(p, q) + d(q, r))

    # ---- numerics ---------------------------------------------------------
    findings["point_one_plus_point_two"] = 0.1 + 0.2
    findings["float32_point_one"] = struct.unpack("f", struct.pack("f", 0.1))[0]
    findings["cosine_of_reversed"] = cosine(vector([0.1, 0.2, 0.3]), vector([0.3, 0.2, 0.1]))
    findings["cosine_of_mirrored"] = cosine(vector([0.1, 0.2, 0.3]), vector([-0.1, -0.2, -0.3]))
    findings["divide_versus_reciprocal"] = (
        normalize(vector([3, 4]))[0],
        normalize_by_reciprocal(vector([3, 4]))[0],
    )

    print("VECTORS\n")
    print(f"  a + b                 {findings['sum']}")
    print(f"  a - b                 {findings['difference']}")
    print(f"  a + 0                 {findings['identity']}   (the zero vector is the identity)")
    print(f"  dimension mismatch    {findings['dimension_error']}\n")

    print("NORMS\n")
    print(f"  {'vector':<12}{'L1':>6}{'L2':>8}{'Linf':>8}")
    for label, values in [("(3, 4)", (3, 4)), ("(3, -4, 12)", (3, -4, 12))]:
        item = vector(values)
        print(f"  {label:<12}{norm_l1(item):>6.1f}{norm_l2(item):>8.1f}{norm_linf(item):>8.1f}")
    print(f"  unit vector of (3, 4) {findings['unit']}  length {float(findings['unit_length']):.15f}")
    print(f"  cos(a, 7a)            {float(findings['scale_invariance']):.15f}   (direction only)")
    print(f"  normalising zero      {findings['zero_normalise']}\n")

    print("GEOMETRY\n")
    print(f"  (1,2,3) · (4,-5,6)    {findings['dot']}")
    print(f"  (1,0) · (0,1)         {findings['dot_orthogonal']}   (orthogonal)")
    print(f"  angle of 60 degrees   {float(findings['angle_60']):.12f}")
    print(f"  angle of 180 degrees  {float(findings['angle_180']):.12f}")
    print(f"  project (3,4) on x    {findings['projection_x']}")
    print(f"  project (1,2) on (2,4) {findings['projection_parallel']}   (already parallel)")
    print(f"  |cos| maximum over 1,000 random pairs  {float(findings['cauchy_schwarz_worst']):.12f}  <= 1\n")

    print("TRAP 1 — COSINE IGNORES LENGTH, SO RANKINGS DIFFER\n")
    print("  query (1, 0), three candidates:")
    for name, candidate in trap.items():
        print(f"    {name:<20} {candidate!s:<16} cos {cosine(query, candidate):.6f}   L2 {distance(query, candidate):.6f}")
    print(f"\n  cosine ranking  {[f'{name} {score:.4f}' for name, score in findings['cosine_ranking']]}")
    print(f"  L2 ranking      {[f'{name} {score:.4f}' for name, score in findings['l2_ranking']]}")
    print("  the same query, two 'nearest' answers: magnitude or direction, and you must choose\n")

    print("  a five-line corpus, ranked by cosine:\n")
    for name, _ in nearest(vector([1, 0, 0]), corpus, "cosine"):
        print(f"    {name:<10} {cosine(vector([1, 0, 0]), corpus[name]):.6f}")
    print(f"  ranking: {findings['toy_ranking']}\n")

    print("TRAP 2 — 1 - COSINE IS NOT A DISTANCE\n")
    print(f"  d(p, r)          {float(findings['triangle'][0]):.6f}")
    print(f"  d(p, q) + d(q,r) {float(findings['triangle'][1]):.6f}")
    print("  the direct route is longer than the detour: the triangle inequality fails\n")

    print("NUMERICS\n")
    print(f"  0.1 + 0.2                          {findings['point_one_plus_point_two']!r}")
    print(f"  0.1 stored as float32              {findings['float32_point_one']!r}")
    print(f"  3 / 5 versus 3 * (1 / 5)           {findings['divide_versus_reciprocal']!r}")
    print(f"  cos(reversed)  (0.1,0.2,0.3) vs (0.3,0.2,0.1)   {float(findings['cosine_of_reversed']):.15f}")
    print(f"  cos(mirrored)  (0.1,0.2,0.3) vs its negation    {float(findings['cosine_of_mirrored']):.15f}")
    print("  comparisons in this lesson use a tolerance of 1e-12, not ==\n")

    checks = [
        ("addition is right", findings["sum"] == (5.0, -3.0, 9.0)),
        ("subtraction is right", findings["difference"] == (-3.0, 7.0, -3.0)),
        ("scaling is right", findings["scaled"] == (2.0, 4.0, 6.0)),
        ("adding zero changes nothing", findings["identity"] == (1.0, 2.0, 3.0)),
        ("results are tuples of floats", findings["is_tuple_of_floats"] is True),
        ("a dimension mismatch raises and says both sizes", "3-dimensional" in str(findings["dimension_error"])),
        ("the three norms of (3,4) are 7, 5, 4",
         findings["norms"] == (7.0, 5.0, 4.0, 13.0)),
        ("the unit vector of (3,4) is (0.6, 0.8), compared with a tolerance",
         close(findings["unit"][0], 0.6) and close(findings["unit"][1], 0.8)),
        ("the unit vector has length 1", close(float(findings["unit_length"]), 1.0)),
        ("cosine is invariant to scaling", close(float(findings["scale_invariance"]), 1.0)),
        ("normalising zero is refused", "no direction" in str(findings["zero_normalise"])),
        ("the dot product is 12", findings["dot"] == 12.0),
        ("orthogonal vectors have dot 0", findings["dot_orthogonal"] == 0.0),
        ("the angle is 60 degrees", close(float(findings["angle_60"]), 60.0, 1e-9)),
        ("the opposite vector is 180 degrees", close(float(findings["angle_180"]), 180.0, 1e-9)),
        ("the projection on x is (3,0)", findings["projection_x"] == (3.0, 0.0)),
        ("projecting a parallel vector returns it exactly",
         findings["projection_parallel"] == (1.0, 2.0)),
        ("Cauchy-Schwarz holds on random data", float(findings["cauchy_schwarz_worst"]) <= 1.0 + 1e-12),
        ("cosine and L2 rank the trap candidates differently",
         [name for name, _ in findings["cosine_ranking"]] != [name for name, _ in findings["l2_ranking"]]),
        ("cosine puts the long parallel vector first",
         findings["cosine_ranking"][0][0] == "same_direction_huge"),
        ("L2 puts the short near vector first",
         findings["l2_ranking"][0][0] == "near_but_short"),
        ("the toy corpus ranks linux, shell, baking, cooking",
         findings["toy_ranking"] == ["linux", "shell", "baking", "cooking"]),
        ("1 - cosine breaks the triangle inequality",
         float(findings["triangle"][0]) > float(findings["triangle"][1])),
        ("0.1 + 0.2 is not 0.3", findings["point_one_plus_point_two"] != 0.3),
        ("float32 changes the value of 0.1", findings["float32_point_one"] != 0.1),
        ("dividing and multiplying by the reciprocal differ",
         findings["divide_versus_reciprocal"][0] != findings["divide_versus_reciprocal"][1]),
        ("the mirrored vector has cosine -1", close(float(findings["cosine_of_mirrored"]), -1.0)),
        ("the reversed vector does not", not close(float(findings["cosine_of_reversed"]), 1.0)),
    ]

    print("-" * 68)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} vector checks passed")
    print("-" * 68)

    if passed == len(checks):
        print("A vector is a direction and a length. Know which one your metric uses.")
        return 0

    print("The toolkit disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
