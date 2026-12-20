# M298 · result

**Task.** At a join with zero pairing on a known side: a uniform six-row high-mode estimate (as in
X186/E1b) for 34 and for B4.4b, or the place where it fails with a witness. Then the extension to
B4.4c, and a cost statement.

**Most important.**
1. **The six-row estimate with $W$ alone fails at zero pairing, at R.3.** Exactly
   ([rows_r.py](rows_r.py) C2, C5): $(P-p_u)W=I'R+m_WU+\mathcal E$, and row 1 on the kernel is
   $JI'(h+F_*R+\mathcal GW)$, with $R=A\,Xh/\lambda^3$ an independent state. A witness: a
   two-parameter family of approximate modes, for every pairing profile near zero and every
   $nA$. It satisfies all six rows and every transport except that of $R$ ([arc.md §2](arc.md)).
   So the eight states are indispensable, in agreement with M287's inbox test.
2. **With the eight states, a different estimate works and is uniform in $nA$** ([arc.md](arc.md)
   §§3–6, CLAIM). It has three steps. (HM1) Six rows and the slow pair $(W,R)$ on **one** good arc
   decide $h,R$ by observability. The common phase cancels, so $nA$ never occurs: no shear, no
   periodicity, no case split for flat, interval or accumulating zeros of $A$. (HM2) $h$ and $R$
   are transported scalars, so they are small around the whole meridian. (HM3) A pointwise six-row
   determinant on $(Y,s,W)$, equal to $\pm\det\mathcal F\cdot J^2I'\mathcal G$, with the node lemma.
   This covers B4.4b and B4.4c at every finite order, including $j=1$ with zeros of $J$. The second
   factor is needed at one point of one arc, not at every point.
3. **It does not pay for the formalization.** M287's route costs about 200–300 new Lean lines for
   B4.4b and 1,300–2,100 for B4.4c. This route needs new analysis in Lean (an ODE on an arc,
   observability, slaving) of comparable or larger size. Recommendation: **adapt 34's Lean route
   for B4.4b, and use M287's step list for B4.4c.** Keep this route as a fallback. It is also an
   explanation: zeros of $J$ are harmless, uniformity in $nA$ is structural, and the second factor
   is "$F_j$ is not Möbius in the clock".

## Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | With $w=Xh+AXs$ and $r=AXh$ as variables, the constraint and $Pw$ have no $1/A$ (C1). The $r$ column of $Pw$ is exactly $I'D$ (C2), so scaled R.3 reads $(P-p_u)W=I'R+m_WU$. $PU$ has no $w,r$ and $PR=-Amh$ exactly (C3). The constraint's $w$ column is $H$ and its $r$ column is $0$, at all orders in $D$ (C4) | exact (sympy over a free differential algebra, physical coefficients of rows.py); internally checked | [rows_r.py](rows_r.py), [rows_r.txt](rows_r.txt) |
| 2 | Row 1 has the $r$ coefficient $HI'$. On the leading kernel it equals $JI'(h+F_*R+\mathcal GW)$, and at $A=0$ the limit exists with $\mathcal G=T(H/J)/I'$ (C5, C6) | exact; internally checked | rows_r.py |
| 3 | $m_W$ has no $h$ entry and is $O(A)$ on $U$ (D1). The leading $6\times6$ determinant of rows $C_0$–$C_5$ on $(y,d,u,e,s,w)$ is $\pm\det\mathcal F\cdot J^2I'\mathcal G$, and on $(y,d,u,e,s,h)$ it is $\pm\det\mathcal F\cdot J^2I'$; $\det\mathcal F=\pm B_0q(L_f)q(L_fN_2)$ (D2, D3) | exact arithmetic at 6 random rational points (3 with $A=0$), an identity test of rational functions; internally checked | [check2.py](check2.py), [check2.txt](check2.txt) |
| 4 | **$H$-ideal lemma.** Every $(w,r)$ entry of every row $C_i$ is a $T$-differential expression in $H$: $c_w^{(i)}=(T+p_u)^iH$, $c_r^{(i+1)}=Tc_r^{(i)}+I'Dc_w^{(i)}$. At an isodynamic join of order $j$ the factor $\xi^j$ therefore scales out uniformly in $N$ | proof (three lines from 1), internally checked | [arc.md](arc.md) F7 |
| 5 | **Failure point and witness.** R.3 holds with $R$ in $\mathcal E$ only under Src, i.e. with shear. At zero pairing $R=i\,nA\,W-A^2X(s/\lambda^3)$ is an independent state. The family $\tilde h=h_0$, $\tilde W=(c_0-h_0\tau)/F_*$, $\tilde R=\dot{\tilde W}$ satisfies the six rows, R.1, the corrected R.3 and $Ph=0$ to relative order $\sup\lvert A\rvert+\Lambda^{-1}$ on every good arc with $F_*\ne0$, for every $nA$. The transport of $R$ excludes it unless $F_*$ is Möbius in $\tau$. Dropping $R$ instead (R.3 verbatim) would "prove" the estimate from a false input | algebra from 1–2; internally checked | [arc.md §2](arc.md) |
| 6 | **Arc estimate (HM1), Lemma 1.** Let $\Gamma_0$ be a join arc with $\lvert\beta\rvert,\lvert L_f\rvert\ge2c$. Then for $N\ge N_0$ and every level $\xi\le\epsilon_0$: $\lvert h\rvert\le CN^a\mathcal E$ and $\lvert W\rvert+\lvert R\rvert\le CN^a\xi^{-j}\mathcal E$ on $\Gamma(\xi)$, with constants independent of $\xi,n$ and of $nA$. The leading observability problem is the independence of $1,F_j',(KF_j)'$ in the clock $K$ ($K=\tau$ at zero pairing, $K\propto\int b^{-2}d\tau$ at nonzero pairing, which is M287's clock). Lemma M excludes Möbius $F_j$ on an arc by analyticity and periodicity | CLAIM: proof written by hand from 1–4, E1b Steps 2–5, 11–12 and analyticity along the join (31); not refereed | [arc.md §3](arc.md) |
| 7 | **HM2 and HM3.** The bounds on $h,R$ extend to the whole meridian (Lemma 2). Pointwise six rows on $(Y,s,W)$ with $h,R$ as sources and the node lemma (Lemma 3). This gives X155 continuation (11) for B4.4b and B4.4c ($j\ge1$, zeros of $J$ allowed), and for 34 outside two gaps (item 8) | CLAIM, by hand; not refereed | [arc.md §§4–6](arc.md) |
| 8 | **Gaps (34 only).** (a) $A'(t_0)=0$ with $b\rho^2$ constant on the joining meridian: $L_f\equiv0$ on the join, and moderate modes are not covered. It does not occur in 34's witness, where $b\rho^2\approx2\sqrt t\,(4\cos^2a+\sin^2a)^{1/2}$ near the circle, by hand. (b) $F_0\equiv C_0\ne0$ (X155's $j=1$ branch): the $O(\Lambda^{-1})$ part of $\sigma_R$ lies in no ideal of $\xi$. Neither occurs in B4.4b or B4.4c | analysis by hand | [arc.md §6](arc.md) |
| 8b | **Numerical test of Lemma 1** on model meridians: arbitrary smooth periodic specialisations of the free coefficients, the exact scaled generator and rows $C_0$–$C_5$ (recursion by FFT), slaving, the slow pair and $c_{\rm obs}$ on an arc. (Z): $c_{\rm obs}=0.5204$ for $N\ge10^3$ (leading model 0.5209). (I$_1$), zero pairing: $c_{\rm obs}(\sigma/\xi)=0.668,\ 0.686,\ 0.697$ for $\xi=0.1,\ 0.03,\ 0.01$, equal to the leading model. (I$_j$), $A=0.8$: $0.547,\ 0.532,\ 0.532$ (leading model $0.555,\ 0.534,\ 0.533$). **Uniform in $\xi$ after scaling, converged in $N$ from $N\approx10^3$; $c_{\rm obs}=0.68645$ at $nA\oint I'/2\pi=40,\ 40.25,\dots,201$, so no resonance.** $Ph$ row exactly 0. *Negative control:* with $F_1$ made Möbius in $\tau$ on the arc, $c_{\rm obs}$ drops to $0.0023$, against $0.29$ on the same arc for generic data, matching the leading model's $0.0023$ | numerical (float64, spectral grid 512; not exact) | [arc_numeric.py](arc_numeric.py), [arc_numeric.txt](arc_numeric.txt) |
| 8c | **Lemma 3's input at finite $N$:** $\sup_{\rm good}\lvert\det_{(Y,s,W)}/\det_{(Y,s,h)}-\mathcal G\rvert/\xi^j$ is about $3.7,\ 0.37,\ 0.037,\ 0.0037$ at $N=10^2,\dots,10^5$ in (Z), and the same within 1% for $\xi=0.03$ and $0.003$ in (I$_1$) and (I$_j$). So the convergence is $O(1/N)$, uniform in $\xi$ after scaling ($\sup\lvert\mathcal G\rvert/\xi^j\approx11$–14) | numerical (float64) | arc_numeric.txt |
| 9 | **B4.4c at $j\ge2$:** Lemmas 1–2 supply Src. Then E1b Steps 1–12 apply verbatim, with no shear case, because $H_5$ and $\mathcal G$ both scale like $\xi^j$ | CLAIM, by hand | [arc.md §6](arc.md), Remark |

## Answers to the brief

1. **Six-row estimate at zero pairing.** As posed ("six physical rows with $W$ as in E1b R.3"),
   it fails at R.3, and the witness is item 5. With $R$ kept as the eighth state, an estimate with
   polynomial loss in $N$, uniform in $nA$, exists on one arc (item 6) and extends to the meridian
   for $h,R$ (item 7). For $(Y,s,W)$ on the whole meridian the loss is $F^{-\delta J_0}$ through
   the node lemma: polynomial in $N$ only where $|J|\ge c$ on the whole join (item 9). It gives
   the high-mode step of B4.4b (item 7). The known side is not used: only flatness on
   $S_{t_0}$ enters, through X155's error calculus (1)–(2). So the route serves the two-sided 34
   as well as the one-sided form that 41 consumes.
2. **B4.4c (nonzero pairing, finite order).** Yes, for every $j\ge1$, including $j=1$ with zeros
   of $J$. The route needs **none** of $A(t_0)\ne0$, $|J|\ge c$ on the join, shear or simple
   turns. It needs analyticity along the join, M181 Lemma 2 ($F_j$ nonconstant), first-factor
   finite order, and the eight states (table in [arc.md §6](arc.md)).
3. **Cost** (heuristic; no Lean build; line counts from M287 [proof.md §4](../M287/proof.md) and
   `wc` of `ZeroJoinHigh*`).
   * *34* (`ZeroJoinHigh*`, 7,208 lines, built): the route would retire the pointwise slow factor
     (`Second` 72, `Slow` 157, `Wronskian` 63, `Layer` 162, `Ratio` 54, `Max` 73, part of
     `Reduction` 159; about 600–750 lines). It would add Lemma O with Duhamel, the slaving,
     the $H$-ideal lemma and a six-row node step: about 1,000–1,800 new lines. **No gain**, and 34
     is already built.
   * *B4.4b*: M287 needs about 200–300 new lines on 34's route. This route needs the same new
     analytic layer (≥1,000). **No gain.**
   * *B4.4c*: M287 needs 1,300–2,100. Here: the analytic layer shared with B4.4b plus the clock
     $K$ (300–600). For $j\ge2$ it can call E1b verbatim (item 9), and $j=1$ needs Lemma 3.
     Comparable at best. It also couples B4.4 to B4.5, which M280 wanted to keep apart.
   * *Shared with B4.5's E1:* the six-row inverse with its slow slots (E1b Steps 2–5, 11–12) and
     Grönwall/Duhamel on an interval (Steps 8–10). For B4.4c at $j\ge2$ all of E1b is shared
     (item 9). Lemma 3 is not shared: E1's $\mathcal G$ is flat at a flat frontier.
   * **Recommendation:** adapt 34's Lean route for B4.4b and use M287's Proposition A for B4.4c.
     Use this route only if those tests fail in the build and E1's abstract six-row lemma exists
     by then.

## What this says about the structure (graded heuristic unless marked)

* **The transported defect is seen by the six rows only through $h+F_*R+\mathcal GW$** (exact,
  item 2). $R=AXh$ carries the defect's transverse slope. When $nA=O(1)$ it is of the size of $W$,
  and no meridian equation ties it to $W$.
* **Uniformity in $nA$ is structural.** In scaled variables the coefficients contain $A$, never
  $nA$, and $nA$ enters only as a phase common to all states. Every argument that avoids
  periodicity in $m$ is automatically uniform in the pairing; shear and return multipliers
  appear only in routes that use periodicity (X186 §4, second case).
* **The second factor is an observability Wronskian.** X155 (21), M181 (A1) and M287's Schwarzian
  are the pointwise form of "the three functions $1,F_j',(KF_j)'$ are independent". The arc form
  needs it at one point. The node-lemma routes need its finite order everywhere, which analyticity
  also gives.
* **Fast and slow can be separated in space.** The fast block is handled pointwise (HM3), and only
  two transported scalars travel around the meridian (HM2). That is why zeros of $J$ (M287's gap
  $\Lambda^{-2/3}\ll d\ll\Lambda^{-1/2}$) never need to be crossed.

## What failed, and scope

* *Six rows with $W$ alone* (the brief's question as posed): fails at R.3 for every pairing profile
  that vanishes at $t_0$ and every $nA$ (item 5). This applies to the reduced system, not to the
  eight-state system.
* *Two-point elimination* (M280 B4.4 §6): needs three points, because of $R$ (independently found
  by M287).
* *The two gaps in 34* (item 8): open. 34 itself is proved and built, so they matter only for a
  proof of 34 by this route.
* *A run that was not done:* a numerical check of $b\rho^2$ on 34's witness. The inline
  `swarm/sw run -c` call was denied, and I did not retry it in another form. I replaced it by the
  leading-order formula by hand (item 8).

## Unfinished runs; cluster requests

None. All three scripts finished, with outputs committed (rows_r 100 s, check2 ~100 s, arc_numeric ~110 s).

## Ideas not pursued, and what to try next

* **A referee for Lemma 1** (about 1 h): re-derive the slaved slow system $\hat B$, $\sigma$ from
  E1b Steps 11–12 with $R$, and check the uniformity claims (F7 at all orders in $\Lambda^{-1}$).
  The riskiest step is the $O(\Lambda^{-1})$ correction of $\sigma_R$ in case (I$_j$). F7 says it
  is $O(\xi^j)$, because the $R$ column is in the $H$-ideal at every order of $D$.
* **Closing gap (b) of 34** (2–3 h): change variable $\alpha=h+C_0R$ and look for an ideal
  containing $\varrho-C_0(\text{$h$ column})$. Not needed for R25.
* **Numerical test on real reference data** (2–3 h): item 8b uses free coefficient functions,
  which is legitimate for the algebra but not a real equilibrium. Repeat it on joining jets of an
  actual isodynamic join (for example from M287's lemma1_check frames, or the shell of M186).
* If B4.5's E1 is formalized with an abstract six-row lemma, re-estimate item 3. The analytic
  layer of this route would then be partly free.
