# Generic smoothness in a two-parameter base family

December 7, 2026. **Exact generic-family result, no whole-source closures. D3 remains open; theorem score 2/9 and working remainder 854,335.**

For current row 347490, triple `(2267,6219,12616)`, use the selected common-parent chart and its direction cubic from the [December 6 compiler](../9dvl-d3-singular-fiber-20261206/REPORT.md). On the two-parameter base family `d=2, f=3, g=5`, with `h,i` free, there is a nonempty Zariski-open subset of the complex `(h,i)` plane on which the projective direction cubic is smooth. Thus the cubic has no singular direction on that subset, and in particular none of the singular-direction extremum candidates considered in the proposed extremum lemma can occur there. This statement holds independently of that lemma. It does not exclude candidates on the exceptional algebraic set, nor prove that set avoids the strict domain; it is not a whole-source closure.

## Proof and exact check

The replay specializes the compiled homogeneous cubic at `(h,i)=(7,4)` and computes the ideals of its three homogeneous direction partial derivatives over the rationals in each of the three projective patches `Y_j=1`. All three Gröbner bases are `[1]`. Euler's homogeneous identity makes the cubic equation automatic where its derivatives vanish, so the fiber is smooth over the complex numbers. The cubic has degree three at this point.

The homogeneous resultant of the three quadratic partial derivatives is a polynomial in `h,i` and is nonzero at `(7,4)`, since these derivatives have no common projective zero there. Its nonvanishing defines the claimed nonempty Zariski-open set. We do not compute its coefficients or claim to describe its zero set. The preceding [guarded-slice report](../9dvl-d3-acnode-guards-20261206/REPORT.md) independently establishes that this base admits strict source points, with three exact real directions in the recorded control. Its `h=7` one-parameter result excludes a stronger system involving transverse derivatives; neither result controls the entire two-parameter family.

An attempted direct Gröbner calculation of the full necessary system over both free base variables was stopped without a result. A separate calculation over the rational function field established a unit ideal in one direction patch before it was stopped; the completed witness above gives the generic conclusion in all patches without relying on that unfinished computation. No feasibility or exclusion claim is made on the exceptional locus.

## Inputs and replay

- Ordered remainder: `outputs/9dvl-d3-moving-point-conic-20261203/FINAL_REMAINING.bin`, SHA-256 `4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e`.
- Compiled input: `outputs/9dvl-d3-singular-fiber-20261206/OVAL_CUBIC.json`; its hash is in [GENERIC_REPLAY.json](GENERIC_REPLAY.json).
- Exact replay from the workspace root with Python 3.11 and SymPy: `py -3.11 -B -u outputs/9dvl-d3-two-parameter-extrema-20261207/generic.py`.

The replay uses the existing compiled cubic; it is not an independent catalog-to-cubic verification. No remainder was generated or altered. The next substantive step is to compute or bound the exceptional resultant locus and test the guarded necessary equations there.
