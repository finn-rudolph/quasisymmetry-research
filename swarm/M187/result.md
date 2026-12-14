# M187 result

**Main result (CLAIM, internally checked; proof in `analytic.md`).** For all sufficiently large $m$, the following
fields are real analytic in Cartesian $x$ on an open neighbourhood of the closed solid torus, magnetic axis included:
- the force-free field $B$ of the X144 first construction [a808ac75], QH $(1,2m)$, $\iota=m$ (Theorem 1);
- the field of the $(4,5m)$ phase construction [987793c5] (Theorem 2);
- $B$ and $p$ of the X148 QA $(1,0)$ and QH $(1,2m)$ examples [d4dd018b] (Theorem 3, less checked).

No genuine obstruction was found.

## Results and evidence

| item | statement | evidence | files |
|---|---|---|---|
| Theorem 1 | X144 $B$ analytic on a neighbourhood of the closed tube, for $m\ge m_0$ with $\nu\le\nu_1$ from (4.2) | CLAIM, internally checked | `analytic.md` §§1–7.1 |
| Theorem 2 | same for the phase construction | CLAIM; the proof is Theorem 1's with the gauge $d=ud_1$ | `analytic.md` §7.2 |
| Theorem 3 | X148 QA/QH: $B$ and $p$ analytic | CLAIM, less checked: the $T$-count is derived from the variation identity (7), not from X148 (8),(9) term by term | `analytic.md` §7.3 |
| identity (2.1) | $b_i=A(X_t)\cdot X_i$ with one covector $A$, so $\operatorname{curl}_yb$ has no second label derivative and is linear in $\nabla X_t$ | exact sympy, generic $X$ | `curl_check.py`/`.txt` (ALL PASS) |
| Lemma 5.1(ii),(iii), orders | for the remainders $\mathfrak r_\alpha$ and $\operatorname{curl}\mathfrak r_\alpha$: no label order $k+1$; only $(k,0)$ and $(k,1)$ at order $k$; linear in the top order | exact for $\lvert\alpha\rvert\le2$; for $\lvert\alpha\rvert=3$ exact polynomial arithmetic at two random rational lower jets; proved at all orders in §5 | `curl_check.txt`, `curl_check3.py`/`.txt` (ALL PASS) |
| curl commutes with linearization | $\operatorname{curl}(b'[\delta X])=(\operatorname{curl}b)'[\delta X]$ | exact sympy | `curl_check3.txt` (c) |
| brief item 2 | analyticity at the selected leaf (collar), X144 and X148 | confirmed by reading `collar.md` §2 and `pressure-collar.md` §3 | `analytic.md` §8 |

## Structure of the proof

1. **Lemma 1.1.** An analytic immersion with a nonzero Jacobian gives analytic $B$, and in X148 analytic $p=p(S)$.
2. **Lemma 1.2: relabeling.** X144's gauge (4) contains the smooth, non-analytic cutoff $\zeta$. Replace $X$ by
   $X\circ(G^{-1}\times\mathrm{id})$ with $G(y)=y+\zeta y\,d(\arg y)$.
   - The new gauge is $\Pi[R(-t)\tilde U]=y$, $\Pi\tilde Z=0$, and it is analytic.
   - No time shift is needed, since $\Pi Z=0$ already holds.
   - The field, the bulk equations, the $t$-strip holomorphy and the closeness are unchanged.
   - X148's gauge is already analytic.
3. **Structural identity (2.1).** $\operatorname{curl}_y b=\sum_l a_l(\Psi)\,T\partial_lX$. This makes the bulk system
   first-order elliptic in the labels once the curl row is divided by $T$ (the div–curl form (2.3)). The mean sector,
   which is the characteristic $n=0$ set, is algebraic through the gauge rows (2.4).
4. **Linear estimate (Lemma 4.1).** An $L^2(D;\mathfrak B_w)$ div–curl estimate with constant one (Plancherel). The
   perturbation $\mathcal K$ is absorbed if $\sqrt2\|\mathcal K\|<1$:
   - X144: $\|\mathcal K\|=O(\nu)$.
   - X148: $\|\mathcal K\|\le9/20+C\rho$, which is X148's own interior absorption.
5. **Nested-domain induction (Prop. 6.1).**
   - Disks and $t$-strips shrink together, and $T$ costs a strip loss in the same way a label derivative costs the
     cutoff.
   - The normalization lags the order by $s=5$. The product sums (Lemma 6.2) are written out in full.
   - **Lower-side rule (Lemma 5.1(iii)).** Because $\operatorname{curl}b$ is linear in $\nabla X_t$, the time
     derivative created by the curl can always be moved, by $T^{-1}Q[cTw]=Q[cw]-T^{-1}Q[(Tc)w]$, onto a factor of at
     most half the order. Without this, factorial growth fails.
   - The result is joint analyticity in $(y,t)$ on the open disk, including the core. It is a-posteriori: it uses
     neither QS nor the boundary rows.
6. **Why the collar argument alone fails.** The radial Cauchy–Kovalevskaya argument (collar-style) cannot reach the
   axis: uniform log-polar strips plus smoothness at $0$ do not imply analyticity (counterexample
   $e^{-1/\lvert y\rvert^2}$). The label ellipticity is what is needed.

**Structural remark.** The closed-line constraint ($\iota\equiv m$, all lines of $V$ closed) removes the free function
$\lambda(\psi)$ of force-free fields. In axisymmetric Grad–Shafranov, a smooth non-analytic profile gives non-analytic
fields. Here $\lambda=me^{-\mu}\operatorname{curl}_yb$ is fixed by an elliptic system. The heuristic corollary (§9),
that every smooth closed-line force-free field near the seed is analytic in the interior, is **not proved**.

## Not claimed

- Analyticity of X144's own labels $y$, of $\psi$, or of the Boozer angles off the leaf.
- Analyticity in, or uniformity of the radius in, $m,\sigma,\kappa,u$ and the other parameters.
- Any bound on the radius of analyticity.

## Failures and gaps, with exact scope

1. **Lemma 6.2 (product sums).** Now written out in full: unified weights, with sums over set partitions. The
   constants are tracked symbolically and nothing is computed numerically. It is the longest hand estimate and the
   most likely place for a slip. It uses only standard facts: a Fubini-number bound, scaled Sobolev for Hilbert-valued
   functions, and the holomorphic functional calculus in $\mathfrak B_w$.
2. **Theorem 3.**
   - The count of $T$ in the linear rows and the mean-gradient structure are derived from (7) and the
     pressure-variation formulas.
   - The $O(u)$ size of the mean-gradient coefficients rests on two statements quoted from `pressure-inverse.md` §4.
3. **Corrected during the lane.** An earlier, unsynced draft of Lemma 5.1(iii) moved $T$ only off order-$k$ factors.
   That is insufficient: a term with weight $\binom k2$ and $T$ on an order-$(k-1)$ factor already breaks factorial
   growth. The present lower-side rule fixes this. The induction was re-normalized with the lag $s=5$.

## Unfinished runs

None. Both checks ran in seconds under `swarm/sw run` with 1 GB.

## Ideas, not pursued

- Have Lemma 6.2 refereed independently, or replace §6 with a Banach-scale majorant proof that has no Sobolev step.
- Recompute X148's (8),(9) term by term to confirm the $T$-count and the $O(u)$ mean-gradient coefficients.
- The heuristic corollary: every smooth closed-line force-free field near the rapidly rotating seed is interior
  analytic. This would combine Prop. 6.1 with [6102a54e] for the strip in time. The open point is uniformity in the
  labels.
- A brief remark asked for a reparametrization equivalence. Only the "if" direction (Lemma 1.1) is used and proved.

## Files

- `analytic.md`: the proof.
- `curl_check.py`, `curl_check.txt`: exact identity checks for $\lvert\alpha\rvert\le2$.
- `curl_check3.py`, `curl_check3.txt`: the $\lvert\alpha\rvert=3$ checks and the commutation check (c).
- `NOTES.md`: working notes.
