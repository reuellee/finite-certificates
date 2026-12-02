#!/usr/bin/env python3
"""
Exact pure-stdlib rational Krawczyk + Gershgorin certificate for:
  1. B2 (Row 232,157 = (2267, 4617, 20770), target 2267, type49 binomial):
     Strict REAL critical point of the true PGL(4)x(R*)^8-invariant Ceva ratio
     log|R_2267| on Y(4617, 20770) strictly inside the POSITIVE sign-compatible
     sector R_2267 = M1/M2 > +2.635 > 0, with exact (4+, 3-) saddle signature
     and opposite-sign deg<=1 single-point curvatures (kappa_5 < 0 < kappa_6, kappa_7).
     Refutes real submersion of 2-term Plucker binomials even on {M1/M2 > 0}.
  2. B1 (Row 750,646 = (5563, 4843, 19456), target 5563, type50 binomial):
     Strict REAL critical point of log|R_5563| on Y(4843, 19456) with exact
     (3+, 4-) Riemannian Hessian saddle signature.
  3. B3 (Row 433,362 = (2267, 8066, 25495), target 2267, type49 binomial):
     Strict REAL critical point of log|R_2267| on Y(8066, 25495) with exact
     (3+, 4-) saddle signature. Because 2267 omits label 7, KKT stationarity
     forces grad_7(f1) || grad_7(f2), making V_7(x*) 2-dimensional; exact
     interval certification proves Hess_Y(Phi)|_{V_7(x*)} has signature (1+, 1-)
     (hyperbolic fiber node -> saddle on V_7 alone!), resolving the apparent
     single-sign artifact from printing only min_eig(V_7) in HARVEST_SUMMARY.json.

Zero third-party dependencies (pure Python 3 stdlib + fractions.Fraction).
"""
from fractions import Fraction
import hashlib
import json
from itertools import combinations
from pathlib import Path
import struct
import zipfile

PIN_CATALOG_SHA256 = "3984ce87e11fd59d804e59568177248e218cd1c7bb07aae0a9f9f746858728bc"
PIN_INPUT_SHA256 = "5b64f302b87ad0a0277d88862c05c4af3305dee8ee481045d531c1533a96ba45"
PIN_REMAINDER_SHA256 = "12c358801d53af1dfeeb88e2636cccbfd996a45da0a45451bcaf27968a556987"
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent


def resolve_catalog() -> Path:
    candidates = [
        HERE / "DIAG9_GRAPH_global_factor_census.npz",
        REPO_ROOT / "ai" / "omreal" / "data" / "DIAG9_GRAPH_global_factor_census.npz",
        REPO_ROOT / "finite-certificates" / "ai" / "omreal" / "data" / "DIAG9_GRAPH_global_factor_census.npz",
    ]
    for p in candidates:
        if p.is_file():
            sha = hashlib.sha256(p.read_bytes()).hexdigest()
            assert sha == PIN_CATALOG_SHA256, f"Catalog SHA mismatch: {sha}"
            return p
    raise FileNotFoundError("Could not locate DIAG9_GRAPH_global_factor_census.npz")


def load_pinned_remainder_bytes() -> bytes:
    direct_candidates = [
        HERE / "FINAL_REMAINING.bin",
        REPO_ROOT / "research" / "d3_shared_plane_cut_20261129" / "FINAL_REMAINING.bin",
        REPO_ROOT / "outputs" / "9dvl-d3-shared-plane-cut-20261129" / "FINAL_REMAINING.bin",
    ]
    for p in direct_candidates:
        if p.is_file():
            raw = p.read_bytes()
            if hashlib.sha256(raw).hexdigest() == PIN_REMAINDER_SHA256:
                return raw
    # Reconstruct byte-for-byte from pinned INPUT_REMAINING.bin + SHARED_PLANE_WITNESSES.json in repo
    sp_dir = REPO_ROOT / "research" / "d3_shared_plane_cut_20261129"
    inp = sp_dir / "INPUT_REMAINING.bin"
    wit = sp_dir / "SHARED_PLANE_WITNESSES.json"
    if inp.is_file() and wit.is_file():
        raw_in = inp.read_bytes()
        assert hashlib.sha256(raw_in).hexdigest() == PIN_INPUT_SHA256
        wdata = json.loads(wit.read_text(encoding="utf-8"))
        removed = sorted(int(r["row_index"]) for r in wdata["witnesses"])
        cnt = struct.unpack_from("<I", raw_in, 0)[0]
        out = bytearray(struct.pack("<I", cnt - len(removed)))
        pos = 4
        for row in removed:
            stop = 4 + 6 * row
            out.extend(raw_in[pos:stop])
            pos = stop + 6
        out.extend(raw_in[pos:])
        res = bytes(out)
        assert hashlib.sha256(res).hexdigest() == PIN_REMAINDER_SHA256
        return res
    raise FileNotFoundError("Could not locate or reconstruct pinned FINAL_REMAINING.bin")

QUADS = tuple(combinations(range(8), 4))

WITNESSES = {
    "B2": {
        "row_index": 232157,
        "triple": (2267, 4617, 20770),
        "target": 2267,
        "pivots": (1, 3),
        "free7": (0, 2, 4, 5, 6, 7, 8),
        "x": (
            Fraction(1494370155418053, 1000000000000000),
            Fraction(2889248545809751, 10000000000000000),
            Fraction(539917992306353, 5000000000000000),
            Fraction(1833652520829507, 10000000000000000),
            Fraction(-26883646341447, 100000000000000),
            Fraction(-12113108852920427, 5000000000000000),
            Fraction(-17034635889849907, 10000000000000000),
            Fraction(-5804333289805681, 10000000000000000),
            Fraction(6647310393871757, 10000000000000000),
        ),
        "l1": Fraction(-630125573975943, 2000000000000000),
        "l2": Fraction(-22779441189211379, 10000000000000000),
        "rad": Fraction(1, 10**9),
        "expect_sig": (4, 3),
        "C_int": (
            (596, -9612, 1222, 445, 1342, 1865, 536),
            (-1732, 1675, 3239, -542, 8971, 1112, -1304),
            (-6993, -824, 265, 2424, 128, -4313, 5085),
            (-885, 651, 8928, -2109, -3713, 882, 270),
            (3682, 1324, 2235, 8560, 329, 1284, 2161),
            (-2551, -1125, 784, 3653, -1134, -3208, -8166),
            (-5186, 829, -1621, 1603, -1590, 7998, -854),
        ),
    },
    "B1": {
        "row_index": 750646,
        "triple": (5563, 4843, 19456),
        "target": 5563,
        "pivots": (3, 8),
        "free7": (0, 1, 2, 4, 5, 6, 7),
        "x": (
            Fraction(-45203220906511, 156250000000000),
            Fraction(1377825811669587, 1000000000000000),
            Fraction(-10636870194833657, 10000000000000000),
            Fraction(-109007609363643, 1000000000000000),
            Fraction(-2203345445401361, 5000000000000000),
            Fraction(8251367140406669, 10000000000000000),
            Fraction(-1933221798160041, 2000000000000000),
            Fraction(3408305723532687, 10000000000000000),
            Fraction(-549368202848491, 400000000000000),
        ),
        "l1": Fraction(2177811387647407, 2000000000000000),
        "l2": Fraction(5940589043770129, 2500000000000000),
        "rad": Fraction(1, 10**9),
        "expect_sig": (3, 4),
        "C_int": (
            (-2399, 695, 6440, 2493, 5725, 1214, -3438),
            (-7773, 832, -3246, -3875, 2611, 1887, 1717),
            (-565, 1860, -5643, 5999, 3326, -3952, -1308),
            (-4014, 2338, 3867, 986, -3679, -6390, 2851),
            (-3118, -6509, -768, 13, -2837, -1914, -5967),
            (-1693, -5050, 574, 5505, -480, 3163, 5546),
            (2190, -4693, 515, -3392, 5247, -4985, 3005),
        ),
    },
    "B3": {
        "row_index": 433362,
        "triple": (2267, 8066, 25495),
        "target": 2267,
        "pivots": (3, 5),
        "free7": (0, 1, 2, 4, 6, 7, 8),
        "x": (
            Fraction(-1244476176834557, 5000000000000000),
            Fraction(-7000421148241493, 5000000000000000),
            Fraction(2065723330511737, 10000000000000000),
            Fraction(1276007980151493, 5000000000000000),
            Fraction(-2441354954692777, 5000000000000000),
            Fraction(-1671851276324693, 10000000000000000),
            Fraction(18059652300232783, 10000000000000000),
            Fraction(6563887579430117, 5000000000000000),
            Fraction(387980003425283, 1250000000000000),
        ),
        "l1": Fraction(-3909152496829889, 1000000000000000),
        "l2": Fraction(-19678959409774731, 10000000000000000),
        "rad": Fraction(1, 10**9),
        "expect_sig": (3, 4),
        "C_int": (
            (2099, -1483, 7952, -1873, 3667, 410, -3612),
            (1554, 836, -1299, -9247, -3045, 324, -559),
            (-2108, -2581, -2767, 933, -1568, 3976, -7881),
            (-8773, -2993, 1441, -2462, 1115, -1521, 1540),
            (1140, -2162, -3438, -1785, 6941, 4951, 2515),
            (1949, -3336, -3504, -590, 3055, -7488, -2653),
            (2582, -8104, 1120, 720, -4008, 1016, 2966),
        ),
    },
}
C_DENOM = 10000


class Iv:
    """Exact closed real rational interval [lo, hi]."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo: Fraction, hi: Fraction | None = None):
        if hi is None:
            hi = lo
        if lo > hi:
            raise ValueError(f"Inverted interval [{lo}, {hi}]")
        self.lo = lo
        self.hi = hi

    def __add__(self, o):
        return Iv(self.lo + o.lo, self.hi + o.hi) if isinstance(o, Iv) else Iv(self.lo + o, self.hi + o)

    def __radd__(self, o):
        return self.__add__(o)

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, o):
        return Iv(self.lo - o.hi, self.hi - o.lo) if isinstance(o, Iv) else Iv(self.lo - o, self.hi - o)

    def __rsub__(self, o):
        return Iv(o - self.hi, o - self.lo)

    def __mul__(self, o):
        if not isinstance(o, Iv):
            return Iv(self.lo * o, self.hi * o) if o >= 0 else Iv(self.hi * o, self.lo * o)
        ps = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Iv(min(ps), max(ps))

    def __rmul__(self, o):
        return self.__mul__(o)

    def __pow__(self, e: int):
        if e == 0:
            return Iv(Fraction(1))
        if e == 1:
            return self
        if e == 2:
            if self.lo <= 0 <= self.hi:
                return Iv(Fraction(0), max(self.lo * self.lo, self.hi * self.hi))
            a, b = self.lo * self.lo, self.hi * self.hi
            return Iv(min(a, b), max(a, b))
        r = Iv(Fraction(1))
        for _ in range(e):
            r = r * self
        return r

    def inv(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("Real interval contains zero")
        return Iv(Fraction(1) / self.hi, Fraction(1) / self.lo)

    def __truediv__(self, o):
        return self * o.inv() if isinstance(o, Iv) else self * (Fraction(1) / o)

    def abs_max(self) -> Fraction:
        return max(abs(self.lo), abs(self.hi))

    def strictly_inside(self, outer: "Iv") -> bool:
        return outer.lo < self.lo and self.hi < outer.hi


def load_catalog_polys(fids):
    with zipfile.ZipFile(resolve_catalog(), "r") as zf:
        def load_arr(name):
            d = zf.read(name + ".npy")
            ver = (d[6], d[7])
            hlen = struct.unpack("<H" if ver == (1, 0) else "<I", d[8 : 10 if ver == (1, 0) else 12])[0]
            off = 10 if ver == (1, 0) else 12
            meta = eval(d[off : off + hlen].decode("latin1"))
            fmt = {"<i4": "i", "<i8": "q", "<u4": "I", "<u2": "H", "|u1": "B", "<u1": "B", "|i1": "b"}[meta["descr"]]
            sz = struct.calcsize(fmt)
            sh = meta["shape"]
            if len(sh) == 1:
                return list(struct.unpack(f"<{sh[0]}{fmt}", d[off + hlen : off + hlen + sh[0] * sz]))
            return [struct.unpack_from(f"<{sh[1]}{fmt}", d, off + hlen + i * sh[1] * sz) for i in range(sh[0])]

        fac_off = load_arr("factor_offset")
        fac_exp = load_arr("factor_exponent")
        fac_cof = load_arr("factor_coefficient")
    return {
        fid: {tuple(fac_exp[i]): int(fac_cof[i]) for i in range(fac_off[fid], fac_off[fid + 1])}
        for fid in fids
    }


def poly_add(p, q, sc=1):
    res = dict(p)
    for m, c in q.items():
        v = res.get(m, 0) + sc * c
        if v:
            res[m] = v
        elif m in res:
            del res[m]
    return res


def poly_mul(p, q):
    res = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(m1[k] + m2[k] for k in range(9))
            v = res.get(m, 0) + c1 * c2
            if v:
                res[m] = v
            elif m in res:
                del res[m]
    return res


def det4_gen(a, b, c, d):
    m01 = a[0] * b[1] - a[1] * b[0]
    m02 = a[0] * b[2] - a[2] * b[0]
    m03 = a[0] * b[3] - a[3] * b[0]
    m12 = a[1] * b[2] - a[2] * b[1]
    m13 = a[1] * b[3] - a[3] * b[1]
    m23 = a[2] * b[3] - a[3] * b[2]
    n01 = c[0] * d[1] - c[1] * d[0]
    n02 = c[0] * d[2] - c[2] * d[0]
    n03 = c[0] * d[3] - c[3] * d[0]
    n12 = c[1] * d[2] - c[2] * d[1]
    n13 = c[1] * d[3] - c[3] * d[1]
    n23 = c[2] * d[3] - c[3] * d[2]
    return m01 * n23 - m02 * n13 + m03 * n12 + m12 * n03 - m13 * n02 + m23 * n01


def verify_exact_pgl4_invariance(polys):
    Z = (0,) * 9
    ONE = {Z: 1}
    ZERO = {}
    V = [{tuple(1 if j == k else 0 for j in range(9)): 1} for k in range(9)]
    PTS = [
        (ONE, ZERO, ZERO, ZERO),
        (ZERO, ONE, ZERO, ZERO),
        (ZERO, ZERO, ONE, ZERO),
        (ZERO, ZERO, ZERO, ONE),
        (ONE, ONE, ONE, ONE),
        (ONE, V[0], V[1], V[2]),
        (ONE, V[3], V[4], V[5]),
        (ONE, V[6], V[7], V[8]),
    ]

    def pdet4(a, b, c, d):
        def m2(x, y, i, j):
            return poly_add(poly_mul(x[i], y[j]), poly_mul(x[j], y[i]), -1)

        acc = {}
        for x, y, s in (
            (m2(a, b, 0, 1), m2(c, d, 2, 3), 1),
            (m2(a, b, 0, 2), m2(c, d, 1, 3), -1),
            (m2(a, b, 0, 3), m2(c, d, 1, 2), 1),
            (m2(a, b, 1, 2), m2(c, d, 0, 3), 1),
            (m2(a, b, 1, 3), m2(c, d, 0, 2), -1),
            (m2(a, b, 2, 3), m2(c, d, 0, 1), 1),
        ):
            acc = poly_add(acc, poly_mul(x, y), s)
        return acc

    def bpoly_ord(q):
        inv = sum(q[i] > q[j] for i in range(4) for j in range(i + 1, 4))
        qs = tuple(sorted(q))
        p = pdet4(PTS[qs[0]], PTS[qs[1]], PTS[qs[2]], PTS[qs[3]])
        return p if inv % 2 == 0 else {m: -c for m, c in p.items()}

    def prod_bp(qs):
        r = ONE
        for q in qs:
            r = poly_mul(r, bpoly_ord(q))
        return r

    # 2267 (type49)
    M1_2267 = ((0, 2, 4, 6), (0, 1, 3, 4), (1, 2, 3, 5))
    M2_2267 = ((1, 2, 4, 6), (0, 1, 3, 5), (0, 2, 3, 4))
    for qs in (M1_2267, M2_2267):
        assert [sum(1 for q in qs if i in q) for i in range(8)] == [2, 2, 2, 2, 2, 1, 1, 0]
    P1_2267, P2_2267 = prod_bp(M1_2267), prod_bp(M2_2267)
    assert poly_add(P1_2267, P2_2267, -1) == polys[2267]
    assert P1_2267 == poly_add(V[3], V[5], -1)
    assert P2_2267 == poly_mul(V[1], poly_add(ONE, V[5], -1))

    # 5563 (type50)
    M1_5563 = ((0, 2, 6, 7), (0, 1, 3, 4), (1, 2, 3, 5))
    M2_5563 = ((1, 2, 6, 7), (0, 1, 3, 5), (0, 2, 3, 4))
    for qs in (M1_5563, M2_5563):
        assert [sum(1 for q in qs if i in q) for i in range(8)] == [2, 2, 2, 2, 1, 1, 1, 1]
    P1_5563, P2_5563 = prod_bp(M1_5563), prod_bp(M2_5563)
    assert poly_add(P2_5563, P1_5563, -1) == polys[5563]
    assert P1_5563 == poly_add(poly_mul(V[5], V[6]), poly_mul(V[3], V[8]), -1)
    assert P2_5563 == poly_mul(V[1], poly_add(V[5], V[8], -1))

    # Exact GL(4, Q) x (Q*)^8 invariance check at B2 center
    A = (
        (Fraction(3), Fraction(-1), Fraction(2), Fraction(1)),
        (Fraction(1), Fraction(4), Fraction(-2), Fraction(3)),
        (Fraction(-2), Fraction(1), Fraction(5), Fraction(-1)),
        (Fraction(2), Fraction(3), Fraction(-1), Fraction(4)),
    )
    assert det4_gen(A[0], A[1], A[2], A[3]) != 0
    scales = tuple(Fraction((-1) ** k * (k + 2), k + 1) for k in range(8))
    x0 = WITNESSES["B2"]["x"]
    Y0 = [
        (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(1), x0[0], x0[1], x0[2]),
        (Fraction(1), x0[3], x0[4], x0[5]),
        (Fraction(1), x0[6], x0[7], x0[8]),
    ]
    Y1 = [
        tuple(scales[p] * sum(A[r][c] * Y0[p][c] for c in range(4)) for r in range(4))
        for p in range(8)
    ]

    def pq(Ym, qs):
        r = Fraction(1)
        for q in qs:
            r *= det4_gen(Ym[q[0]], Ym[q[1]], Ym[q[2]], Ym[q[3]])
        return r

    r2267_0 = pq(Y0, M1_2267) / pq(Y0, M2_2267)
    r2267_1 = pq(Y1, M1_2267) / pq(Y1, M2_2267)
    assert r2267_0 == r2267_1 == (x0[3] - x0[5]) / (x0[1] * (Fraction(1) - x0[5]))

    r5563_0 = pq(Y0, M1_5563) / pq(Y0, M2_5563)
    r5563_1 = pq(Y1, M1_5563) / pq(Y1, M2_5563)
    assert r5563_0 == r5563_1 == (x0[5] * x0[6] - x0[3] * x0[8]) / (x0[1] * (x0[5] - x0[8]))


def eval_poly_vgh(p, x, zero_fn, scalar_fn):
    val = zero_fn()
    g = [zero_fn() for _ in range(9)]
    H = [[zero_fn() for _ in range(9)] for _ in range(9)]
    for m, c in p.items():
        mon = [(k, e) for k, e in enumerate(m) if e]
        v = scalar_fn(c)
        for k, e in mon:
            v = v * (x[k] ** e)
        val = val + v
        for idx1, (k1, e1) in enumerate(mon):
            p1 = scalar_fn(c * e1) * (x[k1] ** (e1 - 1))
            for j, (kj, ej) in enumerate(mon):
                if j != idx1:
                    p1 = p1 * (x[kj] ** ej)
            g[k1] = g[k1] + p1
            if e1 >= 2:
                p11 = scalar_fn(c * e1 * (e1 - 1)) * (x[k1] ** (e1 - 2))
                for j, (kj, ej) in enumerate(mon):
                    if j != idx1:
                        p11 = p11 * (x[kj] ** ej)
                H[k1][k1] = H[k1][k1] + p11
            for idx2 in range(idx1 + 1, len(mon)):
                k2, e2 = mon[idx2]
                p12 = scalar_fn(c * e1 * e2)
                for j, (kj, ej) in enumerate(mon):
                    ee = ej - (1 if j in (idx1, idx2) else 0)
                    if ee:
                        p12 = p12 * (x[kj] ** ee)
                H[k1][k2] = H[k1][k2] + p12
                H[k2][k1] = H[k2][k1] + p12
    return val, g, H


def log_r2267_vgh(x, zero_fn, one_val):
    # R = (f - d) / (b*(f - 1))
    b, d, f = x[1], x[3], x[5]
    fd = f - d
    fm1 = f - one_val
    ib = one_val / b
    ifd = one_val / fd
    ifm1 = one_val / fm1
    val = fd / (b * fm1)
    g = [zero_fn() for _ in range(9)]
    g[1] = -ib
    g[3] = -ifd
    g[5] = ifd - ifm1
    H = [[zero_fn() for _ in range(9)] for _ in range(9)]
    H[1][1] = ib * ib
    ifd2 = ifd * ifd
    H[3][3] = -ifd2
    H[3][5] = ifd2
    H[5][3] = ifd2
    H[5][5] = -ifd2 + ifm1 * ifm1
    return val, g, H


def log_r5563_vgh(x, zero_fn, one_val):
    # R = (f*g - d*i) / (b*(f - i))
    b, d, f, g6, i8 = x[1], x[3], x[5], x[6], x[8]
    u = f * g6 - d * i8
    fi = f - i8
    iu = one_val / u
    iu2 = iu * iu
    ib = one_val / b
    ifi = one_val / fi
    ifi2 = ifi * ifi
    val = u / (b * fi)
    du = {3: -i8, 5: g6, 6: f, 8: -d}
    g = [zero_fn() for _ in range(9)]
    g[1] = -ib
    g[3] = du[3] * iu
    g[5] = du[5] * iu - ifi
    g[6] = du[6] * iu
    g[8] = du[8] * iu + ifi
    H = [[zero_fn() for _ in range(9)] for _ in range(9)]
    H[1][1] = ib * ib
    # d^2(log|u|) = (u*H_u - du*du^T)/u^2; nonzero H_u: (3,8)=-1, (5,6)=+1
    Hu = {(3, 8): -one_val, (8, 3): -one_val, (5, 6): one_val, (6, 5): one_val}
    for r in (3, 5, 6, 8):
        for c in (3, 5, 6, 8):
            hrc = Hu.get((r, c), zero_fn())
            H[r][c] = (u * hrc - du[r] * du[c]) * iu2
    # -d^2(log|f - i|)
    H[5][5] = H[5][5] + ifi2
    H[5][8] = H[5][8] - ifi2
    H[8][5] = H[8][5] - ifi2
    H[8][8] = H[8][8] + ifi2
    return val, g, H


def invert_matrix_q(A, round_denom=10**18):
    n = len(A)
    M = [[Fraction(A[r][c]) for c in range(n)] + [Fraction(1 if r == k else 0) for k in range(n)] for r in range(n)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(M[r][i]))
        if M[piv][i] == 0:
            raise ZeroDivisionError("Singular center matrix")
        M[i], M[piv] = M[piv], M[i]
        iv = Fraction(1) / M[i][i]
        M[i] = [Fraction(round(u * iv * round_denom), round_denom) for u in M[i]]
        for r in range(n):
            if r != i and M[r][i] != 0:
                f = M[r][i]
                M[r] = [Fraction(round((M[r][c] - f * M[i][c]) * round_denom), round_denom) for c in range(2 * n)]
    return [M[r][n:] for r in range(n)]


def exact_det_int(M):
    A = [[Fraction(v) for v in row] for row in M]
    n = len(A)
    sgn = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if A[r][i] != 0), -1)
        if piv == -1:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            sgn = -sgn
        for r in range(i + 1, n):
            f = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= f * A[i][c]
    det = Fraction(sgn)
    for i in range(n):
        det *= A[i][i]
    return det


def cross3(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def certify_witness(name, polys, cfg, override_x=None, expect_sig=None, drop_quad=None):
    triple = cfg["triple"]
    targ = cfg["target"]
    f1, f2 = [u for u in triple if u != targ]
    p1, p2 = polys[f1], polys[f2]
    x_c = cfg["x"] if override_x is None else override_x
    l1_c, l2_c, rad = cfg["l1"], cfg["l2"], cfg["rad"]
    sig_req = cfg["expect_sig"] if expect_sig is None else expect_sig
    phi_fn = log_r2267_vgh if targ == 2267 else log_r5563_vgh

    v1_0, g1_0, H1_0 = eval_poly_vgh(p1, x_c, lambda: Fraction(0), Fraction)
    v2_0, g2_0, H2_0 = eval_poly_vgh(p2, x_c, lambda: Fraction(0), Fraction)
    vr_0, gp_0, Hp_0 = phi_fn(x_c, lambda: Fraction(0), Fraction(1))
    F0 = [gp_0[k] - l1_c * g1_0[k] - l2_c * g2_0[k] for k in range(9)] + [v1_0, v2_0]
    DF0 = [[Fraction(0)] * 11 for _ in range(11)]
    for r in range(9):
        for c in range(9):
            DF0[r][c] = Hp_0[r][c] - l1_c * H1_0[r][c] - l2_c * H2_0[r][c]
        DF0[r][9] = -g1_0[r]
        DF0[r][10] = -g2_0[r]
        DF0[9][r] = g1_0[r]
        DF0[10][r] = g2_0[r]
    Y_mat = invert_matrix_q(DF0)

    x_iv = [Iv(u - rad, u + rad) for u in x_c]
    l1_iv = Iv(l1_c - rad, l1_c + rad)
    l2_iv = Iv(l2_c - rad, l2_c + rad)
    w_c = list(x_c) + [l1_c, l2_c]
    w_iv = x_iv + [l1_iv, l2_iv]

    _, g1_B, H1_B = eval_poly_vgh(p1, x_iv, lambda: Iv(Fraction(0)), lambda c: Iv(Fraction(c)))
    _, g2_B, H2_B = eval_poly_vgh(p2, x_iv, lambda: Iv(Fraction(0)), lambda c: Iv(Fraction(c)))
    vr_B, gp_B, Hp_B = phi_fn(x_iv, lambda: Iv(Fraction(0)), Iv(Fraction(1)))

    DF_B = [[Iv(Fraction(0)) for _ in range(11)] for _ in range(11)]
    for r in range(9):
        for c in range(9):
            DF_B[r][c] = Hp_B[r][c] - l1_iv * H1_B[r][c] - l2_iv * H2_B[r][c]
        DF_B[r][9] = -g1_B[r]
        DF_B[r][10] = -g2_B[r]
        DF_B[9][r] = g1_B[r]
        DF_B[10][r] = g2_B[r]

    sym_r = Iv(-rad, rad)
    max_norm = Fraction(0)
    max_ratio = Fraction(0)
    kraw_ok = True
    for i in range(11):
        yf_i = sum(Y_mat[i][k] * F0[k] for k in range(11))
        row_norm = Fraction(0)
        acc = Iv(w_c[i] - yf_i)
        for j in range(11):
            entry = (Fraction(1) if i == j else Fraction(0)) - sum(Y_mat[i][k] * DF_B[k][j] for k in range(11))
            row_norm += entry.abs_max()
            acc = acc + entry * sym_r
        if row_norm > max_norm:
            max_norm = row_norm
        if not acc.strictly_inside(w_iv[i]):
            kraw_ok = False
        ratio = (acc - w_c[i]).abs_max() / rad
        if ratio > max_ratio:
            max_ratio = ratio
    if not kraw_ok or max_norm >= 1:
        raise AssertionError(f"{name} Krawczyk failed: ok={kraw_ok}, ||I-Y*DF||={float(max_norm)}")

    # All 70 parent 4-brackets strictly nonzero on B
    Z0, Z1 = Iv(Fraction(0)), Iv(Fraction(1))
    pts_B = [
        (Z1, Z0, Z0, Z0),
        (Z0, Z1, Z0, Z0),
        (Z0, Z0, Z1, Z0),
        (Z0, Z0, Z0, Z1),
        (Z1, Z1, Z1, Z1),
        (Z1, x_iv[0], x_iv[1], x_iv[2]),
        (Z1, x_iv[3], x_iv[4], x_iv[5]),
        (Z1, x_iv[6], x_iv[7], x_iv[8]),
    ]
    min_raw_b = None
    for q in QUADS:
        dq = Iv(Fraction(0)) if q == drop_quad else det4_gen(pts_B[q[0]], pts_B[q[1]], pts_B[q[2]], pts_B[q[3]])
        if dq.lo <= 0 <= dq.hi:
            raise AssertionError(f"{name} parent bracket {q} contains zero")
        lo_abs = min(abs(dq.lo), abs(dq.hi))
        if min_raw_b is None or lo_abs < min_raw_b:
            min_raw_b = lo_abs

    # Exact 7x7 Riemannian Hessian signature via Congruence + Gershgorin
    p0, p1_i = cfg["pivots"]
    det_piv = g1_B[p0] * g2_B[p1_i] - g1_B[p1_i] * g2_B[p0]
    if det_piv.lo <= 0 <= det_piv.hi:
        raise AssertionError(f"{name} tangent pivot minor contains zero")
    T_B = [[Iv(Fraction(0)) for _ in range(7)] for _ in range(9)]
    for col, k in enumerate(cfg["free7"]):
        T_B[k][col] = Iv(Fraction(1))
        T_B[p0][col] = -(g2_B[p1_i] * g1_B[k] - g1_B[p1_i] * g2_B[k]) / det_piv
        T_B[p1_i][col] = -(-g2_B[p0] * g1_B[k] + g1_B[p0] * g2_B[k]) / det_piv

    L_B = [[DF_B[r][c] for c in range(9)] for r in range(9)]
    LT_B = [[sum(L_B[r][m] * T_B[m][c] for m in range(9)) for c in range(7)] for r in range(9)]
    H7_B = [[sum(T_B[m][r] * LT_B[m][c] for m in range(9)) for c in range(7)] for r in range(7)]

    det_C = exact_det_int(cfg["C_int"])
    if det_C == 0:
        raise AssertionError(f"{name} singular congruence matrix C")
    C_q = [[Fraction(cfg["C_int"][r][c], C_DENOM) for c in range(7)] for r in range(7)]
    HC_B = [[sum(H7_B[r][m] * C_q[m][c] for m in range(7)) for c in range(7)] for r in range(7)]
    CHC_B = [[sum(C_q[m][r] * HC_B[m][c] for m in range(7)) for c in range(7)] for r in range(7)]

    n_pos = 0
    n_neg = 0
    min_gersh = None
    for i in range(7):
        d_ii = CHC_B[i][i]
        if d_ii.lo <= 0 <= d_ii.hi:
            raise AssertionError(f"{name} diagonal {i} contains zero")
        off_i = sum((CHC_B[i][j].abs_max() for j in range(7) if j != i), Fraction(0))
        margin = min(abs(d_ii.lo), abs(d_ii.hi)) - off_i
        if margin <= 0:
            raise AssertionError(f"{name} Gershgorin overlap on row {i}: {float(margin)}")
        if min_gersh is None or margin < min_gersh:
            min_gersh = margin
        if d_ii.lo > 0:
            n_pos += 1
        else:
            n_neg += 1
    if (n_pos, n_neg) != sig_req:
        raise AssertionError(f"{name} expected signature {sig_req}, got ({n_pos}, {n_neg})")

    # Exact deg<=1 single-point curvature signatures on labels p in {5, 6, 7} (chart blocks (0..2), (3..5), (6..8)).
    # When deg_targ(p) == 1 (p=5,6 for 2267; p=5,6,7 for 5563), V_p(x*) is 1D, spanned by v_p = grad_p(f1) x grad_p(f2).
    # When deg_targ(p) == 0 (p=7 for 2267), KKT gives l1*grad_7(f1) + l2*grad_7(f2) = 0 with l1,l2 != 0 on B,
    # so at the unique root x* in B, V_7(x*) = ker(grad_7(f1(x*))) is 2D; its exact 2x2 signature is certified
    # via the determinant and trace of W^T L_{77} W on B for an explicit basis W of ker(grad_7(f1(B))).
    if l1_iv.lo <= 0 <= l1_iv.hi or l2_iv.lo <= 0 <= l2_iv.hi:
        raise AssertionError(f"{name} multiplier interval contains zero")
    deg1_curv = {}
    for p_lbl, sl in ((5, (0, 1, 2)), (6, (3, 4, 5)), (7, (6, 7, 8))):
        if targ == 2267 and p_lbl == 7:
            a0, a1, a2 = g1_B[sl[0]], g1_B[sl[1]], g1_B[sl[2]]
            if a0.lo <= 0 <= a0.hi:
                raise AssertionError(f"{name} g1_7[0] contains zero")
            # Basis of ker(a0, a1, a2): w1 = (-a1, a0, 0), w2 = (-a2, 0, a0)
            W = ((-a1, a0, Iv(Fraction(0))), (-a2, Iv(Fraction(0)), a0))
            M2 = [[Iv(Fraction(0)) for _ in range(2)] for _ in range(2)]
            for r in range(2):
                for c in range(2):
                    acc = Iv(Fraction(0))
                    for i_a in range(3):
                        for i_b in range(3):
                            acc = acc + W[r][i_a] * L_B[sl[i_a]][sl[i_b]] * W[c][i_b]
                    M2[r][c] = acc
            det2 = M2[0][0] * M2[1][1] - M2[0][1] * M2[1][0]
            tr2 = M2[0][0] + M2[1][1]
            if det2.lo <= 0 <= det2.hi:
                raise AssertionError(f"{name} V_7 2x2 determinant contains zero")
            if det2.hi < 0:
                v7_sig = [1, 1]
            else:
                if tr2.lo <= 0 <= tr2.hi:
                    raise AssertionError(f"{name} V_7 2x2 trace contains zero")
                v7_sig = [2, 0] if tr2.lo > 0 else [0, 2]
            deg1_curv[str(p_lbl)] = {
                "dim_Vp": 2,
                "signature": v7_sig,
                "det2_enclosure": [float(det2.lo), float(det2.hi)],
                "tr2_enclosure": [float(tr2.lo), float(tr2.hi)],
            }
        else:
            vp = cross3((g1_B[sl[0]], g1_B[sl[1]], g1_B[sl[2]]), (g2_B[sl[0]], g2_B[sl[1]], g2_B[sl[2]]))
            n2 = vp[0] ** 2 + vp[1] ** 2 + vp[2] ** 2
            if n2.lo <= 0:
                raise AssertionError(f"{name} degenerate single-point tangent V_{p_lbl}")
            qp = Iv(Fraction(0))
            for a in range(3):
                for b in range(3):
                    qp = qp + vp[a] * L_B[sl[a]][sl[b]] * vp[b]
            if qp.lo <= 0 <= qp.hi:
                raise AssertionError(f"{name} uncertified sign for single-point curvature p={p_lbl}")
            kp = qp / n2
            deg1_curv[str(p_lbl)] = {
                "dim_Vp": 1,
                "kappa_enclosure": [float(kp.lo), float(kp.hi)],
                "sign": "+" if kp.lo > 0 else "-",
            }

    return {
        "row_index": cfg["row_index"],
        "triple": list(triple),
        "target": targ,
        "center_kkt_residual_max": float(max(abs(u) for u in F0)),
        "krawczyk_contraction_ratio": float(max_ratio),
        "norm_inf_I_minus_Y_DF": float(max_norm),
        "R_enclosure": [float(vr_B.lo), float(vr_B.hi)],
        "R_strictly_positive": bool(vr_B.lo > 0),
        "min_raw_parent_bracket_abs": float(min_raw_b),
        "hessian_signature": [n_pos, n_neg],
        "min_gershgorin_margin": float(min_gersh),
        "deg_le1_single_point_curvatures_5_6_7": deg1_curv,
    }


def verify_exact_mobius_collapse_2267():
    """
    Algebraically verify over Q that for R_2267(a..i) = (f - d) / (b*(f - 1)),
    moving any deg<=1 label p in {5, 6, 7} along ANY straight projective line
    x_p(s) = x_p + s * w_p satisfying d_{x_p}(log|R_2267|)(w_p) == 0 makes
    R_2267(x(s)) IDENTICALLY CONSTANT in s (hence d^2(log|R_2267|)/ds^2 == 0).
    """
    x0 = WITNESSES["B2"]["x"]
    b, d, f = x0[1], x0[3], x0[5]
    r0 = (f - d) / (b * (f - Fraction(1)))

    # Exact rational vectors w_p in ker(d_{x_p} R_2267) for p = 5, 6, 7:
    # p=5 (a,b,c): grad_5(log R) = (0, -1/b, 0) -> ker = span{(1,0,0), (0,0,1)}
    # p=6 (d,e,f): grad_6(log R) = (-1/(f-d), 0, 1/(f-d) - 1/(f-1)) = (-1/(f-d), 0, (d-1)/((f-d)(f-1)))
    #              -> ker = span{(d-1, 0, f-1), (0, 1, 0)}
    # p=7 (g,h,i): grad_7(log R) = (0, 0, 0) -> ker = R^3
    test_dirs = {
        5: (Fraction(3), Fraction(0), Fraction(-5), 0),
        6: (d - Fraction(1), Fraction(7), f - Fraction(1), 3),
        7: (Fraction(2), Fraction(-3), Fraction(5), 6),
    }
    checked = {}
    for p_lbl, (w0, w1, w2, base_idx) in test_dirs.items():
        vals = []
        for s in (Fraction(0), Fraction(1, 3), Fraction(-2, 5), Fraction(2)):
            xs = list(x0)
            xs[base_idx] += s * w0
            xs[base_idx + 1] += s * w1
            xs[base_idx + 2] += s * w2
            rs = (xs[5] - xs[3]) / (xs[1] * (xs[5] - Fraction(1)))
            assert rs == r0, f"Mobius collapse failed for p={p_lbl} at s={s}"
            vals.append(float(rs))
        checked[str(p_lbl)] = {"s_samples": [0.0, 1 / 3, -0.4, 2.0], "exact_constant": True}
    return checked


def main():
    raw_rem = load_pinned_remainder_bytes()
    sha = hashlib.sha256(raw_rem).hexdigest()
    assert sha == PIN_REMAINDER_SHA256, f"Remainder SHA mismatch: {sha}"
    n_rows = struct.unpack_from("<I", raw_rem, 0)[0]
    assert n_rows == 854767
    for name, cfg in WITNESSES.items():
        got = struct.unpack_from("<3H", raw_rem, 4 + 6 * cfg["row_index"])
        assert got == cfg["triple"], f"{name} row mismatch: {got} != {cfg['triple']}"

    all_fids = sorted({fid for cfg in WITNESSES.values() for fid in cfg["triple"]})
    polys = load_catalog_polys(all_fids)
    verify_exact_pgl4_invariance(polys)
    mobius_res = verify_exact_mobius_collapse_2267()

    cert_results = {}
    for name in ("B2", "B1", "B3"):
        cert_results[name] = certify_witness(name, polys, WITNESSES[name])

    # Verify the two key structural assertions across B2 and B3:
    assert cert_results["B2"]["R_strictly_positive"] is True
    assert cert_results["B2"]["deg_le1_single_point_curvatures_5_6_7"]["5"]["sign"] == "-"
    assert cert_results["B2"]["deg_le1_single_point_curvatures_5_6_7"]["6"]["sign"] == "+"
    assert cert_results["B2"]["deg_le1_single_point_curvatures_5_6_7"]["7"]["signature"] == [2, 0]
    assert cert_results["B3"]["deg_le1_single_point_curvatures_5_6_7"]["5"]["sign"] == "-"
    assert cert_results["B3"]["deg_le1_single_point_curvatures_5_6_7"]["6"]["sign"] == "-"
    assert cert_results["B3"]["deg_le1_single_point_curvatures_5_6_7"]["7"]["signature"] == [1, 1]

    # 5 adversarial corruption controls
    corruptions = {}
    for cname, fn in (
        (
            "b2_shifted_center",
            lambda: certify_witness(
                "B2", polys, WITNESSES["B2"],
                override_x=(WITNESSES["B2"]["x"][0] + Fraction(1, 1000),) + WITNESSES["B2"]["x"][1:],
            ),
        ),
        (
            "b2_wrong_definite_sig_7_0",
            lambda: certify_witness("B2", polys, WITNESSES["B2"], expect_sig=(7, 0)),
        ),
        (
            "b2_dropped_parent_bracket",
            lambda: certify_witness("B2", polys, WITNESSES["B2"], drop_quad=(0, 1, 2, 3)),
        ),
        (
            "b1_shifted_center",
            lambda: certify_witness(
                "B1", polys, WITNESSES["B1"],
                override_x=(WITNESSES["B1"]["x"][0] + Fraction(1, 1000),) + WITNESSES["B1"]["x"][1:],
            ),
        ),
        (
            "b3_wrong_sig_4_3",
            lambda: certify_witness("B3", polys, WITNESSES["B3"], expect_sig=(4, 3)),
        ),
    ):
        try:
            fn()
        except Exception as exc:
            corruptions[cname] = f"REJECTED: {type(exc).__name__}: {exc}"
        else:
            raise RuntimeError(f"Corruption control {cname} unexpectedly passed!")

    receipt = {
        "status": "PASS",
        "theorem_score": "2/9",
        "pinned_remainder_rows": n_rows,
        "pinned_remainder_sha256": sha,
        "pgl4_invariance_verified": True,
        "mobius_second_derivative_collapse_2267": mobius_res,
        "witnesses": cert_results,
        "adversarial_corruptions_rejected": len(corruptions),
        "corruption_controls": corruptions,
    }
    out_path = HERE / "BINOMIAL_SADDLE_REPLAY.json"
    out_path.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
