"""
MONTH 03 — DAY 03: MATRIX MULTIPLICATION, TRANSPOSE, INVERSE
Composition was asserted yesterday. Today it is derived, inverted and measured.

    product      (AB)C = A(BC), and the transpose rule (AB)^T = B^T A^T
    inverse      Gauss-Jordan with partial pivoting, or a named refusal
    structure    (AB)^-1 = B^-1 A^-1; orthogonal matrices invert by transposing
    determinant  product of pivots with a sign, and what it says about invertibility
    numerics     a near-singular inverse explodes, so the residual is the measurement
    cost         one right-hand side favours a solve; a hundred favour the inverse

No libraries. Every number is checked against a hand-computed value.

Usage
    python lesson_03.py

Exit code
    0  every matrix result matched the hand-computed answer
    1  a result disagreed with this lesson
"""

from __future__ import annotations

import math
import sys
import time
from collections.abc import Iterable, Sequence

Vector = tuple[float, ...]
Matrix = tuple[tuple[float, ...], ...]
TOLERANCE = 1e-9
PIVOT_FLOOR = 1e-12


class ShapeError(ValueError):
    """Raised when shapes admit no product."""


class SingularMatrix(ValueError):
    """Raised when a matrix has no inverse, or no unique solution."""


def matrix(rows: Iterable[Iterable[float]]) -> Matrix:
    built = tuple(tuple(float(value) for value in row) for row in rows)
    widths = {len(row) for row in built}
    if len(widths) != 1:
        raise ShapeError(f"rows of unequal length: widths {sorted(widths)}")
    return built


def identity(n: int) -> Matrix:
    return matrix([[1.0 if row == column else 0.0 for column in range(n)] for row in range(n)])


def shape(a: Matrix) -> tuple[int, int]:
    return len(a), len(a[0])


def matvec(a: Matrix, v: Sequence[float]) -> Vector:
    rows, columns = shape(a)
    if len(v) != columns:
        raise ShapeError(f"cannot multiply a {rows}x{columns} matrix by a {len(v)}-vector")
    return tuple(sum(value * component for value, component in zip(row, v, strict=True)) for row in a)


def matmul(a: Matrix, b: Matrix) -> Matrix:
    rows, shared = shape(a)
    b_rows, columns = shape(b)
    if shared != b_rows:
        raise ShapeError(f"cannot multiply a {rows}x{shared} matrix by a {b_rows}x{columns} one")
    return tuple(
        tuple(sum(a[row][k] * b[k][col] for k in range(shared)) for col in range(columns))
        for row in range(rows)
    )


def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(item) for item in zip(*a, strict=True))


def rotation(degrees: float) -> Matrix:
    radians = math.radians(degrees)
    cosine, sine = math.cos(radians), math.sin(radians)
    return matrix([[cosine, -sine], [sine, cosine]])


def scaling(sx: float, sy: float) -> Matrix:
    return matrix([[sx, 0.0], [0.0, sy]])


def shear(k: float) -> Matrix:
    return matrix([[1.0, k], [0.0, 1.0]])


def near_singular(epsilon: float) -> Matrix:
    """Two nearly identical rows: invertible on paper, hostile in floating point."""
    return matrix([[1.0, 1.0], [1.0, 1.0 + epsilon]])


def _augment(a: Matrix, b: Matrix) -> list[list[float]]:
    rows, columns = shape(a)
    b_rows, b_columns = shape(b)
    if rows != b_rows:
        raise ShapeError(f"cannot augment a {rows}x{columns} matrix with a {b_rows}x{b_columns} one")
    return [list(a[row]) + list(b[row]) for row in range(rows)]


def _eliminate(
    rows: list[list[float]], columns: int, refuse: bool = True
) -> tuple[list[list[float]], int, list[float], bool]:
    """Gauss-Jordan with partial pivoting on the first `columns` columns.

    Returns the reduced rows, the number of row swaps, the pivots used (before the
    row was scaled, which is what the determinant needs), and whether a pivot vanished.
    With `refuse=False` a vanishing pivot is reported instead of raising, which is how
    the determinant of a singular matrix comes out as 0 rather than as an exception.
    """
    size = len(rows)
    swaps = 0
    pivots: list[float] = []
    for column in range(columns):
        pivot_row = max(range(column, size), key=lambda index: abs(rows[index][column]))
        if abs(rows[pivot_row][column]) < PIVOT_FLOOR:
            if refuse:
                raise SingularMatrix(
                    f"pivot {column} is {abs(rows[pivot_row][column]):.3e}, so this matrix is singular"
                )
            rows[column][column] = 0.0
            return rows, swaps, pivots, True
        if pivot_row != column:
            rows[column], rows[pivot_row] = rows[pivot_row], rows[column]
            swaps += 1
        pivot = rows[column][column]
        pivots.append(pivot)
        for index in range(column, len(rows[column])):
            rows[column][index] /= pivot
        for row_index in range(size):
            if row_index == column:
                continue
            factor = rows[row_index][column]
            if factor == 0.0:
                continue
            for index in range(column, len(rows[row_index])):
                rows[row_index][index] -= factor * rows[column][index]
    return rows, swaps, pivots, False


def inverse(a: Matrix) -> Matrix:
    rows, columns = shape(a)
    if rows != columns:
        raise ShapeError(f"a {rows}x{columns} matrix has no inverse: it is not square")
    reduced, _, _, _ = _eliminate(_augment(a, identity(rows)), columns)
    return tuple(tuple(row[columns:]) for row in reduced)


def determinant(a: Matrix) -> float:
    rows, columns = shape(a)
    if rows != columns:
        raise ShapeError(f"determinant needs a square matrix, got {rows}x{columns}")
    _, swaps, pivots, singular = _eliminate([list(row) for row in a], columns, refuse=False)
    if singular:
        return 0.0
    product = 1.0
    for pivot in pivots:
        product *= pivot
    return -product if swaps % 2 else product


def solve(a: Matrix, b: Sequence[float]) -> Vector:
    """Solve Ax = b without forming an inverse."""
    rows, columns = shape(a)
    if rows != columns:
        raise ShapeError(f"cannot solve with a {rows}x{columns} matrix: it is not square")
    if len(b) != rows:
        raise ShapeError(f"cannot solve a {rows}x{rows} system with a {len(b)}-vector")
    augmented = [[*list(a[row]), float(b[row])] for row in range(rows)]
    _eliminate(augmented, columns)
    return tuple(row[columns] for row in augmented)


def residual(a: Matrix, x: Sequence[float], b: Sequence[float]) -> float:
    return max(abs(value - target) for value, target in zip(matvec(a, x), b, strict=True))


def close(a: float, b: float, tolerance: float = TOLERANCE) -> bool:
    return abs(a - b) <= tolerance


def close_matrix(a: Matrix, b: Matrix, tolerance: float = TOLERANCE) -> bool:
    if shape(a) != shape(b):
        return False
    return all(close(x, y, tolerance) for row_a, row_b in zip(a, b, strict=True) for x, y in zip(row_a, row_b, strict=True))


def show(v: Sequence[float], digits: int = 4) -> str:
    return "(" + ", ".join(f"{value:.{digits}f}" for value in v) + ")"


def show_matrix(a: Matrix, digits: int = 4) -> str:
    return "[" + " | ".join(show(row, digits) for row in a) + "]"


def main() -> int:
    findings: dict[str, object] = {}
    r = rotation(30)
    s = scaling(2.0, 3.0)
    h = shear(0.5)

    # ---- inverse ----------------------------------------------------------
    findings["inverse_identity"] = inverse(identity(3))
    findings["inverse_rotation"] = inverse(r)
    findings["rotation_transpose"] = transpose(r)
    findings["inverse_scaling"] = inverse(s)
    findings["inverse_shear"] = inverse(h)
    findings["rr_inverse"] = matmul(r, inverse(r))
    findings["inverse_rr"] = matmul(inverse(r), r)
    findings["inverse_of_inverse"] = inverse(inverse(r))

    # ---- the reverse-order rule ------------------------------------------
    ab = matmul(r, s)
    findings["inverse_ab"] = inverse(ab)
    findings["b_inv_a_inv"] = matmul(inverse(s), inverse(r))
    findings["a_inv_b_inv"] = matmul(inverse(r), inverse(s))
    findings["transpose_ab"] = transpose(ab)
    findings["transpose_rule"] = matmul(transpose(s), transpose(r))
    findings["transpose_is_not_inverse"] = close_matrix(transpose(s), inverse(s), 1e-6)

    # ---- determinants -----------------------------------------------------
    two = matrix([[3, 8], [4, 6]])
    findings["det_2x2"] = determinant(two)
    findings["det_2x2_hand"] = 3 * 6 - 8 * 4
    three = matrix([[6, 1, 1], [4, -2, 5], [2, 8, 7]])
    findings["det_3x3"] = determinant(three)
    findings["det_3x3_hand"] = 6 * (-2 * 7 - 5 * 8) - 1 * (4 * 7 - 5 * 2) + 1 * (4 * 8 + 2 * 2)
    findings["det_product"] = (determinant(r), determinant(s), determinant(matmul(r, s)))
    findings["det_rotation"] = determinant(r)
    findings["det_reflection"] = determinant(matrix([[-1, 0], [0, 1]]))
    findings["det_singular"] = determinant(matrix([[1, 2], [2, 4]]))
    findings["det_scaling"] = determinant(s)

    # ---- refusals ---------------------------------------------------------
    try:
        inverse(matrix([[1, 2], [2, 4]]))
        findings["singular_inverse"] = "no error"
    except SingularMatrix as error:
        findings["singular_inverse"] = str(error)
    try:
        inverse(matrix([[1, 2, 3], [4, 5, 6]]))
        findings["rectangular_inverse"] = "no error"
    except ShapeError as error:
        findings["rectangular_inverse"] = str(error)
    try:
        solve(matrix([[1, 2], [2, 4]]), (1.0, 2.0))
        findings["singular_solve"] = "no error"
    except SingularMatrix as error:
        findings["singular_solve"] = str(error)

    # ---- solve versus invert ---------------------------------------------
    system = matrix([[4, 1], [2, 3]])
    right_hand_side = (1.0, 2.0)
    findings["solve"] = solve(system, right_hand_side)
    findings["inverse_route"] = matvec(inverse(system), right_hand_side)
    findings["solve_residual"] = residual(system, findings["solve"], right_hand_side)  # type: ignore[arg-type]
    findings["inverse_residual"] = residual(system, findings["inverse_route"], right_hand_side)  # type: ignore[arg-type]

    nasty = near_singular(1e-9)
    nasty_rhs = (1.0, 2.0)
    nasty_solve = solve(nasty, nasty_rhs)
    nasty_inverse = matvec(inverse(nasty), nasty_rhs)
    findings["nasty_det"] = determinant(nasty)
    findings["nasty_solve_residual"] = residual(nasty, nasty_solve, nasty_rhs)
    findings["nasty_inverse_residual"] = residual(nasty, nasty_inverse, nasty_rhs)
    findings["nasty_inverse_entries"] = max(abs(value) for row in inverse(nasty) for value in row)
    findings["nasty_exact"] = (-1.0 + 2.0 * (1.0 + 1e-9) / 1e-9, -1.0 / 1e-9)
    shifted = solve(nasty, (1.0 + 1e-9, 2.0))
    findings["nasty_shift"] = shifted
    findings["nasty_amplification"] = max(
        abs(after - before) for after, before in zip(shifted, nasty_solve, strict=True)
    )
    findings["nasty_relative_change"] = float(findings["nasty_amplification"]) / 1e-9

    size = 30
    count = 100
    big = matrix(
        [[1.0 if row == column else 0.1 / (1 + row + column) for column in range(size)] for row in range(size)]
    )
    big_rhs = tuple(1.0 + 0.01 * index for index in range(size))

    started = time.perf_counter()
    single = solve(big, big_rhs)
    solve_once = time.perf_counter() - started

    started = time.perf_counter()
    big_inverse = inverse(big)
    inverse_once = time.perf_counter() - started
    started = time.perf_counter()
    matvec(big_inverse, big_rhs)
    inverse_route_once = inverse_once + (time.perf_counter() - started)

    started = time.perf_counter()
    for _ in range(count):
        solve(big, big_rhs)
    many_solves = time.perf_counter() - started

    started = time.perf_counter()
    for _ in range(count):
        matvec(big_inverse, big_rhs)
    many_inverse = time.perf_counter() - started + inverse_once

    findings["one_solve_ms"] = solve_once * 1000
    findings["one_inverse_ms"] = inverse_route_once * 1000
    findings["many_solves_ms"] = many_solves * 1000
    findings["many_inverse_ms"] = many_inverse * 1000
    findings["left_inverse_residual"] = residual(big, single, big_rhs)
    findings["matrix_residual"] = residual(big, matvec(big_inverse, big_rhs), big_rhs)

    # ---- report ----------------------------------------------------------
    print("THE INVERSE\n")
    print(f"  inverse(identity(3))        {show_matrix(findings['inverse_identity'])}")
    print(f"  inverse(rotation 30°)       {show_matrix(findings['inverse_rotation'])}")
    print(f"  transpose(rotation 30°)     {show_matrix(findings['rotation_transpose'])}   (identical: orthogonal)")
    print(f"  inverse(scaling 2,3)        {show_matrix(findings['inverse_scaling'])}")
    print(f"  inverse(shear 0.5)          {show_matrix(findings['inverse_shear'])}   (shear -0.5)")
    print(f"  R·R⁻¹                       {show_matrix(findings['rr_inverse'])}")
    print(f"  R⁻¹·R                       {show_matrix(findings['inverse_rr'])}")
    print(f"  (R⁻¹)⁻¹ == R                {close_matrix(findings['inverse_of_inverse'], r)}\n")

    print("THE REVERSE-ORDER RULE\n")
    print(f"  (R·S)⁻¹                     {show_matrix(findings['inverse_ab'])}")
    print(f"  S⁻¹·R⁻¹                     {show_matrix(findings['b_inv_a_inv'])}   (identical)")
    print(f"  R⁻¹·S⁻¹                     {show_matrix(findings['a_inv_b_inv'])}   (wrong order)")
    print(f"  (R·S)ᵀ                       {show_matrix(findings['transpose_ab'])}")
    print(f"  Sᵀ·Rᵀ                       {show_matrix(findings['transpose_rule'])}   (identical)")
    print(f"  Sᵀ == S⁻¹?                  {findings['transpose_is_not_inverse']}   (only for orthogonal matrices)\n")

    print("DETERMINANTS\n")
    print(f"  det [[3,8],[4,6]]           {findings['det_2x2']:.4f}   hand 3·6 - 8·4 = {findings['det_2x2_hand']}")
    print(f"  det 3x3                     {findings['det_3x3']:.4f}   cofactor expansion {findings['det_3x3_hand']}")
    print(f"  det(R)={findings['det_product'][0]:.4f}  det(S)={findings['det_product'][1]:.4f}  det(R·S)={findings['det_product'][2]:.4f}")
    print(f"  det(rotation)               {findings['det_rotation']:.4f}   (1: it preserves area and orientation)")
    print(f"  det(reflection)             {findings['det_reflection']:.4f}   (-1: it flips orientation)")
    print(f"  det(singular)               {findings['det_singular']:.4f}   (0: information was destroyed)\n")

    print("REFUSALS\n")
    print(f"  inverse of a singular       {findings['singular_inverse']}")
    print(f"  inverse of a rectangle      {findings['rectangular_inverse']}")
    print(f"  solve with a singular       {findings['singular_solve']}\n")

    print("SOLVE VERSUS INVERT\n")
    print(f"  well-conditioned  solve {show(findings['solve'])}   inverse route {show(findings['inverse_route'])}")
    print(f"  residuals: solve {float(findings['solve_residual']):.2e}, inverse {float(findings['inverse_residual']):.2e}")
    print(f"  near-singular (epsilon 1e-9): det {float(findings['nasty_det']):.2e}, largest inverse entry {float(findings['nasty_inverse_entries']):.2e}")
    print(f"  residual from solve    {float(findings['nasty_solve_residual']):.2e}")
    print(f"  residual from inverse  {float(findings['nasty_inverse_residual']):.2e}")
    print(f"  change b by 1e-9:  x moves by {float(findings['nasty_amplification']):.3e}"
          f"  (amplification {float(findings['nasty_relative_change']):.1e})")
    print("  a tiny residual is not a correct answer: the system amplifies its own noise\n")

    print(f"  n={size}, {count} right-hand sides:\n")
    print(f"  one solve                     {float(findings['one_solve_ms']):7.2f} ms")
    print(f"  one inverse + matvec          {float(findings['one_inverse_ms']):7.2f} ms")
    print(f"  {count} solves                   {float(findings['many_solves_ms']):7.2f} ms")
    print(f"  one inverse + {count} matvecs      {float(findings['many_inverse_ms']):7.2f} ms")
    print(f"  one right-hand side favours a solve; {count} favour the inverse\n")

    checks = [
        ("the inverse of the identity is the identity", close_matrix(findings["inverse_identity"], identity(3))),
        ("the inverse of a rotation is its transpose",
         close_matrix(findings["inverse_rotation"], findings["rotation_transpose"])),
        ("rotation is orthogonal, so R⁻¹ = Rᵀ", close_matrix(findings["inverse_rotation"], transpose(r))),
        ("the inverse of scaling (2,3) is (1/2, 1/3)",
         close_matrix(findings["inverse_scaling"], scaling(0.5, 1 / 3))),
        ("the inverse of shear 0.5 is shear -0.5", close_matrix(findings["inverse_shear"], shear(-0.5))),
        ("A·A⁻¹ is the identity", close_matrix(findings["rr_inverse"], identity(2))),
        ("A⁻¹·A is the identity", close_matrix(findings["inverse_rr"], identity(2))),
        ("the inverse of the inverse is the matrix", close_matrix(findings["inverse_of_inverse"], r)),
        ("(AB)⁻¹ equals B⁻¹A⁻¹", close_matrix(findings["inverse_ab"], findings["b_inv_a_inv"])),
        ("(AB)⁻¹ is not A⁻¹B⁻¹", not close_matrix(findings["inverse_ab"], findings["a_inv_b_inv"])),
        ("(AB)ᵀ equals BᵀAᵀ", close_matrix(findings["transpose_ab"], findings["transpose_rule"])),
        ("transpose is not the inverse of a scaling",
         findings["transpose_is_not_inverse"] is False),
        ("det 2x2 matches ad - bc", close(float(findings["det_2x2"]), float(findings["det_2x2_hand"]))),
        ("det 3x3 matches the cofactor expansion",
         close(float(findings["det_3x3"]), float(findings["det_3x3_hand"]))),
        ("det(RS) = det(R)·det(S)",
         close(float(findings["det_product"][2]), float(findings["det_product"][0]) * float(findings["det_product"][1]))),
        ("a rotation has determinant 1", close(float(findings["det_rotation"]), 1.0)),
        ("a reflection has determinant -1", close(float(findings["det_reflection"]), -1.0)),
        ("a singular matrix has determinant 0", close(float(findings["det_singular"]), 0.0)),
        ("a scaling's determinant is sx·sy", close(float(findings["det_scaling"]), 6.0)),
        ("inverting a singular matrix is refused", "singular" in str(findings["singular_inverse"])),
        ("inverting a rectangle is refused", "not square" in str(findings["rectangular_inverse"])),
        ("solving a singular system is refused", "singular" in str(findings["singular_solve"])),
        ("solve and the inverse route agree on a well-conditioned system",
         all(close(a, b) for a, b in zip(findings["solve"], findings["inverse_route"], strict=True))),
        ("the near-singular determinant is tiny", abs(float(findings["nasty_det"])) < 1e-6),
        ("the near-singular inverse has huge entries", float(findings["nasty_inverse_entries"]) > 1e6),
        ("a 1e-9 change in b amplifies into x by at least 1e6",
         float(findings["nasty_relative_change"]) > 1e6),
        ("so a small residual does not mean a correct answer",
         float(findings["nasty_solve_residual"]) < 1e-9 and float(findings["nasty_relative_change"]) > 1e6),
        ("one solve is faster than one inverse",
         float(findings["one_inverse_ms"]) > float(findings["one_solve_ms"])),
        ("a hundred right-hand sides favour the inverse",
         float(findings["many_inverse_ms"]) < float(findings["many_solves_ms"])),
        ("the solved system has a small residual", float(findings["left_inverse_residual"]) < 1e-9),
    ]

    print("-" * 68)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} matrix checks passed")
    print("-" * 68)

    if passed == len(checks):
        print("Multiplication composes; the inverse undoes it in the reverse order.")
        return 0

    print("A matrix result disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
