# D3 checkpoint, December 7, 2026

The theorem score remains 2/9 and D3 is open. The working remainder is 854,335 source orbits; the canonical ledger separately records 1,162,302. The current ordered remainder is included and has SHA-256 `4e5b8e3837c5d5c9ac62f7a2c137ebc74c533536ae10137a38e3b398cceb241e`.

The [new experiment](outputs/9dvl-d3-two-parameter-extrema-20261207/REPORT.md) proves generic smoothness of one two-parameter family of direction cubics from a strict exact smooth fiber. Its exceptional locus is unresolved; no whole source is closed by this experiment. The December 6 extremum lemma remains independently unrefereed.

Run from this repository root with Python 3.11 and SymPy:

```
py -3.11 -B -u outputs/9dvl-d3-two-parameter-extrema-20261207/generic.py
```

This branch includes the compact replay and selected reports, not every file referenced by the full workspace handoff. The [December workspace archive](https://drive.google.com/file/d/1E_uwZj6YXcMVg_iLbvRbIXGZy9DEb9gW/view?usp=drivesdk) contains the December 2–7 experiment directories, current factor catalog and workspace handoff. SHA-256: `b3ef94bef9c94dce0701beecfd27ddd461d2c251bc31105d60a035a76060a828`. Some older workspace dependencies remain outside this archive; the December 7 replay itself is self-contained apart from SymPy.
