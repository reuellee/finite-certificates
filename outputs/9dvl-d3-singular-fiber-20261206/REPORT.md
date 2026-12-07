# Base extrema and singular direction cubics

December 6, 2026. **Structural proof note; not independently refereed. No whole-source closures. D3 remains open, the theorem score is 2/9, and the working remainder is 854,335.**

## Scope and inputs

The selected [common-parent atlas](../9dvl-d3-tangent-point-families-20261203/REPORT.md) supplies one chart for each of 518,409 current source orbits. The ordered input has SHA-256 `4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e`; the factor catalog has SHA-256 `3984ce87e11fd59d804e59568177248e218cd1c7bb07aae0a9f9f746858728bc`; the chart archive has SHA-256 `e9094784205744bee51f8a264897ebd3ed8a680b6f415c1969fcb421d25616ab`. The hard triple is **not** among these selected common-parent charts. The certificate and five-dimensional base are as in the atlas report.

At a strict fixed base, project from the certified common parent. Write the moving quadrics as `Q_i = X L_i(Y)+C_i(Y)`, and put `D=L_1 C_2-L_2 C_1`, a homogeneous cubic in three direction coordinates. On `L_1 != 0` or `L_2 != 0`, the moving point is a continuous local graph over `D=0`. If `L_1=L_2=0` and the direction has a strict lift, it is a whole generator line, whose strict connected components are noncompact and closed in the strict fixed-base fiber. A compact full-source component cannot meet one.

## Proposed extremum lemma and proof

**Claim.** Let `K` be a compact connected component of the original strict triple locus in one of these charts. At any point where a retained fixed-base coordinate attains a maximum or minimum on `K`, its projected direction is an isolated real singular point of the cubic. The Hessian in an affine direction chart is definite. This is a necessary condition, not a closure certificate.

First fix the base. The projection of a compact fixed-base component contained in `K` is compact and relatively open in the whole real cubic: locally at any of its points a nonzero `L_i` solves for the moving point, and strictness persists. It is thus also closed, and contains the connected real-cubic component through that direction. Every deleted direction line corresponds to a forbidden parent plane; if the cubic component meets such a line, it cannot be the image of the compact strict component. The identically zero cubic is excluded likewise since its real projective plane is connected and meets a deleted line.

A smooth direction at a base-coordinate extremum is impossible: the implicit function theorem gives nearby direction solutions for bases on both sides of the alleged extremum, and the moving point and all strict inequalities persist. These solutions lie in `K` near the original point, since semialgebraic connected components are relatively open.

If a real singular point of a nonzero plane cubic is **not isolated** in its real locus, its connected cubic component meets a deleted line. For a reducible real cubic, a singular point either belongs to a real line component, or is a singular point of a real conic; the nonisolated conic is a real line, a pair of lines, or a connected real conic meeting a real line component at the singularity. For an irreducible singular cubic, projection from the singular point gives the usual homogeneous rational parametrization by `RP^1`. Its real image is compact and connected, contains a nonisolated singular point, and meets any deleted line not through that point: a real cubic has a point on that line, and every point away from the singularity is parametrized. The fixed-parent rays give deleted lines with no common point, so such a line exists. This rules out every nonisolated singularity at the extremum.

Finally, translate an isolated singular point to the origin in an affine direction chart. The polynomial has the form `q_2(y,z)+q_3(y,z)`. An indefinite `q_2` gives local real branches; `q_2=0` gives a real homogeneous cubic and hence a real line of zeros. If `q_2` has rank one, take it as `y^2` up to sign. If the coefficient of `z^3` in `q_3` is nonzero, a local real branch exists on one side of `z=0`; if it vanishes, the cubic is divisible by `y`, giving a real line of zeros. Therefore an isolated real singularity has definite `q_2` and is an ordinary isolated double point, or acnode.

This proof uses the atlas's exact common-parent and strict-chart claims; it has not received an independent mathematical review. In particular, it does **not** claim that such acnodes cannot occur for actual catalog factors.

## Necessary system at an extremum

Locally choose affine direction variables `y=(y1,y2)` and base variables `u=(u1,...,u5)`. Orient `D` so that `D_yy` is positive definite at the acnode. At a maximum of `u1` on `K`, the following are necessary:

`D=0`, `D_y=0`, `D_u2=...=D_u5=0`, `D_u1>=0`, and the Hessian of `D` in `(u2,...,u5,y1,y2)` is positive semidefinite.

For a minimum, reverse the last derivative sign. To see this, solve `D_y=0` for the local critical direction `y*(u)` and define `m(u)=D(u,y*(u))`. For bases just beyond a maximum, `m<0` would give a nearby zero of `D` because the local direction Hessian is positive definite; its strict lift would be in `K` and violate maximality. Thus `m>=0` on the near side `u1>=max(K)` and `m=0` at the endpoint. The derivative and transverse Hessian conditions follow; the full transverse Hessian condition is equivalent to the Schur-complement condition since `D_yy` is positive definite. Repeating for any base coordinate and either extremum gives ten necessary signed systems. **Infeasibility of any one complete signed system, with all strict reconstruction guards and all affine direction patches covered, excludes a compact component in that chart.** No such infeasibility is claimed here.

## Exact model that blocks a universal shortcut

In coordinates `[X:Y:Z:W]`, set

`Q1 = X Z - Y^2 - Z^2 - t W^2`, `Q2 = X W + Z^2`.

Both contain `P=[1:0:0:0]`, which lies on the forbidden plane `W=0`. Their projected cubic is `Z Q2 - W Q1 = Z^3+W(Y^2+Z^2+t W^2)`. At `t=0`, `[Y:Z:W]=[0:0:1]` is an isolated real direction singularity, with Hessian `2 I` in `(Y/W,Z/W)`, and its unique lift `[0:0:0:1]` avoids the forbidden plane. The exact solutions `[0:r:0:1]` with `t=-r^2` approach the acnode from below. This is an abstract quadric family, **not** a catalog factor triple or a full uniform-matroid configuration. It disproves the overly broad proposal that common-parent quadric geometry alone excludes strict acnodes; it does not exhibit a compact full-source component.

## Compiler and checks

The [compiler](compile_cubic.py) reconstructs the certified chart from the pinned archive, relabels the actual factors through the existing exact code, checks the common parent, and produces the ten cubic coefficients and all five base derivatives. It checks the assembly at three direction vectors in the exact polynomial ring. For the known fixed-base-oval triple, current row `347490`, the chosen chart has base coordinates `d,f,g,h,i` and 10 nonzero coefficients containing 293 terms in total. [Compiled equations](OVAL_CUBIC.json) are an input to feasibility work, not a solution of the signed system.

From the workspace root:

```powershell
py -3.11 -B outputs/9dvl-d3-singular-fiber-20261206/verify_local_model.py
py -3.11 -B outputs/9dvl-d3-singular-fiber-20261206/compile_cubic.py 347490 --out outputs/9dvl-d3-singular-fiber-20261206/OVAL_CUBIC.json
```

Both passed. The local-model check uses exact SymPy arithmetic; the compiler uses NumPy and the workspace's FLINT dependencies. To continue, derive strict reconstruction guards in each direction patch and test the signed systems first on the oval row, with exact treatment of nonzero denominators and all definiteness inequalities. A family-level exclusion and an independent proof review are required before any source count changes.
