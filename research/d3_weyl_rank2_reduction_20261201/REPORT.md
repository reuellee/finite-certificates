# Universal Weyl Rank-2 Pure-Pair Reduction for D3 (9DVL)

**Canonical theorem ledger remains 2/9.** The working D3 remainder remains **854,767** source orbits (`outputs/9dvl-d3-shared-plane-cut-20261129/FINAL_REMAINING.bin`, SHA-256 `12c358801d53af1dfeeb88e2636cccbfd996a45da0a45451bcaf27968a556987`).

## Executive Summary

Previous audits (`9dvl-d3-invariant-critical-audit-20261130`, `9dvl-d3-binomial-and-trace-20261130`) refuted universal submersion on 7D pair spaces $Y = X \cap H_{f_1} \cap H_{f_2}$ even for $PGL(4)\times(\mathbb{R}^*)^8$-invariant wall ratios $\Phi_f$, while observing that every strict real critical point ever found (`9/9` across binomial and `type51` families) has balanced $7\times 7$ Riemannian Hessian signature `(3+, 4-)` or `(4+, 3-)`.

This cycle proves an **exact algebraic reduction** that decouples global saddle openness of $\Phi_f|_Y$ from the third wall $f$ across **100% of all 26,740 primitive factors** (and hence 100% of the 854,767-row remainder):

1. **Exact Theorem 1 (Universal Canonical-Frame Rank-2 Hyperbolicity across all 6 $S_8$-orbits):**
   Partitioning all `26,740` primitive factors of `DIAG9_GRAPH_global_factor_census.npz` into their 6 $S_8$-orbits (`type36`: 840, `type38`: 280, `type48`: 420, `type49`: 10,080, `type50`: 10,080, `type51`: 5,040), in the canonical $S_8$-frame of every orbit representative (`132, 3006, 123, 142/2267, 5563, 63`), the Hessian of the $PGL(4)\times(\mathbb{R}^*)^8$-invariant ratio $\Phi_f$ restricted to $\ker(d\Phi_f)$ **factors identically over $\mathbb{Q}(a,\dots,i)$ as a symmetric product of two linear 1-forms**:
   $$\operatorname{Hess}(\Phi_f)\Big|_{\ker(d\Phi_f)} \equiv \alpha_f \otimes \beta_f + \beta_f \otimes \alpha_f.$$
   Consequently, at **every point of $X$**, $\operatorname{Hess}(\Phi_f)|_{\ker(d\Phi_f)}$ has $n_+ \le 1$ and $n_- \le 1$ (exact signature `(1+, 1-, 6 zero)` wherever $\alpha_f|_{\ker}, \beta_f|_{\ker}$ are linearly independent, and `(0, 0, 8)` if one vanishes).

2. **Exact Theorem 2 (Weyl Pure-Pair Reduction of D3):**
   At any critical point $x^* \in Y^7 = X \cap H_{f_1} \cap H_{f_2}$ of $\Phi_f|_Y$ where $Y$ is smooth, $T_{x^*} Y^7 \subset \ker(d\Phi_f)$. By Cauchy interlacing, $H_{\Phi, 7} = \operatorname{Hess}(\Phi_f)|_{T_{x^*} Y^7}$ satisfies $n_+(H_{\Phi, 7}) \le 1$ and $n_-(H_{\Phi, 7}) \le 1$, hence $\lambda_2(H_{\Phi, 7}) \ge 0 \ge \lambda_6(H_{\Phi, 7})$. Decomposing $\operatorname{Hess}_Y(\Phi_f)(x^*) = II_Y(-\lambda_1, -\lambda_2) + H_{\Phi, 7}$ in the canonical chart of $f$, Weyl's eigenvalue inequality gives:
   $$\lambda_1\big(\operatorname{Hess}_Y(\Phi_f)(x^*)\big) \le \lambda_2\big(II_Y(-\lambda_1, -\lambda_2)\big), \qquad \lambda_7\big(\operatorname{Hess}_Y(\Phi_f)(x^*)\big) \ge \lambda_6\big(II_Y(-\lambda_1, -\lambda_2)\big),$$
   where $II_Y(a, b) = (a \operatorname{Hess}(f_1) + b \operatorname{Hess}(f_2))|_{T_x Y^7}$ is the **pure pair second fundamental form**, completely independent of the third wall $f$.
   - **Implication:** Proving two pure-pair properties over the finite 9,476-pair-orbit space — (i) **Pair Smoothness** ($\Sigma_Y \cap X = \emptyset$) and (ii) **Pure-Pair Curvature Balance** ($\lambda_2(II_Y(a, b)) < 0 < \lambda_6(II_Y(a, b))$ for $a b \neq 0$) — guarantees $\lambda_1 < 0 < \lambda_7$ at every critical point, establishing global topological openness of $\Phi_f$ on $Y$ and (via `ABSTRACT_ROUTE.md` + accepted Theorem **P**) closing **D3 (3/9)** for all 854,767 remaining triples simultaneously.

3. **Exact Theorem 3 (Single-Wall Fixed-4-Plane Affine Flats):**
   For every primitive factor $f$ in standard coordinates, fixing the 4 concurrent planes of $f$ through $Q_f$ and sliding $p_5, p_6, p_7$ within their incident planes produces an exact affine flat $A_f(x) \subset H_f \subset \mathbb{R}^9$ of dimension $m = 9 - (d_5 + d_6 + d_7)$ on which $f(x + t u) \equiv 0$ identically (verified over $\mathbb{Q}$ on all 6 canonical representatives). Hence $\operatorname{Hess}(f)|_{A_f} \equiv 0$, and Sylvester's Law of Inertia immediately forces $n_+(\operatorname{Hess}(f)|_{T_x H_f}) \le 8 - m$ and $n_-(\operatorname{Hess}(f)|_{T_x H_f}) \le 8 - m$, explaining the previously observed balanced single-wall signatures `(1+,1-,6z)`, `(2+,2-,4z)`, and `(4+,4-,0z)`.

---

## Symbolic Rank-2 Factorizations Verified over $\mathbb{Z}[a,\dots,i]$

All 36 upper-triangular entries of $B_8^T \operatorname{Hess}(\Phi_f) B_8 \equiv (B_8^T \alpha_f)(B_8^T \beta_f)^T + (B_8^T \beta_f)(B_8^T \alpha_f)^T$ were verified identically as cleared integer polynomial identities (zero floating point) in `verify_weyl_rank2_reduction.py`:

| Orbit | Catalog Count | Canonical Rep | Invariant $\Phi_f$ | Exact $\operatorname{Hess}(\Phi_f)|_{\ker(d\Phi_f)} = 2\,\alpha_f \cdot \beta_f$ |
| --- | ---: | --- | --- | --- |
| `type36` | 840 | `fid = 132` | $\log\left\|\frac{h - i}{h(1 - f)}\right\|$ | $\alpha = \frac{dh}{h},\; \beta = \frac{h\,di - i\,dh}{h(h - i)}$ |
| `type38` | 280 | `fid = 3006` | $\log\left\|\frac{(d-e)(i-h)+(f-e)(h-g)}{(d-a)(i-h)}\right\|$ | $\alpha = \frac{ds}{w},\; \beta = (df-de) - (f-e)\frac{di-dh}{i-h}$, $s=\frac{h-g}{i-h}$ |
| `type48` | 420 | `fid = 123` | $\log\left\|\frac{i(h - 1)}{h(i - g)}\right\|$ | $\alpha = -\frac{dh}{h(h-1)},\; \beta = \frac{dh}{h} - \frac{di}{i}$ |
| `type49` | 10,080 | `fid = 142` (`2267`) | $\log\left\|\frac{e(i - g)}{i(e - 1)}\right\|$ ($\log\left\|\frac{f-d}{b(f-1)}\right\|$) | $\alpha = \frac{de}{e(e-1)},\; \beta = \frac{de}{e} - \frac{di}{i}$ ($\alpha = \frac{df}{f-1},\; \beta = \frac{dd}{f-d} + \frac{(1-d)df}{(f-1)(f-d)}$) |
| `type50` | 10,080 | `fid = 5563` | $\log\left\|\frac{fg - di}{b(f - i)}\right\|$ | $\alpha = \frac{f\,di - i\,df}{w(f-i)^2},\; \beta = (dg-dd) - (g-d)\frac{df-di}{f-i}$ |
| `type51` | 5,040 | `fid = 63` | $\frac{(b-1)(i-1) - (d-1)(h-1)}{(d-1)(h-b)} = \frac{b-1}{h-b}\frac{i-d}{d-1} - 1$ | $\alpha = -\frac{i-d}{d-1}\frac{(h-1)db - (b-1)dh}{(h-b)^2},\; \beta = \frac{db}{b-1} - \frac{dd}{d-1}$ |

---

## Adversarial Audits & Refuted Shortcuts (Bounded Discovery Evidence)

1. **Pair Smoothness ($\Sigma_Y \cap X = \emptyset$):** `40,000` vectorized Levenberg–Marquardt starts across `50` diverse active pairs (canonical hard pairs, shared-plane pairs, pure `type51` pairs, random pairs) yielded **`0 / 50`** strict interior singular points.
2. **Pure-Pair Curvature Balance ($\lambda_2(II_Y(a, b)) \le 0 \le \lambda_6(II_Y(a, b))$):** Across **`45` diverse active pairs** (`15` canonical/random + `15` maximum-rank `d567=(6,6)` pairs + `15` shared-plane pairs; `~160,000` pencil evaluations) plus **`4` adversarial coordinate hill-climbs**, **`0` violations** occurred (`max(ev_2, -ev_6) <= 0` everywhere, hitting `0` only at pure single-wall points `a = 0` or `b = 0` where a single factor has rank 2).
3. **Full Critical-Point & `deg <= 1` Audit:** Three additional strict real critical points harvested (`(5563, 4659, 11156)` target `4659` `BIN` `(3+,4-)`, `(18606, 55, 8263)` target `18606` `TRI` `(4+,3-)`, and `(18606, 55, 8263)` target `8263` `TRI` `(3+,4-)`), bringing the tally to **`9/9` balanced `(3+,4-)/(4+,3-)` saddles** and **`9/9` `all8_split = True`**. Target `8263` on `(18606, 55, 8263)` genuinely falsified `deg <= 1`-only sign splitting (`labels {1,2,3,5}` all negative, while `deg == 2` label `0` is positive).
4. **Refutation of 2D Fixed-Plane Tori $L_p \times L_q \subset Y$:** Although an exhaustive scan over all `854,767` rows proves **100.00%** (`{2: 609987, 3: 239494, 4: 5286}`) admit a pair with fixed-plane flat dimension $k_{12} = \sum_p \max(0, 3 - d_1(p) - d_2(p)) \ge 2$, a vectorized 2D Newton audit found strict 2D local extrema on $L_p \times L_q$ for **`30 / 34`** tested pairs (`135` extrema vs `526` saddles).

---

## Reproduction

Pure Python 3 standard library (`fractions.Fraction`, zero third-party packages):

```bash
python3 research/d3_weyl_rank2_reduction_20261201/verify_weyl_rank2_reduction.py
```

The verifier confirms the exact 6-orbit partition of all 26,740 catalog factors, verifies $GL(4,\mathbb{Q})\times(\mathbb{Q}^*)^8$ invariance and all `7 × 36 = 252` exact symbolic polynomial identities for Rank-2 Hyperbolicity, verifies all 6 exact single-wall affine flats over $\mathbb{Q}$, reproduces the exhaustive 854,767-row `k_12` census against the pinned SHA-256 of `FINAL_REMAINING.bin`, rejects `4/4` adversarial corruptions, and writes [WEYL_RANK2_REPLAY.json](WEYL_RANK2_REPLAY.json).
