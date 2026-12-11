"""Compute the exact projective singular-fiber locus of the pinned oval cubic."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import struct
import sys

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
OUTPUTS = HERE.parent
INPUT = OUTPUTS / "9dvl-d3-moving-point-conic-20261203/FINAL_REMAINING.bin"
CUBIC = OUTPUTS / "9dvl-d3-singular-fiber-20261206/OVAL_CUBIC.json"
CATALOG_PATH = Path("ai/omreal/data/DIAG9_GRAPH_global_factor_census.npz")
CATALOG = next(path for path in (HERE.parents[1] / "finite-certificates" / CATALOG_PATH,
                                  HERE.parents[1] / CATALOG_PATH) if path.is_file())
if (OUTPUTS / "math-deps-20260915").is_dir():
    sys.path.insert(0, str(OUTPUTS / "math-deps-20260915"))
from flint import fmpz_mpoly_ctx

PIN = "4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e"
CUBIC_PIN = "aed6fa550e05ad72179be75a2da274fc118a27ad7110923dfcb1c6704b359090"
CATALOG_PIN = "3984ce87e11fd59d804e59568177248e218cd1c7bb07aae0a9f9f746858728bc"
ROW = 347490
TRIPLE = (2267, 6219, 12616)
BASE = {"d": 2, "f": 3, "g": 5}


def compositions(degree):
    for a in range(degree + 1):
        for b in range(degree - a + 1):
            yield (a, b, degree - a - b)


def determinant(matrix, ring):
    """Fraction-free elimination over the integer polynomial ring."""
    work = [row.copy() for row in matrix]
    previous = ring.constant(1)
    sign = 1
    for col in range(len(work) - 1):
        pivot_row = next((r for r in range(col, len(work)) if work[r][col]), None)
        if pivot_row is None:
            return ring.constant(0)
        if pivot_row != col:
            work[col], work[pivot_row] = work[pivot_row], work[col]
            sign = -sign
        pivot = work[col][col]
        for row in range(col + 1, len(work)):
            for k in range(col + 1, len(work)):
                numerator = pivot * work[row][k] - work[row][col] * work[col][k]
                quotient, remainder = divmod(numerator, previous)
                assert not remainder
                work[row][k] = quotient
            work[row][col] = ring.constant(0)
        previous = pivot
    return sign * work[-1][-1]


def macaulay(gradient, directions, ring, *, allow_zero=False):
    """Resultant of three homogeneous quadratics, including all projective patches."""
    monomials = list(compositions(4))
    quadratics = [sp.Poly(q, *directions) for q in gradient]
    parameters = sp.symbols("h i")
    coefficients = [{m: ring.from_dict({e: int(a) for e, a in sp.Poly(c, *parameters).terms()})
                     for m, c in q.terms()} for q in quadratics]
    matrix = []
    nonreduced = []
    for row, monomial in enumerate(monomials):
        divisors = [k for k, power in enumerate(monomial) if power >= 2]
        k = divisors[0]
        if len(divisors) > 1:
            nonreduced.append(row)
        multiplier = tuple(power - 2 * (j == k) for j, power in enumerate(monomial))
        matrix.append([
            coefficients[k].get(tuple(n - m for n, m in zip(target, multiplier)),
                                ring.constant(0))
            for target in monomials
        ])
    minor = [[matrix[r][c] for c in nonreduced] for r in nonreduced]
    denominator = determinant(minor, ring)
    assert denominator
    quotient, remainder = divmod(determinant(matrix, ring), denominator)
    assert not remainder and (quotient or allow_zero)
    return quotient


def load_cubic():
    raw = INPUT.read_bytes()
    assert sha256(raw).hexdigest() == PIN
    assert struct.unpack_from("<I", raw)[0] == 854335
    assert len(raw) == 4 + 6 * 854335
    assert struct.unpack_from("<3H", raw, 4 + 6 * ROW) == TRIPLE
    cubic_bytes = CUBIC.read_bytes()
    assert sha256(cubic_bytes).hexdigest() == CUBIC_PIN
    compiled = json.loads(cubic_bytes)
    assert compiled["input_sha256"] == PIN
    assert compiled["row"] == ROW and tuple(compiled["triple"]) == TRIPLE
    assert compiled["chart"] == [142, 18035, 8445, 0, -1, 4, 20165, 1]
    assert compiled["fixed_labels"] == [0, 1, 2, 3, 4, 6, 7]
    assert compiled["direction_basis_labels"] == [0, 2, 3] and compiled["center_label"] == 1
    base = {name: sp.Symbol(name) for name in compiled["base_coordinates"]}
    directions = sp.symbols("Y0:3")
    cubic = sum(
        sp.sympify(term["coefficient"].replace("^", "**"), locals=base)
        * sp.prod(y ** e for y, e in zip(directions, term["direction_exponents"]))
        for term in compiled["homogeneous_cubic_coefficients"]
    )
    return cubic, base, directions


def parent_points(h, i):
    return {j: sp.eye(4)[:, j] for j in range(4)} | {
        4: sp.ones(4, 1), 6: sp.Matrix([1, 2, i/5, 3]), 7: sp.Matrix([1, 5, h, i])}


def reconstruct(cubic, h, i, directions):
    """Rebuild slice quadrics and parent guards from the pinned chart factors."""
    assert sha256(CATALOG.read_bytes()).hexdigest() == CATALOG_PIN
    a, b, c, d, e, f, g = sp.symbols("a b c d e f g")
    coords = (a, b, c, d, e, f, g, h, i)
    with np.load(CATALOG, allow_pickle=False) as data:
        offsets = data["factor_offset"]
        exponents, coefficients = data["factor_exponent"], data["factor_coefficient"]
        polys = []
        for fid in (142, 18035, 8445):
            start, stop = offsets[fid:fid + 2]
            terms = {tuple(map(int, p)): int(n)
                     for p, n in zip(exponents[start:stop], coefficients[start:stop])}
            polys.append(sp.Poly.from_dict(terms, *coords).as_expr())
    assert sp.factor(polys[0] / (e * g - i)).is_number
    fixed = parent_points(h, i)
    brackets = {labels: sp.factor(sp.Matrix.hstack(*(fixed[j] for j in labels)).det())
                for labels in combinations(fixed, 4)}
    assert len(brackets) == 35 and all(brackets.values())
    x = sp.Symbol("X")
    u, v, w = directions
    forms = []
    for poly in polys[1:]:
        affine = sp.Poly(poly.subs({d: 2, e: i/5, f: 3, g: 5}), a, b, c)
        assert affine.total_degree() <= 2
        homogeneous = sp.Poly(sum(
            coefficient * u ** (2 - sum(powers)) * x ** powers[0]
            * v ** powers[1] * w ** powers[2]
            for powers, coefficient in affine.terms()), x)
        assert homogeneous.degree() == 1
        forms.append((homogeneous.nth(1), homogeneous.nth(0)))
    (lp, cp), (lq, cq) = forms
    projected = sp.Poly(lp*cq - lq*cp, h, i, *directions)
    scale = sp.Poly(cubic, h, i, *directions).exquo(projected)
    assert scale.total_degree() == 0 and not scale.is_zero
    return brackets, forms, scale.as_expr()


def sign_on_interval(poly, interval):
    """Prove a sign by enclosing the polynomial over a rational interval."""
    a, b = interval
    lower = upper = 0
    for coefficient in poly.all_coeffs():
        corners = [lower*a, lower*b, upper*a, upper*b]
        lower = min(corners) + coefficient
        upper = max(corners) + coefficient
    assert lower > 0 or upper < 0, "refine the isolating interval"
    return 1 if lower > 0 else -1


def classify_line(cubic, residual, brackets, forms, h, i, directions):
    """Isolate and classify every strict lifted singular direction with h=7."""
    u, v, w = directions
    f = sp.Poly(residual.subs(h, 7), i, domain=sp.QQ).monic()
    assert f.degree() == 19 and f.is_irreducible
    specialized = cubic.subs(h, 7)
    eqs = [sp.diff(specialized, y).subs(u, 1) for y in directions]
    groebner = sp.groebner(eqs + [f.as_expr()], v, w, i, domain=sp.QQ, order="grevlex").fglm("lex")
    v_eq, w_eq, defining = list(groebner)
    assert defining == f.as_expr()
    v_of_i, w_of_i = v - v_eq, w - w_eq
    assert v_of_i.free_symbols <= {i} and w_of_i.free_symbols <= {i}
    field_values = {u: sp.Poly(1, i, domain=sp.QQ),
                    v: sp.Poly(v_of_i, i, domain=sp.QQ),
                    w: sp.Poly(w_of_i, i, domain=sp.QQ)}

    def evaluate(expression):
        value = sp.Poly(0, i, domain=sp.QQ)
        for powers, coefficient in sp.Poly(expression.subs(h, 7), *directions).terms():
            term = sp.Poly(coefficient, i, domain=sp.QQ).rem(f)
            for y, power in zip(directions, powers):
                for _ in range(power):
                    term = (term * field_values[y]).rem(f)
            value += term
        return value

    assert all(evaluate(sp.diff(cubic, y)).is_zero for y in directions)
    assert all(evaluate(p).gcd(f).degree() == 0 for p in brackets.values())
    (lp, cp), (lq, cq) = [(evaluate(l), evaluate(c)) for l, c in forms]
    assert lp.gcd(f).degree() == 0
    radial = (-cp * lp.invert(f)).rem(f)
    assert (radial*lq + cq).rem(f).is_zero
    x = sp.Symbol("X")
    moving = sp.Matrix([u, x, v, w])
    fixed = parent_points(7, i)
    for labels in combinations(fixed, 3):
        bracket = sp.Poly(sp.Matrix.hstack(*(fixed[j] for j in labels), moving).det(), x)
        guard = (evaluate(bracket.nth(1)) * radial + evaluate(bracket.nth(0))).rem(f)
        assert guard.gcd(f).degree() == 0

    yy = evaluate(sp.diff(cubic, v, 2))
    zz = evaluate(sp.diff(cubic, w, 2))
    yz = evaluate(sp.diff(cubic, v, w))
    det = (yy*zz - yz**2).rem(f)
    dh = evaluate(sp.diff(cubic, h))
    assert dh.gcd(f).degree() == 0 and det.gcd(f).degree() == 0
    results = []
    for interval, multiplicity in f.intervals(eps=sp.Rational(1, 10**25)):
        assert multiplicity == 1
        det_sign = sign_on_interval(det, interval)
        kind = "acnode" if det_sign > 0 else "crossing node"
        results.append({"i_interval": [str(bound) for bound in interval],
                        "i_approx": str(sp.N(sum(interval) / 2, 9)), "kind": kind,
                        "direction_hessian_determinant_sign": det_sign,
                        "D_h_sign": sign_on_interval(dh, interval)})
    assert len(results) == 5
    return {"h": 7, "primitive_i_polynomial": str(f.clear_denoms()[1].primitive()[1].as_expr()),
            "direction_y0": 1, "fixed_parent_guards": len(brackets),
            "moving_parent_guards": 35, "roots": results}


def critical_i_values(residual, brackets, h, i, ring):
    """Project F=F_h=0 to the i-axis and strip globally forbidden values."""
    integer_poly = ring.from_dict({m: int(c) for m, c in residual.terms()})
    eliminant = integer_poly.resultant(integer_poly.derivative(0), 0)
    assert eliminant.total_degree() == 208
    unit, factors = eliminant.factor()
    assert ring.constant(unit) * product_factors(factors, ring) == eliminant
    records = []
    for factor, multiplicity in sorted(factors, key=lambda pair: (pair[0].total_degree(), str(pair[0]))):
        assert all(m[0] == 0 for m in factor.to_dict())
        polynomial = sp.Poly.from_dict({(m[1],): int(c) for m, c in factor.to_dict().items()}, i)
        expression = polynomial.as_expr()
        forbidden = [labels for labels, bracket in brackets.items()
                     if sp.rem(bracket, expression, h, i) == 0]
        intervals = [] if forbidden else polynomial.intervals(eps=sp.Rational(1, 10**8))
        records.append({"factor": str(factor), "degree": polynomial.degree(),
                        "multiplicity": multiplicity, "forbidden_base_brackets": forbidden,
                        "retained_real_root_intervals": [[str(a), str(b)] for (a, b), _ in intervals]})
    return {"resultant_unit": int(unit), "resultant_degree": int(eliminant.total_degree()),
            "resultant_factors": records,
            "retained_real_values": sum(len(entry["retained_real_root_intervals"]) for entry in records)}


def main():
    full, base, directions = load_cubic()
    cubic = full.subs({base[name]: value for name, value in BASE.items()})
    h, i = base["h"], base["i"]
    brackets, forms, scale = reconstruct(cubic, h, i, directions)
    gradient = [sp.diff(cubic, y) for y in directions]
    ring = fmpz_mpoly_ctx.get(("h", "i"), ordering="lex")
    fermat = sum(y**3 for y in directions)
    assert macaulay([sp.diff(fermat, y) for y in directions], directions, ring) == 3**12
    triangles = fermat - 3 * sp.prod(directions)
    assert not macaulay([sp.diff(triangles, y) for y in directions], directions, ring, allow_zero=True)
    resultant = macaulay(gradient, directions, ring)
    unit, factors = resultant.factor()
    assert ring.constant(unit) * product_factors(factors, ring) == resultant
    factor_records = []
    residuals = []
    for factor, exponent in sorted(factors, key=lambda pair: (pair[0].total_degree(), str(pair[0]))):
        polynomial = sp.Poly.from_dict({m: int(c) for m, c in factor.to_dict().items()}, h, i)
        forbidden = [labels for labels, bracket in brackets.items()
                     if sp.rem(bracket, polynomial.as_expr(), h, i) == 0]
        factor_records.append({"factor": str(factor), "multiplicity": exponent,
                               "total_degree": polynomial.total_degree(),
                               "fixed_parent_brackets_divisible_by_factor": forbidden})
        if not forbidden:
            residuals.append(polynomial)
    residual, = residuals
    assert residual.total_degree() == 19 and residual.degree(h) == 9 and residual.degree(i) == 19
    assert residual.eval({h: 7, i: 4}) != 0
    line = classify_line(cubic, residual.as_expr(), brackets, forms, h, i, directions)
    critical_values = critical_i_values(residual, brackets, h, i, ring)
    data = {"input_sha256": PIN, "compiled_cubic_sha256": CUBIC_PIN, "catalog_sha256": CATALOG_PIN,
            "row": ROW, "triple": TRIPLE, "fixed_base": BASE, "whole_source_closures": 0,
            "catalog_projection_scale": str(scale), "resultant_unit": int(unit),
            "resultant_factors": factor_records, "h7_strict_singular_fibers": line,
            "i_extremum_eliminant": critical_values}
    (HERE / "EXCEPTIONAL_REPLAY.json").write_text(json.dumps(data, indent=2) + "\n",
                                                encoding="utf-8", newline="\n")
    print("Resultant factors (degree, multiplicity, forbidden base):",
          [(entry["total_degree"], entry["multiplicity"], bool(entry["fixed_parent_brackets_divisible_by_factor"]))
           for entry in factor_records])
    print("Strict lifted singular directions:", [(entry["i_approx"], entry["kind"], entry["D_h_sign"])
                                                  for entry in line["roots"]])
    print("Retained real i-values for F=F_h=0:", critical_values["retained_real_values"])


def product_factors(factors, ring):
    value = ring.constant(1)
    for factor, exponent in factors:
        value *= factor ** exponent
    return value


if __name__ == "__main__":
    main()
