# Positive-Sector Binomial Saddle Certificates and Möbius Second-Derivative Collapse

**Canonical theorem ledger remains 2/9.** The working D3 remainder remains **854,767** source orbits (`outputs/9dvl-d3-shared-plane-cut-20261129/FINAL_REMAINING.bin`, SHA-256 `12c358801d53af1dfeeb88e2636cccbfd996a45da0a45451bcaf27968a556987`).

## Summary of exact findings

Following `9dvl-d3-invariant-critical-audit-20261130` (which certified a strict real `(3+, 4-)` saddle for the `type51` invariant $\Phi_{63}$ and a strict complex critical point for the 2-term Plücker binomial Ceva ratio $\log R_{2267}$), the open question for the **98.55%** Plücker-binomial family was whether $\log|R|$ admits any strict **real** critical point on $Y = X \cap H_{f_1} \cap H_{f_2}$ — especially inside the sign-compatible positive sector $\{R = M_1/M_2 > 0\}$ — and whether its $7\times 7$ Riemannian Hessian always remains a balanced saddle.

This cycle settles real binomial submersion in the negative and establishes three exact rational Krawczyk + Gershgorin certificates (`verify_binomial_saddle_and_mobius.py`, zero third-party dependencies):

1. **Witness `B2` — Positive-Sector Real `(4+, 3-)` Saddle of `log|R_2267|` (`row 232,157 = (2267, 4617, 20770)`):**
   - Exact $PGL(4)\times(\mathbb{R}^*)^8$-invariant Ceva ratio $R_{2267} = \frac{[0246][0134][1235]}{[1246][0135][0234]} = \frac{f - d}{b(f - 1)}$.
   - Radius-$10^{-9}$ rational Krawczyk box contracts with ratio `7.843e-6 < 1` (`||I - Y·DF||_inf = 7.829e-6 < 1`), all `70/70` parent 4-brackets strictly nonzero (`min |raw bracket| = 0.10798`), and **$R_{2267} \in [2.635290126, 2.635290150] > 0$**.
   - **Consequence:** Universal real submersion fails even for 2-term Plücker binomials restricted to the positive sector $\{M_1/M_2 > 0\}$.
   - Exact congruence + interval Gershgorin (`min_gershgorin_margin = 0.10826 > 0`) certifies **`(4+, 3-)` saddle signature**, preserving local topological openness. On the `deg <= 1` labels `{5, 6, 7}` of `2267`, `V_5` has curvature `< 0` (`[-0.238346, -0.238345]`), `V_6` has curvature `> 0` (`[0.158744, 0.158744]`), and the 2-dimensional omitted-label tangent plane `V_7 = ker(grad_7 f_1) = ker(grad_7 f_2)` has exact elliptic signature `(2+, 0-)`.

2. **Witness `B1` — Real `(3+, 4-)` Saddle of `log|R_5563|` (`row 750,646 = (5563, 4843, 19456)`, `type50` binomial):**
   - Exact $PGL(4)\times(\mathbb{R}^*)^8$-invariant ratio $R_{5563} = \frac{[0267][0134][1235]}{[1267][0135][0234]} = \frac{fg - di}{b(f - i)}$.
   - Radius-$10^{-9}$ rational Krawczyk box contracts with ratio `1.027e-5 < 1`, `min |raw bracket| = 0.10901`, $R_{5563} \in [-0.312719661, -0.312719658]$, and exact **`(3+, 4-)` saddle signature** (`min_gershgorin_margin = 0.19741 > 0`).

3. **Witness `B3` — Real `(3+, 4-)` Saddle with 2D Hyperbolic `V_7` (`row 433,362 = (2267, 8066, 25495)`):**
   - Harvested in `HARVEST_SUMMARY.json` across 46 additional scanned rows (`2,500` Cauchy + `2,500` uniform starts each).
   - Radius-$10^{-9}$ rational Krawczyk box contracts with ratio `2.643e-5 < 1`, `min |raw bracket| = 0.01111`, $R_{2267} \in [-0.258473696, -0.258473693]$, and exact **`(3+, 4-)` saddle signature** (`min_gershgorin_margin = 0.26393 > 0`).
   - **Important structural finding on `V_7` (omitted-label fibers):** Because `2267` omits label `7`, KKT stationarity forces $\lambda_1 \nabla_7 f_1 + \lambda_2 \nabla_7 f_2 = 0$, so $V_7(x^*) = \ker(\nabla_7 f_1(x^*)) = \ker(\nabla_7 f_2(x^*))$ is **2-dimensional** (the two fiber quadrics $Q_1, Q_2$ in $\mathbb{RP}^3$ are tangent at $Y_7^*$). On `B3`, `V_5` and `V_6` are both negative, while exact interval certification proves $\operatorname{Hess}_Y(\Phi)|_{V_7(x^*)}$ has **exact hyperbolic `(1+, 1-)` signature** (`det2 in [-3.5065e-5, -3.5065e-5] < 0`), making `B3` a saddle on $V_7(x^*)$ alone (and resolving the artifact in `HARVEST_SUMMARY.json` where only `min_eig(V_7)` was logged).

4. **Exact Algebraic Möbius Second-Derivative Collapse:**
   - Verified exactly over $\mathbb{Q}$ for $R_{2267}$: along any straight projective line $Y_p(s) = Y_p + s W_p$ for any label $p$ with $\deg_{f_{\text{targ}}}(p) \le 1$ satisfying $d_{Y_p}(\log|R|)(W_p) = 0$, the ratio $R(Y_p(s))$ is identically constant in $s$, so $\frac{d^2}{ds^2} \log|R|(Y_p(s)) \equiv 0$. Hence on every single-point tangent subspace $V_p(x^*)$ with $\deg_{f_{\text{targ}}}(p) \le 1$, $\operatorname{Hess}_Y(\Phi)|_{V_p(x^*)}$ collapses purely to the pair's second fundamental form $-\lambda_1 \operatorname{Hess}_{Y_p}(f_1) - \lambda_2 \operatorname{Hess}_{Y_p}(f_2)$.

## Reproduction

Pure Python 3 standard library (`fractions.Fraction`, zero third-party packages):

```bash
python3 research/d3_binomial_saddle_20261130/verify_binomial_saddle_and_mobius.py
```

The verifier confirms the pinned SHA-256 of `FINAL_REMAINING.bin`, verifies symbolic and $GL(4,\mathbb{Q})\times(\mathbb{Q}^*)^8$ invariance of $R_{2267}$ and $R_{5563}$, checks exact Möbius constancy, certifies `B2`, `B1`, and `B3` (including `V_5, V_6, V_7` signatures), rejects `5/5` adversarial corruptions, and writes [BINOMIAL_SADDLE_REPLAY.json](BINOMIAL_SADDLE_REPLAY.json).
