"""
MONTH 03 — DAY 02: MATRICES AS TRANSFORMATIONS
A matrix is a function on points. Today it is written, composed and measured.

    readings     matvec as rows-of-dots and as a combination of columns
    linearity    A(u+v) = Au + Av and A(cv) = c(Av), checked numerically
    transforms   rotation, scaling, shear, reflection, and what each preserves
    composition  A(Bv) is not B(Av): order is the whole subject
    transpose    (AB)^T = B^T A^T, with numbers
    affine       2x2 matrices cannot translate, because they fix the origin
    homogeneous  a 3x3 matrix can translate, and rotate about a point

No libraries: the arithmetic is the lesson.

Usage
    python lesson_02.py

Exit code
    0  every transformation matched the hand-computed result
    1  a transformation disagreed with this lesson
"""

from __future__ import annotations

import math
import random
import sys
from collections.abc import Iterable, Sequence

Vector = tuple[float, ...]
Matrix = tuple[tuple[float, ...], ...]
TOLERANCE = 1e-12


class ShapeError(ValueError):
    """Raised when a matrix and a vector, or two matrices, cannot be combined."""


def matrix(rows: Iterable[Iterable[float]]) -> Matrix:
    built = tuple(tuple(float(value) for value in row) for row in rows)
    widths = {len(row) for row in built}
    if len(widths) != 1:
        raise ShapeError(f"a matrix needs rows of equal length, got widths {sorted(widths)}")
    return built


def identity(n: int) -> Matrix:
    return matrix([[1.0 if row == column else 0.0 for column in range(n)] for row in range(n)])


def shape(a: Matrix) -> tuple[int, int]:
    return len(a), len(a[0])


def column(a: Matrix, index: int) -> Vector:
    return tuple(row[index] for row in a)


def matvec(a: Matrix, v: Sequence[float]) -> Vector:
    rows, columns = shape(a)
    if len(v) != columns:
        raise ShapeError(f"cannot multiply a {rows}x{columns} matrix by a {len(v)}-dimensional vector")
    return tuple(sum(value * component for value, component in zip(row, v, strict=True)) for row in a)


def matvec_columns(a: Matrix, v: Sequence[float]) -> Vector:
    """The same product, read as a weighted sum of the matrix's columns."""
    rows, columns = shape(a)
    if len(v) != columns:
        raise ShapeError(f"cannot multiply a {rows}x{columns} matrix by a {len(v)}-dimensional vector")
    result = [0.0] * rows
    for index, weight in enumerate(v):
        for row, value in enumerate(column(a, index)):
            result[row] += weight * value
    return tuple(result)


def matmul(a: Matrix, b: Matrix) -> Matrix:
    rows, shared = shape(a)
    b_rows, columns = shape(b)
    if shared != b_rows:
        raise ShapeError(f"cannot multiply a {rows}x{shared} matrix by a {b_rows}x{columns} one")
    return tuple(
        tuple(
            sum(a[row][k] * b[k][col] for k in range(shared))
            for col in range(columns)
        )
        for row in range(rows)
    )


def transpose(a: Matrix) -> Matrix:
    return matrix([list(item) for item in zip(*a, strict=True)])


def compose(*transformations: Matrix) -> Matrix:
    """compose(A, B) returns the single matrix that applies B first, then A."""
    result = transformations[0]
    for item in transformations[1:]:
        result = matmul(result, item)
    return result


def apply_in_order(transformations: Sequence[Matrix], v: Sequence[float]) -> Vector:
    """Apply them in the order written: the first one touches v first."""
    result = tuple(float(value) for value in v)
    for item in transformations:
        result = matvec(item, result)
    return result


def rotation(degrees: float) -> Matrix:
    radians = math.radians(degrees)
    cosine, sine = math.cos(radians), math.sin(radians)
    return matrix([[cosine, -sine], [sine, cosine]])


def scaling(sx: float, sy: float) -> Matrix:
    return matrix([[sx, 0.0], [0.0, sy]])


def shear(k: float) -> Matrix:
    return matrix([[1.0, k], [0.0, 1.0]])


def reflection_y() -> Matrix:
    return matrix([[-1.0, 0.0], [0.0, 1.0]])


def translate(dx: float, dy: float) -> Matrix:
    """Translation needs a third dimension: see the homogeneous section of the lesson."""
    return matrix([[1.0, 0.0, dx], [0.0, 1.0, dy], [0.0, 0.0, 1.0]])


def homogeneous(x: float, y: float) -> Vector:
    return (x, y, 1.0)


def rotate_about(degrees: float, centre: tuple[float, float]) -> Matrix:
    """Move the centre to the origin, rotate, move it back. Composition order matters."""
    cx, cy = centre
    return compose(translate(cx, cy), pad(rotation(degrees)), translate(-cx, -cy))


def pad(a: Matrix) -> Matrix:
    """Lift a 2x2 linear map into the 3x3 homogeneous world."""
    return matrix(
        [
            [a[0][0], a[0][1], 0.0],
            [a[1][0], a[1][1], 0.0],
            [0.0, 0.0, 1.0],
        ]
    )


def length(v: Sequence[float]) -> float:
    return math.sqrt(sum(value * value for value in v))


def close(a: float, b: float, tolerance: float = TOLERANCE) -> bool:
    return abs(a - b) <= tolerance


def close_vector(a: Sequence[float], b: Sequence[float], tolerance: float = TOLERANCE) -> bool:
    return len(a) == len(b) and all(close(x, y, tolerance) for x, y in zip(a, b, strict=True))


def show(v: Sequence[float]) -> str:
    return "(" + ", ".join(f"{value:.4f}".rstrip("0").rstrip(".") for value in v) + ")"


def main() -> int:
    findings: dict[str, object] = {}

    # ---- two readings of the same product --------------------------------
    a = matrix([[1, 2, 3], [4, 5, 6]])
    v = (1.0, 1.0, 1.0)
    findings["product"] = matvec(a, v)
    findings["product_by_columns"] = matvec_columns(a, v)
    findings["product_third_column"] = matvec(matrix([[0, 0, 3], [0, 0, 6]]), (0.0, 0.0, 1.0))

    x = (2.0, -1.0, 0.5)
    findings["scaled"] = matvec(a, tuple(3 * value for value in x))
    findings["scaled_after"] = tuple(3 * value for value in matvec(a, x))
    y = (0.5, 2.0, -1.0)
    findings["sum"] = matvec(a, tuple(p + q for p, q in zip(x, y, strict=True)))
    findings["sum_after"] = tuple(p + q for p, q in zip(matvec(a, x), matvec(a, y), strict=True))
    findings["origin"] = matvec(matrix([[7, -3], [2.5, 0], [-1, 9]]), (0.0, 0.0))

    # ---- the transformations ---------------------------------------------
    findings["rot90_of_x"] = matvec(rotation(90), (1.0, 0.0))
    findings["rot180_of_x"] = matvec(rotation(180), (1.0, 0.0))
    findings["rot360_of_mixed"] = matvec(rotation(360), (0.3, -0.7))
    findings["scale"] = matvec(scaling(2, 3), (1.0, 1.0))
    findings["shear_x"] = matvec(shear(1), (1.0, 0.0))
    findings["shear_y"] = matvec(shear(1), (0.0, 1.0))
    findings["reflection"] = matvec(reflection_y(), (2.0, 5.0))

    generator = random.Random(20261229)
    worst_length_change = 0.0
    for _ in range(200):
        point = (generator.uniform(-5, 5), generator.uniform(-5, 5))
        moved = matvec(rotation(generator.uniform(0, 720)), point)
        worst_length_change = max(worst_length_change, abs(length(moved) - length(point)))
    findings["rotation_preserves_length_worst"] = worst_length_change

    findings["rotation_sum"] = matvec(matmul(rotation(30), rotation(45)), (1.0, 0.0))
    findings["rotation_75"] = matvec(rotation(75), (1.0, 0.0))

    # ---- order ------------------------------------------------------------
    r = rotation(90)
    s = scaling(2, 1)
    point = (1.0, 0.0)
    findings["rotate_then_scale"] = apply_in_order([r, s], point)
    findings["scale_then_rotate"] = apply_in_order([s, r], point)
    findings["compose_r_s"] = matvec(compose(r, s), point)
    findings["compose_s_r"] = matvec(compose(s, r), point)
    findings["rs_equals_sr"] = close_vector(matvec(matmul(r, s), point), matvec(matmul(s, r), point))

    left_to_right = point
    for item in [r, s, shear(0.5)]:
        left_to_right = matvec(item, left_to_right)
    right_to_left = point
    for item in reversed([r, s, shear(0.5)]):
        right_to_left = matvec(item, right_to_left)
    findings["fold_ltr"] = left_to_right
    findings["fold_rtl"] = right_to_left

    findings["associativity"] = close_vector(
        matvec(matmul(matmul(r, s), shear(0.5)), point),
        matvec(matmul(r, matmul(s, shear(0.5))), point),
    )

    # ---- transpose --------------------------------------------------------
    b = matrix([[1, 2], [3, 4], [5, 6]])
    findings["transpose_twice"] = transpose(transpose(b)) == b
    findings["transpose_product"] = transpose(matmul(b, transpose(b)))
    findings["product_of_transposes"] = matmul(transpose(transpose(b)), transpose(b))
    findings["identity_right"] = matmul(b, identity(2)) == b
    findings["identity_left"] = matmul(identity(3), b) == b

    # ---- affine: the origin is fixed --------------------------------------
    findings["origin_under_rotation"] = matvec(rotation(37), (0.0, 0.0))
    findings["origin_under_shear_scale"] = matvec(matmul(shear(3), scaling(4, 5)), (0.0, 0.0))
    findings["translated"] = matvec(translate(3, -2), homogeneous(1.0, 1.0))

    about_origin = matvec(pad(rotation(90)), homogeneous(2.0, 1.0))
    about_centre = matvec(rotate_about(90, (2.0, 1.0)), homogeneous(2.0, 1.0))
    findings["about_origin"] = about_origin
    findings["about_centre"] = about_centre
    around = matvec(rotate_about(180, (2.0, 1.0)), homogeneous(3.0, 1.0))
    findings["rotated_180_about_centre"] = around

    try:
        matvec(matrix([[1, 2], [3, 4]]), (1.0, 2.0, 3.0))
        findings["shape_error"] = "no error"
    except ShapeError as error:
        findings["shape_error"] = str(error)
    try:
        matmul(matrix([[1, 2]]), matrix([[1, 2]]))
        findings["matmul_error"] = "no error"
    except ShapeError as error:
        findings["matmul_error"] = str(error)

    print("TWO READINGS OF THE SAME PRODUCT\n")
    print("  A = [[1,2,3],[4,5,6]]   v = (1,1,1)")
    print(f"  rows of dots           {show(findings['product'])}")
    print(f"  weighted columns       {show(findings['product_by_columns'])}   (identical by definition)")
    print(f"  the third column alone {show(findings['product_third_column'])}   (weight 1 on column 3)\n")

    print("LINEARITY, CHECKED\n")
    print(f"  A(3x)                  {show(findings['scaled'])}")
    print(f"  3(Ax)                  {show(findings['scaled_after'])}")
    print(f"  A(x + y)               {show(findings['sum'])}")
    print(f"  Ax + Ay                {show(findings['sum_after'])}")
    print(f"  A·0                    {show(findings['origin'])}   (every linear map fixes the origin)\n")

    print("THE TRANSFORMATIONS\n")
    print(f"  rotate  90°  (1,0) →   {show(findings['rot90_of_x'])}")
    print(f"  rotate 180°  (1,0) →   {show(findings['rot180_of_x'])}")
    print(f"  rotate 360°  (0.3,-0.7) → {show(findings['rot360_of_mixed'])}")
    print(f"  scale (2,3)  (1,1) →   {show(findings['scale'])}")
    print(f"  shear k=1    (1,0) →   {show(findings['shear_x'])}   (0,1) → {show(findings['shear_y'])}")
    print(f"  reflect in y (2,5) →   {show(findings['reflection'])}")
    print(f"  rotation preserves length, worst error over 200 points: {float(findings['rotation_preserves_length_worst']):.2e}")
    print(f"  rotate 30° then 45°    {show(findings['rotation_sum'])}   equals rotate 75°  {show(findings['rotation_75'])}\n")

    print("ORDER IS THE WHOLE SUBJECT\n")
    print(f"  rotate 90° then scale (2,1)   {show(findings['rotate_then_scale'])}")
    print(f"  scale (2,1) then rotate 90°   {show(findings['scale_then_rotate'])}")
    print(f"  compose(R,S) applied to v     {show(findings['compose_r_s'])}   (S first)")
    print(f"  compose(S,R) applied to v     {show(findings['compose_s_r'])}   (R first)")
    print(f"  R·S equals S·R?               {findings['rs_equals_sr']}")
    print(f"  folding [R,S,H] left to right {show(findings['fold_ltr'])}")
    print(f"  folding [R,S,H] right to left {show(findings['fold_rtl'])}")
    print(f"  associativity (RS)H = R(SH)   {findings['associativity']}\n")

    print("TRANSPOSE AND IDENTITY\n")
    print(f"  (A^T)^T == A                  {findings['transpose_twice']}")
    print(f"  (B B^T)                       {findings['transpose_product']}")
    print(f"  B·I == I·B == B               {findings['identity_left'] and findings['identity_right']}\n")

    print("AFFINE: THE ORIGIN IS FIXED\n")
    print(f"  any 2x2 map sends (0,0) to    {show(findings['origin_under_rotation'])}")
    print(f"  even shear·scale sends it to  {show(findings['origin_under_shear_scale'])}")
    print(f"  a 3x3 translation handles it  {show(findings['translated'])}   (1,1,1) + (3,-2)\n")

    print("ROTATING ABOUT A POINT\n")
    print(f"  (2,1) rotated 90° about origin  {show(findings['about_origin'])}")
    print(f"  (2,1) rotated 90° about (2,1)   {show(findings['about_centre'])}   (itself: the centre is fixed)")
    print(f"  (3,1) rotated 180° about (2,1)  {show(findings['rotated_180_about_centre'])}\n")

    print("REFUSALS\n")
    print(f"  matvec shape   {findings['shape_error']}")
    print(f"  matmul shape   {findings['matmul_error']}\n")

    checks = [
        ("the two readings agree", close_vector(findings["product"], findings["product_by_columns"])),
        ("the product is (6, 15)", close_vector(findings["product"], (6.0, 15.0))),
        ("a single column is recovered with a unit weight", findings["product_third_column"] == (3.0, 6.0)),
        ("A(3x) equals 3(Ax)", close_vector(findings["scaled"], findings["scaled_after"])),
        ("A(x+y) equals Ax + Ay", close_vector(findings["sum"], findings["sum_after"])),
        ("every linear map fixes the origin", findings["origin"] == (0.0, 0.0, 0.0)),
        ("rotating (1,0) by 90° gives (0,1)", close_vector(findings["rot90_of_x"], (0.0, 1.0))),
        ("rotating by 180° negates it", close_vector(findings["rot180_of_x"], (-1.0, 0.0))),
        ("rotating by 360° returns the point", close_vector(findings["rot360_of_mixed"], (0.3, -0.7))),
        ("scaling (2,3) multiplies each component", close_vector(findings["scale"], (2.0, 3.0))),
        ("shear fixes (1,0) and moves (0,1) to (1,1)",
         close_vector(findings["shear_x"], (1.0, 0.0)) and close_vector(findings["shear_y"], (1.0, 1.0))),
        ("reflection flips the first component", close_vector(findings["reflection"], (-2.0, 5.0))),
        ("rotation preserves length", float(findings["rotation_preserves_length_worst"]) < 1e-12),
        ("rotating twice equals rotating by the sum",
         close_vector(findings["rotation_sum"], findings["rotation_75"])),
        ("rotation and scaling do not commute",
         not close_vector(findings["rotate_then_scale"], findings["scale_then_rotate"])),
        ("rotate-then-scale moves the point to (0,1)", close_vector(findings["rotate_then_scale"], (0.0, 1.0))),
        ("scale-then-rotate moves it to (0,2)", close_vector(findings["scale_then_rotate"], (0.0, 2.0))),
        ("compose(R,S) applies S first, so it equals scale-then-rotate",
         close_vector(findings["compose_r_s"], findings["scale_then_rotate"])),
        ("compose(S,R) applies R first, so it equals rotate-then-scale",
         close_vector(findings["compose_s_r"], findings["rotate_then_scale"])),
        ("R·S differs from S·R", findings["rs_equals_sr"] is False),
        ("folding order changes the result", not close_vector(findings["fold_ltr"], findings["fold_rtl"])),
        ("matrix multiplication is associative", findings["associativity"] is True),
        ("transposing twice is the identity", findings["transpose_twice"] is True),
        ("(B B^T) is symmetric",
         findings["transpose_product"] == transpose(findings["transpose_product"])),
        ("identity acts on both sides",
         findings["identity_left"] is True and findings["identity_right"] is True),
        ("the origin is fixed by any 2x2 map", findings["origin_under_shear_scale"] == (0.0, 0.0)),
        ("a 3x3 translation moves the point", close_vector(findings["translated"], (4.0, -1.0, 1.0))),
        ("rotating a point about the origin moves it",
         close_vector(findings["about_origin"], (-1.0, 2.0, 1.0))),
        ("rotating a point about itself fixes it", close_vector(findings["about_centre"], (2.0, 1.0, 1.0))),
        ("a 180° rotation about (2,1) maps (3,1) to (1,1)",
         close_vector(findings["rotated_180_about_centre"], (1.0, 1.0, 1.0))),
        ("a bad matvec raises with both shapes", "2x2" in str(findings["shape_error"])),
        ("a bad matmul raises with both shapes", "cannot multiply" in str(findings["matmul_error"])),
    ]

    print("-" * 68)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} transformation checks passed")
    print("-" * 68)

    if passed == len(checks):
        print("A matrix is a function on points, and functions do not commute.")
        return 0

    print("A transformation disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
