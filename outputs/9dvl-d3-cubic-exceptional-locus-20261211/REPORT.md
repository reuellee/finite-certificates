# Exact exceptional cubic locus for D3 row 347490

December 11, 2026. This cycle treats the selected common-parent chart of triple `(2267,6219,12616)` on `(d,f,g)=(2,3,5)`, with `h,i` free. The two-parameter singular-fiber locus on the strict fixed-parent base is exactly the zero set of one degree-19 polynomial `F(h,i)`. On `h=7` it has five strict lifted singular points, including an isolated real double point at `i≈2.78611329`. A second resultant confines possible `i`-extremum acnodes on the two-parameter base to 22 real `i` values. **Whole-source closures: 0. Working remainder: 854,335. Canonical D3 count: 1,162,302. Theorem score: 2/9.**

## Exact factorization and strict base

The replay specializes the [compiled direction cubic](../9dvl-d3-singular-fiber-20261206/OVAL_CUBIC.json) and independently reconstructs its projection from the three chart factors in the pinned catalog. In the normalized frame the first factor is proportional to `eg-i`, so its wall fixes `e=i/5). The moving point has homogeneous coordinates `[Y0:X:Y1:Y2]`. The two other factors homogenize as `X L_P(Y)+C_P(Y)` and `X L_Q(Y)+C_Q(Y)`. The reconstruction verifies `D=250 (L_P C_Q-L_Q C_P)` identically in all direction and slice-base variables.

Let `Δ=Res(D_Y0,D_Y1,D_Y2)`. The Macaulay matrix uses all 15 monomials of degree four. Each row uses the first square of a direction variable dividing its monomial to select the corresponding derivative and multiplier. The three monomials divisible by two squares index the extraneous minor. The replay computes both determinants by fraction-free elimination, checks that the minor is a nonzero polynomial and divides exactly, and verifies the output factorization by multiplication. The quotient identity holds as a polynomial, including when the specialized minor vanishes. Euler's identity makes vanishing of the three partials equivalent to a projective singular direction over the complex numbers, including the identically zero case. Fermat smooth and split triangle singular controls exercise the determinant construction. [Macaulay resultant formula](https://www.macaulay2.com/doc/Macaulay2-1.24.11/share/doc/Macaulay2/Resultants/html/_macaulay__Formula.html)

| Factor | Multiplicity in Δ | Example fixed bracket it divides |
| --- | ---: | --- |
| `i-15` | 3 | `(0,1,4,6)` |
| `i-3` | 4 | `(1,2,6,7)` |
| `i-9` | 2 | `(2,4,6,7)` |
| `5h-i` | 3 | `(1,3,6,7)` |
| `h-1` | 4 | `(1,3,4,7)` |
| `h-i` | 2 | `(0,1,4,7)` |
| `10h-i²+6i-15` | 3 | `(1,4,6,7)` |
| `F(h,i)` | 1 | — |

Brackets use transformed chart labels from 0 to 7. Divisibility is computed against all 35 fixed parent brackets. Thus on the strict fixed-parent base each of the seven lower-degree factors is nonzero. The replay records the full primitive `F`, which has degree 9 in `h` and degree 19 in `i`. This characterizes **complex projective singularity of the cubic over the strict fixed-parent base**. A real and strict moving-point lift requires additional conditions.

## Strict isolated double point

At `h=7`, `F(7,i)` has degree 19 and is irreducible over the rationals. Exact real-root isolation gives five simple roots. Strict points must have `Y0≠0`, since `Y0=0` puts the moving point in the plane of fixed labels `(1,2,3)`. The lexicographic Gröbner basis in the patch `Y0=1`, with `F(7,i)=0` adjoined, gives one `(Y1,Y2)` for each root as polynomials in `i`. The left radial coefficient is invertible modulo `F(7,i)`. The replay reconstructs `X` and checks the second quadric and all 70 parent brackets in this number field.

| Approximate i | Real local type | Sign of D_h |
| ---: | --- | ---: |
| −39.5988000 | Crossing node | + |
| 0.703959382 | Crossing node | + |
| 2.78611329 | Isolated double point (acnode) | + |
| 3.90794048 | Crossing node | + |
| 7.67566252 | Crossing node | − |

The types follow from exact nonzero signs of the affine direction Hessian determinant, obtained by rational interval evaluation. At the acnode `D_h≠0`. Holding the direction fixed, the implicit function theorem solves `D=0` for `h` through the point for nearby `i) on both sides. All parent brackets and the radial pivot persist by continuity. Thus this strict acnode cannot be a local extremum of `i` when `h` is allowed to vary. It gives an actual catalog counterexample to excluding strict acnodes in every common-parent fiber. It provides no compact-component example.

## Finite residual test for i extrema

At a real double point with nonsingular direction Hessian, solve the two affine direction gradient equations locally for the stationary direction `y*(h,i)` and set `m(h,i)=D(h,i,y*(h,i))`. Then `m_h=D_h` at the point. To relate this to `F`, form the homogeneous resultant of the derivatives of `D+tY0³`. It vanishes for `t=-m(h,i)` near the point because the affine gradient and value vanish there. The difference between its values at `t=0` and `t=-m(h,i)` is `m(h,i)` times a real-analytic function. At a strict fixed base the other seven factors of `Δ` are units, so locally `F=m` times a real-analytic function. Consequently `D_h=0` at a strict acnode implies `F_h=0` there. This argument also covers singular points of the residual curve `F=0`.

At a strict lifted point with `D_h≠0`, the two-sided path in `i` above rules out an `i` extremum directly. For the acnode condition in the [December 6 proposed lemma](../9dvl-d3-singular-fiber-20261206/REPORT.md), it therefore suffices on this slice to check candidates over `F=F_h=0`. The replay computes `Res_h(F,F_h)`, of degree 208 in `i`, with 13 distinct integer factors. Seven factors vanish only at forbidden fixed-parent values. The other six have 22 distinct real roots in total, recorded by exact isolating intervals. These are possible coordinates. The resultant can include a leading coefficient zero, a nonreal `h`, or a point without a strict acnode lift. The cycle leaves those lifts and transverse derivative and Hessian tests for follow-up. It also leaves other base slices, other charts, whole-source noncompactness and independent review of the December 6 lemma open.

## Inputs and replay

| Input | SHA-256 |
| --- | --- |
| [Ordered remainder](../9dvl-d3-moving-point-conic-20261203/FINAL_REMAINING.bin) | `4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e` |
| [Compiled chart cubic](../9dvl-d3-singular-fiber-20261206/OVAL_CUBIC.json) | `aed6fa550e05ad72179be75a2da274fc118a27ad7110923dfcb1c6704b359090` |
| Catalog `ai/omreal/data/DIAG9_GRAPH_global_factor_census.npz` | `3984ce87e11fd59d804e59568177248e218cd1c7bb07aae0a9f9f746858728bc` |

From the workspace root or research branch root, with Python 3.11, SymPy 1.14.0, NumPy 2.4.6 and python-flint 0.9.0 available, run:

```powershell
py -3.11 -B -u outputs/9dvl-d3-cubic-exceptional-locus-20261211/replay.py
```

The script accepts the workspace's bundled FLINT installation and regenerates [EXCEPTIONAL_REPLAY.json](EXCEPTIONAL_REPLAY.json). It takes the chart's relabeling from the pinned prior receipt and separately checks the chart polynomial reconstruction, strict brackets, and current row identity. The ordered remainder is read only. The literature review is in [LITERATURE.md](LITERATURE.md).
