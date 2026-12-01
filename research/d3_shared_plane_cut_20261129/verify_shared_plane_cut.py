#!/usr/bin/env python3
"""Standalone pure-stdlib exact rational verifier for the Shared-Plane (1,2,2)->(1,1,2)
Boundary-Root Theorem on FINAL_REMAINING.bin (10 newly certified whole-source D3 orbits).

Requires ONLY Python 3 standard library (no NumPy, Numba, or FLINT).
"""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import struct
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
REMAINDER = ROOT / "outputs" / "9dvl-d3-parent-plane-20261128" / "FINAL_REMAINING.bin"
CATALOG_NAME = "DIAG9_GRAPH_global_factor_census.npz"
CATALOG = ROOT / "finite-certificates" / "ai" / "omreal" / "data" / CATALOG_NAME

PIN_REMAINDER_SHA256 = "5b64f302b87ad0a0277d88862c05c4af3305dee8ee481045d531c1533a96ba45"
PIN_REMAINDER_COUNT = 854777
PIN_CATALOG_SHA256 = "3984ce87e11fd59d804e59568177248e218cd1c7bb07aae0a9f9f746858728bc"
PLANES = tuple(sorted(combinations(range(8), 3), key=lambda t: t[::-1]))
CONSTANT = (0,) * 9

WITNESS_ROWS = [
    (166156, (2267, 4306, 21883)),
    (166222, (2267, 4306, 23692)),
    (537442, (5563, 612, 21774)),
    (537451, (5563, 612, 21897)),
    (537454, (5563, 612, 21917)),
    (537459, (5563, 612, 22485)),
    (830705, (5563, 9715, 12009)),
    (830710, (5563, 9715, 12097)),
    (830730, (5563, 9715, 20213)),
    (830736, (5563, 9715, 20692)),
]


def read_npy(z: zipfile.ZipFile, name: str):
    with z.open(name) as f:
        magic = f.read(6)
        assert magic == b"\x93NUMPY"
        maj, _ = f.read(2)
        hlen = struct.unpack("<H", f.read(2))[0] if maj == 1 else struct.unpack("<I", f.read(4))[0]
        hdr = ast.literal_eval(f.read(hlen).decode("latin1"))
        return hdr, f.read()


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def normal3(p, q, r):
    return (
        det3((p[1], p[2], p[3]), (q[1], q[2], q[3]), (r[1], r[2], r[3])),
        -det3((p[0], p[2], p[3]), (q[0], q[2], q[3]), (r[0], r[2], r[3])),
        det3((p[0], p[1], p[3]), (q[0], q[1], q[3]), (r[0], r[1], r[3])),
        -det3((p[0], p[1], p[2]), (q[0], q[1], q[2]), (r[0], r[1], r[2])),
    )


def det4(a, b, c, d):
    n = normal3(a, b, c)
    return n[0] * d[0] + n[1] * d[1] + n[2] * d[2] + n[3] * d[3]


def eval_wall_det(pts, plane_ids):
    ns = [normal3(pts[i], pts[j], pts[k]) for (i, j, k) in (PLANES[idx] for idx in plane_ids)]
    return det4(ns[0], ns[1], ns[2], ns[3])


def multiply_polynomials(left, right):
    product = defaultdict(int)
    for left_exponents, left_coefficient in left.items():
        for right_exponents, right_coefficient in right.items():
            exponents = tuple(a + b for a, b in zip(left_exponents, right_exponents))
            product[exponents] += left_coefficient * right_coefficient
    return {exponents: coefficient for exponents, coefficient in product.items() if coefficient}


def polynomial_determinant(rows):
    determinant = defaultdict(int)
    for columns in permutations(range(len(rows))):
        inversions = sum(a > b for a, b in combinations(columns, 2))
        term = {CONSTANT: (-1) ** inversions}
        for row, column in zip(rows, columns):
            term = multiply_polynomials(term, row[column])
        for exponents, coefficient in term.items():
            determinant[exponents] += coefficient
    return {exponents: coefficient for exponents, coefficient in determinant.items() if coefficient}


def verify_literal_polynomials(occurrences, unit_counts, polynomials):
    zero, one = {}, {CONSTANT: 1}
    variables = [{tuple(int(i == j) for j in range(9)): 1} for i in range(9)]
    points = (
        *(tuple(one if i == j else zero for j in range(4)) for i in range(4)),
        (one, one, one, one),
        *((one, *variables[i : i + 3]) for i in range(0, 9, 3)),
    )
    normals = [
        tuple(
            polynomial_determinant([p[:i] + p[i + 1 :] for p in (points[a], points[b], points[c])])
            for i in range(4)
        )
        for a, b, c in PLANES
    ]
    # Omitting the cofactor signs changes all normal vectors by the same
    # invertible diagonal matrix. Its determinant is +1 in four coordinates.
    for factor, terms in polynomials.items():
        assert unit_counts[factor] == 0, f"Nonzero unit count for factor {factor}"
        literal = polynomial_determinant([normals[i] for i in occurrences[factor]])
        expected = {exponents: coefficient for coefficient, exponents in terms}
        negative = {exponents: -coefficient for exponents, coefficient in expected.items()}
        assert literal and literal in (expected, negative), f"Literal polynomial mismatch for factor {factor}"


def load_catalog(catalog):
    with zipfile.ZipFile(catalog) as z:
        _, of_b = read_npy(z, "occurrence_factor.npy")
        _, f4_b = read_npy(z, "occurrence_fourset.npy")
        _, uo_b = read_npy(z, "occurrence_unit_offset.npy")
        _, fo_b = read_npy(z, "factor_offset.npy")
        _, fe_b = read_npy(z, "factor_exponent.npy")
        _, fc_b = read_npy(z, "factor_coefficient.npy")
    of = struct.unpack(f"<{len(of_b)//4}I", of_b)
    uo = struct.unpack(f"<{len(uo_b)//4}I", uo_b)
    fo = struct.unpack(f"<{len(fo_b)//4}I", fo_b)
    fc = struct.unpack(f"<{len(fc_b)//8}q", fc_b)
    occ1 = {}
    n_units = {}
    for i, fac in enumerate(of):
        if fac not in occ1:
            occ1[fac] = tuple(f4_b[4 * i : 4 * i + 4])
            n_units[fac] = uo[i + 1] - uo[i]
    polys = {}
    needed = {f for _, tr in WITNESS_ROWS for f in tr}
    for fac in needed:
        s, e = fo[fac], fo[fac + 1]
        polys[fac] = [(fc[k], tuple(fe_b[9 * k : 9 * k + 9])) for k in range(s, e)]
    return occ1, n_units, polys


RATIONAL_SAMPLE = tuple(map(Fraction, (2, -5, 11, -3, 7, -13, 17, 23, -29)))


def pts_from_x(x):
    return [
        (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(1), x[0], x[1], x[2]),
        (Fraction(1), x[3], x[4], x[5]),
        (Fraction(1), x[6], x[7], x[8]),
    ]


def verify_witness_record(rec, occ1):
    tr = tuple(rec["triple"])
    iA, iB, iC = rec["roles_ABC"]
    pi_id = rec["shared_plane_id"]
    c = rec["moving_label"]
    w = rec["common_vertex"]
    oA, oB, oC = occ1[tr[iA]], occ1[tr[iB]], occ1[tr[iC]]

    # 2. Shared-plane and degree-drop incidence hypotheses
    sA, sB, sC = set(oA), set(oB), set(oC)
    if pi_id not in sA or pi_id not in sB or pi_id in sC:
        raise AssertionError("Shared plane condition failed")
    pi_pl = PLANES[pi_id]
    if c not in pi_pl:
        raise AssertionError("Moving label not in shared plane")
    a, b = [p for p in pi_pl if p != c]
    degA = sum(1 for x in oA if c in PLANES[x])
    degB = sum(1 for x in oB if c in PLANES[x])
    degC = sum(1 for x in oC if c in PLANES[x])
    if (degA, degB, degC) != (1, 2, 2):
        raise AssertionError(f"Expected c-degrees (1,2,2), got {(degA, degB, degC)}")

    # 3. Global non-degeneracy of Q_A and Pi_A = <a, b, Q_A>
    Af = [set(PLANES[x]) for x in oA if x != pi_id]
    all_lbls = set().union(*Af)
    if not any(sum(1 for s in Af if p in s) == 2 for p in all_lbls):
        raise AssertionError("Q_A rank-3 witness failed")
    line_ok = (any((P & {a, b}) == {a} for P in Af) and any(a not in Q for Q in Af)) or (
        any((P & {a, b}) == {b} for P in Af) and any(b not in Q for Q in Af)
    )
    if not line_ok:
        raise AssertionError("Q_A not-on-line(a,b) witness failed")

    # 4. Exact boundary-root concurrency at Q_B = Pi_A cap R2 cap R3
    Bf_ids = [x for x in oB if x != pi_id and c not in PLANES[x]]
    Bc_ids = [x for x in oB if x != pi_id and c in PLANES[x]]
    assert len(Bf_ids) == 2 and len(Bc_ids) == 1
    R2, R3 = set(PLANES[Bf_ids[0]]), set(PLANES[Bf_ids[1]])
    u, v = [p for p in PLANES[Bc_ids[0]] if p != c]
    if {u, v} == {a, b}:
        raise AssertionError("B's second moving plane coincides with Pi")
    Cf_ids = [x for x in oC if c not in PLANES[x]]
    Cc_ids = [x for x in oC if c in PLANES[x]]
    assert len(Cf_ids) == 2 and len(Cc_ids) == 2
    Cf0, Cf1 = set(PLANES[Cf_ids[0]]), set(PLANES[Cf_ids[1]])
    Cc0, Cc1 = set(PLANES[Cc_ids[0]]) - {c}, set(PLANES[Cc_ids[1]]) - {c}
    if w in {a, b, c}:
        raise AssertionError("Common vertex w must lie outside shared plane Pi")
    if not ({w} <= (R2 & R3 & Cf0 & Cf1)):
        raise AssertionError("Common vertex w not shared by R2, R3, Cf0, Cf1")
    if not ((Cc0 < R2 and Cc1 < R3) or (Cc0 < R3 and Cc1 < R2)):
        raise AssertionError("C moving planes do not collapse onto R2, R3 at Q_B")

    # 5. Exact rational arithmetic verification at a uniform 7-point base:
    #    - All 35 fixed brackets != 0
    #    - A point q_gen on L = Pi_A cap Plane_B has A(q_gen)=B(q_gen)=0 and C(q_gen)!=0
    #    - Boundary point Q_B = L cap R2 = L cap R3 has A(Q_B)=0, B(Q_B)=0, C(Q_B)=0, and brackets (c, R2) = (c, R3) = 0
    pts = pts_from_x(RATIONAL_SAMPLE)
    # Verify 7-point base uniformity
    other7 = [p for p in range(8) if p != c]
    for quad in combinations(other7, 4):
        if det4(pts[quad[0]], pts[quad[1]], pts[quad[2]], pts[quad[3]]) == 0:
            raise AssertionError("Base 7 points not uniform")
    Ns = [normal3(pts[i], pts[j], pts[k]) for (i, j, k) in PLANES]
    Af_ids = [x for x in oA if x != pi_id]
    QA = normal3(Ns[Af_ids[0]], Ns[Af_ids[1]], Ns[Af_ids[2]])
    PiA = normal3(pts[a], pts[b], QA)
    QB = normal3(PiA, Ns[Bf_ids[0]], Ns[Bf_ids[1]])
    PlaneB = normal3(pts[u], pts[v], QB)
    if QA == (0, 0, 0, 0) or PiA == (0, 0, 0, 0) or QB == (0, 0, 0, 0) or PlaneB == (0, 0, 0, 0):
        raise AssertionError("Degenerate geometric construction at rational test base")
    q_gen = normal3(PiA, PlaneB, (Fraction(3), Fraction(-5), Fraction(7), Fraction(11)))
    if q_gen == (0, 0, 0, 0):
        raise AssertionError("Degenerate generic point on L")
    pts_gen = list(pts)
    pts_gen[c] = q_gen
    if eval_wall_det(pts_gen, oA) != 0 or eval_wall_det(pts_gen, oB) != 0:
        raise AssertionError("Generic point on L failed A=0 or B=0")
    if eval_wall_det(pts_gen, oC) == 0:
        raise AssertionError("C vanishes identically on L at rational test base")
    pts_qb = list(pts)
    pts_qb[c] = QB
    if eval_wall_det(pts_qb, oA) != 0 or eval_wall_det(pts_qb, oB) != 0 or eval_wall_det(pts_qb, oC) != 0:
        raise AssertionError("Boundary point Q_B failed A=B=C=0")
    # Verify Q_B lies on forbidden parent plane R2 (and R3)
    r2_pts = list(PLANES[Bf_ids[0]])
    r3_pts = list(PLANES[Bf_ids[1]])
    if det4(QB, pts[r2_pts[0]], pts[r2_pts[1]], pts[r2_pts[2]]) != 0:
        raise AssertionError("Q_B not on R2")
    if det4(QB, pts[r3_pts[0]], pts[r3_pts[1]], pts[r3_pts[2]]) != 0:
        raise AssertionError("Q_B not on R3")

    return {
        "row_index": rec["row_index"],
        "triple": list(tr),
        "roles_ABC": [iA, iB, iC],
        "shared_plane": list(pi_pl),
        "moving_label": c,
        "common_vertex": w,
        "forbidden_planes": [list(PLANES[Bf_ids[0]]), list(PLANES[Bf_ids[1]])],
        "exact_rational_check": "PASS",
    }


def build_witnesses(occ1):
    records = []
    for row_idx, tr in WITNESS_ROWS:
        os = [occ1[f] for f in tr]
        ss = [set(o) for o in os]
        cs = [[sum(1 for x in o if p in PLANES[x]) for p in range(8)] for o in os]
        found = None
        for iA, iB, iC in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
            for pi in ss[iA] & ss[iB]:
                if pi in ss[iC]:
                    continue
                for c in PLANES[pi]:
                    if cs[iA][c] == 1 and cs[iB][c] == 2 and cs[iC][c] == 2:
                        Bf = [set(PLANES[x]) for x in os[iB] if x != pi and c not in PLANES[x]]
                        Cf = [set(PLANES[x]) for x in os[iC] if c not in PLANES[x]]
                        cw = Bf[0] & Bf[1] & Cf[0] & Cf[1]
                        if cw:
                            found = {
                                "row_index": row_idx,
                                "triple": list(tr),
                                "roles_ABC": [iA, iB, iC],
                                "shared_plane_id": pi,
                                "moving_label": c,
                                "common_vertex": next(iter(cw)),
                            }
                            break
                if found:
                    break
            if found:
                break
        assert found is not None, f"Could not construct witness for {tr}"
        records.append(found)
    return records


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier with Python assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    local_input = HERE / "INPUT_REMAINING.bin"
    local_catalog = HERE / CATALOG_NAME
    repository_catalog = ROOT / "ai" / "omreal" / "data" / CATALOG_NAME
    parser.add_argument("--input", type=Path, default=local_input if local_input.is_file() else REMAINDER)
    parser.add_argument("--catalog", type=Path, default=next(
        (path for path in (local_catalog, repository_catalog) if path.is_file()), CATALOG
    ))
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()

    raw = args.input.read_bytes()
    actual_sha = sha256(raw).hexdigest()
    assert actual_sha == PIN_REMAINDER_SHA256, f"Remainder hash mismatch: {actual_sha}"
    count = struct.unpack_from("<I", raw, 0)[0]
    assert count == PIN_REMAINDER_COUNT, f"Remainder count mismatch: {count}"
    assert len(raw) == 4 + 6 * count, "Unexpected remainder length"
    removed_rows = sorted(row_idx for row_idx, _ in WITNESS_ROWS)
    assert len(removed_rows) == len(set(removed_rows)), "Duplicate witness row"
    for row_idx, tr in WITNESS_ROWS:
        stored = struct.unpack_from("<HHH", raw, 4 + 6 * row_idx)
        assert stored == tr, f"Row {row_idx} mismatch: {stored} != {tr}"

    catalog_sha = sha256(args.catalog.read_bytes()).hexdigest()
    assert catalog_sha == PIN_CATALOG_SHA256, f"Catalog hash mismatch: {catalog_sha}"
    occ1, n_units, polys = load_catalog(args.catalog)
    verify_literal_polynomials(occ1, n_units, polys)
    witnesses = build_witnesses(occ1)
    verified = [verify_witness_record(rec, occ1) for rec in witnesses]

    # Adversarial corruption tests (must all fail!)
    corruptions = []
    base = dict(witnesses[0])
    for name, mod in [
        ("corrupt_shared_plane", {**base, "shared_plane_id": (base["shared_plane_id"] + 1) % 56}),
        ("corrupt_moving_label", {**base, "moving_label": (base["moving_label"] + 1) % 8}),
        ("corrupt_common_vertex", {**base, "common_vertex": (base["common_vertex"] + 1) % 8}),
        ("corrupt_roles_swap_AB", {**base, "roles_ABC": [base["roles_ABC"][1], base["roles_ABC"][0], base["roles_ABC"][2]]}),
    ]:
        rejected = False
        err_msg = ""
        try:
            verify_witness_record(mod, occ1)
        except AssertionError as e:
            rejected = True
            err_msg = str(e)
        assert rejected, f"Adversarial corruption {name} was NOT rejected!"
        corruptions.append({"name": name, "rejected": True, "reason": err_msg})

    remainder_count = count - len(removed_rows)
    remainder = bytearray(struct.pack("<I", remainder_count))
    start = 4
    for row in removed_rows:
        stop = 4 + 6 * row
        remainder.extend(raw[start:stop])
        start = stop + 6
    remainder.extend(raw[start:])
    assert len(remainder) == 4 + 6 * remainder_count
    remainder_hash = sha256(remainder).hexdigest()

    witness_data = {
        "input_sha256": actual_sha,
        "input_rows": count,
        "newly_certified_whole_sources": len(witnesses),
        "witnesses": witnesses,
    }
    replay = {
        "status": "PASS",
        "input_sha256": actual_sha,
        "input_rows": count,
        "catalog_sha256": catalog_sha,
        "exact_literal_identities": len(polys),
        "verified_whole_sources": len(verified),
        "remaining_rows": remainder_count,
        "remaining_sha256": remainder_hash,
        "adversarial_corruptions_rejected": f"{len(corruptions)}/{len(corruptions)}",
        "corruptions": corruptions,
        "records": verified,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output_remainder = args.output_dir / "FINAL_REMAINING.bin"
    if output_remainder.resolve() == args.input.resolve():
        raise ValueError("The output remainder must be separate from the pinned input")
    output_remainder.write_bytes(remainder)
    for filename, data in (("SHARED_PLANE_WITNESSES.json", witness_data), ("SHARED_PLANE_REPLAY.json", replay)):
        (args.output_dir / filename).write_bytes((json.dumps(data, indent=2) + "\n").encode("utf-8"))
    print(f"PASS: {len(verified)} whole-source closures, {len(polys)} exact literal identities, "
          f"{len(corruptions)} corruptions rejected, {remainder_count:,} rows remaining.")


if __name__ == "__main__":
    main()
