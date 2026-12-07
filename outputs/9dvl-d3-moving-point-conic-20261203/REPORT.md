# Shared forbidden lines in moving-point quadrics

One incidence rule closed **358 whole D3 source orbits**. The ordered working remainder fell from **854,693 to 854,335**. The initial screen took **10.53 seconds** and exact replay took **2.10 seconds** on this machine. D3 remains open and the theorem score is **2/9**.

## Input and geometric rule

The input is the [854,693-row conic benchmark remainder](../9dvl-d3-conic-closure-benchmark-20261203/FINAL_REMAINING.bin), SHA-256 `579dd034ca4a831ace4b28b9eca3ff149eb39758370408c79f6e45e8a7822018`. The [factor and occurrence catalog](../../finite-certificates/ai/omreal/data/DIAG9_GRAPH_global_factor_census.npz) has SHA-256 `3984ce87e11fd59d804e59568177248e218cd1c7bb07aae0a9f9f746858728bc`. Row positions refer to this pinned input.

Fix seven parent points and use a projective frame made entirely from them. The chosen third wall is independent of the remaining moving parent point \(p\). Its level-zero equation determines a fixed-base coordinate with a unit pivot on the strict target. The other two primitive factors have total degree at most two in the three affine coordinates of \(p\). Homogenize both to quadrics \(Q_1,Q_2\) in the moving \(\mathbb{RP}^3\). The affine chart boundary is forbidden by a parent bracket, so homogenization preserves the entire strict fiber.

Choose a forbidden plane \(H\) spanned by three of the fixed parents. The certificate is a common homogeneous linear factor of \(Q_1|_H\) and \(Q_2|_H\), with coefficients polynomial in the five retained fixed-base parameters after clearing the third-wall pivot. This gives a real common line \(E\) in \(H\) wherever the coefficients do not all vanish. At an exceptional base where they do all vanish, the fixed-parent chart is still defined on an open neighborhood in the five parameters. Approach the base through points where the coefficient vector is nonzero. A convergent subsequence of the lines in the real projective dual of \(H\) gives a common line at the limiting base. This uses the continuity of the two restricted quadrics and the fact that the three fixed parents spanning \(H\) stay independent. The proof below works within each fixed base and therefore requires no continuous choice of \(E\) across bases.

## Why the shared line excludes compact components

At a fixed base, project the strict moving-point locus to the pencil of projective planes through \(E\), sending \(p\) to the plane \(E\vee p\). Strict points avoid \(H\), so this pencil parameter takes values in \(\mathbb{RP}^1\setminus\{H\}\), an open real line.

For each pencil plane \(S\), both quadrics vanish on the line \(E\) inside \(S\). Each restriction to \(S\) is therefore divisible by a linear equation for \(E\). In the strict part of \(S\), the two constraints are precisely the residual linear equations, each possibly identically zero on that plane. If the two linear equations are dependent or one vanishes, any strict solution in \(S\) belongs to a component of the strict part of a projective line or plane. This component is noncompact because the projective subspace is connected and contains a forbidden point on \(E\). It is closed in the fixed-parameter fiber and in the moving-point locus. A compact component of the moving-point locus cannot contain it.

At every point of a hypothetical compact component the residual linear equations are consequently independent within the pencil plane. They solve for a unique projective point and continue to do so in nearby planes, with the point remaining strict by openness of the original bracket conditions. The component is relatively open by semialgebraicity, so its projection is nonempty and open in the pencil with \(H\) removed. Its projection is also compact. This is impossible. Each connected component of the fixed-base strict moving-point locus is thus noncompact. Since it is closed in the original triple-wall locus, every full-source component meeting it is noncompact as well.

## Discovery, exact proof and coverage

On \(H\), write the two ternary polar matrices as \(P,Q\). A common line makes every member of the ternary pencil \(P+sQ\) singular. The modular screen checks this necessary condition at \(s=0,1,-1,\infty\) and at four deterministic fixed-base vectors modulo 65,521. The exact replay constructs both ternary quadratics over the integer polynomial ring, imposes the target level, and verifies their linear gcd in the three plane coordinates. Coefficient factors depending only on the fixed base do not count as a common line.

The first pass reached **518,767 eligible source rows** through one chart per available target role. All **358** distinct modular candidates replayed as actual common lines. Of these, **335** use canonical target \(142\) and **23** use canonical target \(123\). The second replay substitutes two spanning vectors and their sum into both original quadrics, independently of gcd extraction. It also verifies that the entire parent plane does not vanish for each accepted chart and checks the remainder byte for byte.

The batched pass precomputed per-factor sections for five target and moving-point profiles. It reached all **8,548,424** further admissible canonical-chart choices on the input with the first 358 closures skipped. It found **zero** additional modular candidates in **14.69 seconds**. This exhausts the shared-line screen across the tested canonical profiles. The first linear-plus-quadratic moving-point screen found zero eligible rows, and the separate proportional-section screen found zero candidates on its selected charts.

| Pass | New whole-source closures |
| --- | ---: |
| Moving-point linear plus quadratic | 0 |
| Common forbidden line, first charts | 358 |
| Common forbidden line, all remaining eligible canonical charts | 0 |
| Proportional parent-plane sections, selected charts | 0 |
| **Distinct total** | **358** |

## Replay and ordered remainder

[FINAL_REMAINING.bin](FINAL_REMAINING.bin) contains **854,335** rows in retained input order and has SHA-256 `4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e`. The [first exact replay](COMMON_LINE_REPLAY.json) records all accepted positions, plane supports and common linear factors. [Batch replay](BATCH_REPLAY.json) records the disjoint accounting. [Second replay](SECOND_LINE_REPLAY.json) records independent substitution checks of all 358 certificates and of the retained bytes.

Run from the workspace root using Python 3.11, NumPy, Numba, SymPy and the bundled FLINT dependencies.

```powershell
py -3.11 -B -u outputs/9dvl-d3-moving-point-conic-20261203/common_line.py
py -3.11 -B -u outputs/9dvl-d3-moving-point-conic-20261203/common_line.py --replay
py -3.11 -B -u outputs/9dvl-d3-moving-point-conic-20261203/batch.py
py -3.11 -B -u outputs/9dvl-d3-moving-point-conic-20261203/batch.py --replay
py -3.11 -B -u outputs/9dvl-d3-moving-point-conic-20261203/verify_line.py
```

[First screen](COMMON_LINE_SCREEN.json) · [Batched screen](BATCH_SCREEN.json) · [Linear plus quadratic screen](SCREEN.json) · [Proportional-section replay](PROPORTIONAL_REPLAY.json)
