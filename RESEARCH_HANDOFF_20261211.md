# D3 exceptional cubic locus checkpoint

December 11, 2026. Theorem score **2/9**. D3 remains open. The canonical ledger records **1,162,302** unresolved D3 source orbits. The ordered working remainder contains **854,335** source orbits with SHA-256 `4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e`.

On the selected common-parent chart for row 347490, the strict fixed-base singular-cubic locus on `(d,f,g)=(2,3,5)` is a degree-19 curve. The line `h=7` has five strict lifted singular points. One is an acnode at `i≈2.78611329`, with a nonzero transverse derivative allowing local motion in `i` in both directions. The base polar reduces the residual `i`-extremum check to 22 candidate real values on the two-parameter slice. The next step is exact lifting and guard verification at those values. No whole source was closed. [Proof and replay](outputs/9dvl-d3-cubic-exceptional-locus-20261211/REPORT.md) · [Literature review](outputs/9dvl-d3-cubic-exceptional-locus-20261211/LITERATURE.md)

The replay uses Python 3.11 with NumPy, SymPy and python-flint. The branch contains its three input files. The previous branch checkpoint is `f70d27052075953b47394f87468a32eb2b29700c`. [December 7 branch note](DECEMBER_2026_CHECKPOINT.md)
