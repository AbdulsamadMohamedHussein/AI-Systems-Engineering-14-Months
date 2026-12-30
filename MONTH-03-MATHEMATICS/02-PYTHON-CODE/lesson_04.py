"""
MONTH 03 — DAY 04: SPAN, BASIS, INDEPENDENCE, RANK
The inverse exists only for maps that lose nothing. Today measures the loss.

    rref         reduced row echelon form, and the pivot columns it reports
    rank         the number of independent columns, and its invariants
    nullspace    the directions a matrix destroys, recovered exactly
    span         consistency: is b reachable, unique, or one of infinitely many?
    basis        coordinates depend on the basis; the vector does not
    product      rank(AB) <= min(rank A, rank B), measured on rank-1 factors
    honesty      rank is a decision: a tolerance can change the answer

No libraries: elimination is the instrument.

Usage
    python lesson_04.py

Exit code
    0  every rank claim matched the hand-computed answer
    1  a claim disagreed with this lesson
"""

from __future__ import annotations

import random
import sys
from collections.abc import Iterable, Sequence

Vector = tuple[float, ...]
Matrix = tuple[tuple[float, ...], ...]
BASE_TOLERANCE = 1e-9


class ShapeError(ValueError):
    """Raised when shapes cannot be combined."""


def matrix(rows: Iterable[Iterable[float]]) -> Matrix:
    built = tuple(tuple(float(value) for value in row) for row in rows)
    widths = {len(row) for row in built}
    if len(widths) != 1:
        raise ShapeError(f"rows of unequal length: widths {sorted(widths)}")
    return built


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


def tolerance_for(a: Matrix) -> float:
    """Scale the pivot floor with the matrix: the same rule, in the matrix's own units."""
    largest = max((abs(value) for row in a for value in row), default=0.0)
    return BASE_TOLERANCE * max(1.0, largest)


def rref(a: Matrix) -> tuple[Matrix, list[int]]:
    """Reduced row echelon form, and the pivot columns it found."""
    rows, columns = shape(a)
    floor = tolerance_for(a)
    reduced = [list(row) for row in a]
    pivots: list[int] = []
    row = 0
    for column in range(columns):
        if row >= rows:
            break
        best = max(range(row, rows), key=lambda index: abs(reduced[index][column]))
        if abs(reduced[best][column]) <= floor:
            continue
        reduced[row], reduced[best] = reduced[best], reduced[row]
        pivot = reduced[row][column]
        for index in range(columns):
            reduced[row][index] /= pivot
        for other in range(rows):
            if other == row:
                continue
            factor = reduced[other][column]
            if factor == 0.0:
                continue
            for index in range(columns):
                reduced[other][index] -= factor * reduced[row][index]
        pivots.append(column)
        row += 1
    return tuple(tuple(value) for value in reduced), pivots


def rank(a: Matrix) -> int:
    _, pivots = rref(a)
    return len(pivots)


def nullspace(a: Matrix) -> Matrix:
    """A basis for {v : Av = 0}, one vector per free column."""
    _, columns = shape(a)
    reduced, pivots = rref(a)
    free = [column for column in range(columns) if column not in pivots]
    basis: list[Vector] = []
    for column in free:
        vector = [0.0] * columns
        vector[column] = 1.0
        for row_index, pivot_column in enumerate(pivots):
            vector[pivot_column] = -reduced[row_index][column]
        basis.append(tuple(vector))
    return tuple(basis)


def augmented(a: Matrix, b: Sequence[float]) -> Matrix:
    rows, _ = shape(a)
    if len(b) != rows:
        raise ShapeError(f"cannot augment a {rows}-row matrix with a {len(b)}-vector")
    return tuple(tuple([*list(a[row]), float(b[row])]) for row in range(rows))


def solve_summary(a: Matrix, b: Sequence[float]) -> tuple[str, int, Vector | None]:
    """Report 'none', 'unique' or 'infinite', with the rank and one solution."""
    _, columns = shape(a)
    rank_a = rank(a)
    rank_augmented = rank(augmented(a, b))
    if rank_augmented > rank_a:
        return "none", rank_a, None
    if rank_a == columns:
        reduced, _ = rref(augmented(a, b))
        return "unique", rank_a, tuple(reduced[index][columns] for index in range(columns))
    reduced, pivots = rref(augmented(a, b))
    particular = [0.0] * columns
    for row_index, pivot_column in enumerate(pivots):
        if pivot_column < columns:
            particular[pivot_column] = reduced[row_index][columns]
    return "infinite", rank_a, tuple(particular)


def combination(coefficients: Sequence[float], basis: Sequence[Vector]) -> Vector:
    """Linear combination of the basis vectors, checked for matching dimension."""
    width = len(basis[0])
    if any(len(vector) != width for vector in basis):
        raise ShapeError("basis vectors have different dimensions")
    if len(coefficients) != len(basis):
        raise ShapeError(f"{len(coefficients)} coefficients for {len(basis)} basis vectors")
    total = [0.0] * width
    for weight, vector in zip(coefficients, basis, strict=True):
        for index, value in enumerate(vector):
            total[index] += weight * value
    return tuple(total)


def coordinates_of(v: Sequence[float], basis: Sequence[Vector]) -> Vector:
    """Express v in the given basis by solving B c = v."""
    width = len(v)
    rows = len(basis)
    built = tuple(tuple(float(vector[row]) for vector in basis) for row in range(width))
    if shape(built) != (width, rows):
        raise ShapeError("basis does not span this dimension")
    status, _, solution = solve_summary(built, v)
    if status != "unique" or solution is None:
        raise ShapeError(f"the basis does not give unique coordinates: {status}")
    return solution


def close(a: float, b: float, tolerance: float = BASE_TOLERANCE) -> bool:
    return abs(a - b) <= tolerance


def close_vector(a: Sequence[float], b: Sequence[float], tolerance: float = BASE_TOLERANCE) -> bool:
    return len(a) == len(b) and all(close(x, y, tolerance) for x, y in zip(a, b, strict=True))


def show(v: Sequence[float], digits: int = 4) -> str:
    return "(" + ", ".join(f"{value:.{digits}f}" for value in v) + ")"


def main() -> int:
    findings: dict[str, object] = {}

    # ---- rank -------------------------------------------------------------
    findings["rank_identity"] = rank(matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]]))
    findings["rank_dependent"] = rank(matrix([[1, 2], [2, 4]]))
    findings["rank_zero"] = rank(matrix([[0, 0], [0, 0]]))
    findings["rank_2x3"] = rank(matrix([[1, 2, 3], [2, 4, 6]]))
    findings["rank_diagonal"] = rank(matrix([[5, 0, 0], [0, 0, 0], [0, 0, 2]]))
    wide = matrix([[1, 0, 2, 1], [0, 1, 3, 1], [0, 0, 0, 0]])
    findings["rank_wide"] = rank(wide)
    findings["rank_row_equals_column"] = (rank(wide), rank(transpose(wide)))
    findings["rank_scaled"] = rank(matrix([[1e9, 2e9], [2e9, 4e9]]))

    # ---- rank and nullity -------------------------------------------------
    findings["nullity"] = {}
    for label, item in [
        ("identity 3", matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])),
        ("dependent 2x2", matrix([[1, 2], [2, 4]])),
        ("wide 3x4", wide),
    ]:
        _, columns = shape(item)
        findings["nullity"][label] = (rank(item), columns - rank(item))

    basis_null = nullspace(matrix([[1, 2], [2, 4]]))
    findings["nullspace"] = basis_null
    findings["nullspace_kills"] = matvec(matrix([[1, 2], [2, 4]]), basis_null[0])
    findings["nullspace_rank"] = rank(tuple(tuple(vector[column] for vector in basis_null) for column in range(2)))
    findings["nullspace_wide"] = nullspace(wide)

    # ---- span and consistency --------------------------------------------
    a_singular = matrix([[1, 2], [2, 4]])
    findings["in_span"] = solve_summary(a_singular, (3.0, 6.0))
    findings["not_in_span"] = solve_summary(a_singular, (3.0, 7.0))
    findings["consistent_rank"] = (rank(a_singular), rank(augmented(a_singular, (3.0, 6.0))))
    findings["inconsistent_rank"] = (rank(a_singular), rank(augmented(a_singular, (3.0, 7.0))))

    full = matrix([[1, 0], [0, 1]])
    findings["unique"] = solve_summary(full, (5.0, 6.0))

    status, _, particular = solve_summary(a_singular, (3.0, 6.0))
    direction = basis_null[0]
    family = [
        tuple(p + t * d for p, d in zip(particular, direction, strict=True)) for t in (0.0, 1.0, -2.5)
    ]  # type: ignore[arg-type]
    findings["family"] = family
    findings["family_solves"] = [matvec(a_singular, member) for member in family]

    # ---- redundant columns ------------------------------------------------
    features = matrix([[1, 0, 2], [0, 1, 1], [1, 1, 3]])
    findings["feature_rank"] = rank(features)
    findings["feature_columns"] = shape(features)[1]
    findings["redundancy"] = solve_summary(
        tuple(tuple(row[column] for column in (0, 1)) for row in features),
        tuple(row[2] for row in features),
    )

    # ---- basis change -----------------------------------------------------
    standard = ((1.0, 0.0), (0.0, 1.0))
    tilted = ((1.0, 1.0), (1.0, -1.0))
    v = (3.0, 4.0)
    findings["standard_coordinates"] = coordinates_of(v, standard)
    findings["tilted_coordinates"] = coordinates_of(v, tilted)
    findings["reconstructed"] = combination(findings["tilted_coordinates"], tilted)  # type: ignore[arg-type]
    findings["basis_independence"] = rank(tuple(tuple(vector[column] for vector in tilted) for column in range(2)))

    # ---- rank of a product ------------------------------------------------
    generator = random.Random(20261230)
    outer = []
    for _ in range(2):
        left = tuple(tuple(generator.uniform(-1, 1) for _ in range(6)) for _ in range(6))
        right = tuple(tuple(generator.uniform(-1, 1) for _ in range(6)) for _ in range(1))
        product = matmul(left, transpose(right))
        outer.append((rank(left), rank(transpose(right)), rank(product)))
    findings["rank_product"] = outer

    # ---- rank of X and X^T X ---------------------------------------------
    x = matrix([[1, 2], [2, 4], [3, 6], [4, 8]])
    findings["rank_x"] = rank(x)
    findings["rank_xtx"] = rank(matmul(transpose(x), x))

    # ---- rank is a decision ----------------------------------------------
    findings["near_dependent"] = {}
    for epsilon in (1e-3, 1e-6, 1e-16):
        item = matrix([[1, 1], [1, 1.0 + epsilon]])
        findings["near_dependent"][f"{epsilon:g}"] = rank(item)

    try:
        matvec(matrix([[1, 2]]), (1.0, 2.0, 3.0))
        findings["shape_error"] = "no error"
    except ShapeError as error:
        findings["shape_error"] = str(error)
    try:
        coordinates_of((1.0, 2.0), ((1.0, 1.0), (1.0, 1.0)))
        findings["bad_basis"] = "no error"
    except ShapeError as error:
        findings["bad_basis"] = str(error)

    print("RANK\n")
    print(f"  identity 3x3              {findings['rank_identity']}")
    print(f"  [[1,2],[2,4]]             {findings['rank_dependent']}   (row 2 is 2 x row 1)")
    print(f"  zero matrix               {findings['rank_zero']}")
    print(f"  [[1,2,3],[2,4,6]]         {findings['rank_2x3']}")
    print(f"  diag(5, 0, 2)             {findings['rank_diagonal']}   (a zero loses one dimension)")
    print(f"  a 3x4 with a zero row     {findings['rank_wide']}")
    print(f"  row rank == column rank   {findings['rank_row_equals_column']}")
    print(f"  scaling rows by 1e9       {findings['rank_scaled']}   (rank is scale-free)\n")

    print("RANK + NULLITY = NUMBER OF COLUMNS\n")
    for label, (value, nullity) in findings["nullity"].items():  # type: ignore[union-attr]
        print(f"  {label:<14} rank {value}, nullity {nullity}, total {value + nullity}")
    print(f"  nullspace of [[1,2],[2,4]]  {[show(vector) for vector in findings['nullspace']]}")
    print(f"  A times that vector         {show(findings['nullspace_kills'])}   (destroyed)")
    print(f"  the nullspace basis has rank {findings['nullspace_rank']}")
    print(f"  nullspace of the 3x4         {[show(vector) for vector in findings['nullspace_wide']]}\n")

    print("SPAN: NONE, ONE, OR INFINITELY MANY\n")
    print(f"  (3,6) reachable?   {findings['in_span'][0]}    ranks {findings['consistent_rank']}")
    print(f"  (3,7) reachable?   {findings['not_in_span'][0]}    ranks {findings['inconsistent_rank']}   (b is outside the span)")
    print(f"  identity system    {findings['unique'][0]}   solution {show(findings['unique'][2])}")
    print(f"  singular system    {status}, one solution {show(particular)}")
    for member, image in zip(findings["family"], findings["family_solves"], strict=True):
        print(f"    x = {show(member):<24} A x = {show(image)}")
    print("  every member of that family is a correct answer\n")

    print("REDUNDANT COLUMNS\n")
    print(f"  the 3x3 feature matrix has rank {findings['feature_rank']} of {findings['feature_columns']} columns")
    print(f"  column 3 as a combination of 1 and 2: {findings['redundancy'][0]}, coefficients {show(findings['redundancy'][2])}\n")

    print("COORDINATES DEPEND ON THE BASIS; THE VECTOR DOES NOT\n")
    print(f"  v = {show(v)}  in the standard basis   {show(findings['standard_coordinates'])}")
    print(f"  v = {show(v)}  in the tilted basis     {show(findings['tilted_coordinates'])}")
    print(f"  reconstructing from those coordinates  {show(findings['reconstructed'])}")
    print(f"  the tilted basis is independent        {findings['basis_independence'] == 2}\n")

    print("RANK OF A PRODUCT\n")
    for left_rank, right_rank, product_rank in findings["rank_product"]:
        print(f"  rank(left) {left_rank}, rank(right) {right_rank} -> rank(product) {product_rank}")
    print(f"  rank(X) = {findings['rank_x']}, rank(XᵀX) = {findings['rank_xtx']}   (equal, always)\n")

    print("RANK IS A DECISION\n")
    for epsilon, value in findings["near_dependent"].items():  # type: ignore[union-attr]
        print(f"  [[1,1],[1,1+{epsilon}]]  rank {value}")
    print("  the same matrix, two different answers, both honest, depending on the tolerance\n")

    print("REFUSALS\n")
    print(f"  matvec shape    {findings['shape_error']}")
    print(f"  dependent basis {findings['bad_basis']}\n")

    checks = [
        ("the identity has full rank", findings["rank_identity"] == 3),
        ("a duplicated row leaves rank 1", findings["rank_dependent"] == 1),
        ("the zero matrix has rank 0", findings["rank_zero"] == 0),
        ("a 2x3 with a doubled row has rank 1", findings["rank_2x3"] == 1),
        ("a diagonal with one zero has rank 2", findings["rank_diagonal"] == 2),
        ("a 3x4 with a zero row has rank 2", findings["rank_wide"] == 2),
        ("row rank equals column rank", findings["rank_row_equals_column"][0] == findings["rank_row_equals_column"][1]),
        ("rank ignores a uniform scale", findings["rank_scaled"] == 1),
        ("rank plus nullity equals the column count, in every case",
         all(value + nullity == columns for (value, nullity), columns in zip(
             findings["nullity"].values(), (3, 2, 4), strict=True))),  # type: ignore[union-attr]
        ("the nullspace vector is a multiple of (2,-1)",
         close_vector(findings["nullspace"][0], (-2.0, 1.0))),
        ("the matrix annihilates it", close_vector(findings["nullspace_kills"], (0.0, 0.0))),
        ("the nullspace basis is independent", findings["nullspace_rank"] == 1),
        ("the wide matrix has a two-dimensional nullspace", len(findings["nullspace_wide"]) == 2),
        ("(3,6) is in the span", findings["in_span"][0] == "infinite"),
        ("(3,7) is not in the span", findings["not_in_span"][0] == "none"),
        ("reachable means equal augmented rank",
         findings["consistent_rank"][0] == findings["consistent_rank"][1]),
        ("unreachable means a larger augmented rank",
         findings["inconsistent_rank"][1] > findings["inconsistent_rank"][0]),
        ("full column rank gives exactly one solution", findings["unique"][0] == "unique"),
        ("every member of the family solves the system",
         all(close_vector(image, (3.0, 6.0)) for image in findings["family_solves"])),
        ("the three family members are distinct", len(set(findings["family"])) == 3),
        ("the feature matrix has rank 2 of 3 columns", findings["feature_rank"] == 2),
        ("column 3 is exactly 2*col1 + 1*col2",
         close_vector(findings["redundancy"][2], (2.0, 1.0))),  # type: ignore[arg-type]
        ("coordinates in the standard basis are the vector itself",
         close_vector(findings["standard_coordinates"], v)),
        ("coordinates in the tilted basis are (3.5, -0.5)",
         close_vector(findings["tilted_coordinates"], (3.5, -0.5))),
        ("those coordinates rebuild the same vector", close_vector(findings["reconstructed"], v)),
        ("the tilted basis is independent", findings["basis_independence"] == 2),
        ("rank of a product never exceeds either factor",
         all(product <= min(left, right) for left, right, product in findings["rank_product"])),
        ("rank(X) equals rank(XᵀX)", findings["rank_x"] == findings["rank_xtx"]),
        ("a 1e-3 perturbation keeps rank 2", findings["near_dependent"]["0.001"] == 2),
        ("a 1e-16 perturbation is called rank 1", findings["near_dependent"]["1e-16"] == 1),
        ("a shape mismatch is refused", "1x2" in str(findings["shape_error"])),
        ("a dependent set is refused as a basis", "not give unique coordinates" in str(findings["bad_basis"])),
    ]

    print("-" * 68)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} rank checks passed")
    print("-" * 68)

    if passed == len(checks):
        print("Rank is how much information the matrix keeps.")
        return 0

    print("A rank claim disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
