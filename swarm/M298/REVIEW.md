# M298 referee report · 20 December 2026

I reviewed the lane at `f130edc`. HEAD is `ef0a68d` and nothing in `swarm/M298/` has changed since. I read the
[BRIEF](BRIEF.md), [BRIEF_NOTES](BRIEF_NOTES.md), [INBOX](INBOX.md), [NOTES](NOTES.md), [result](result.md),
[arc.md](arc.md) and all three scripts with their outputs. For context I also read M280
[E1b](../M280/proofs/B4.5_E1b.md), X186 [rotation.md](../X186/rotation.md), X155
[continuation.md](../X155/continuation.md) and M287's [inbox_test](../M287/inbox_test.md),
[proof.md §5](../M287/proof.md) and [REVIEW](../M287/REVIEW.md). From 34 I read
`ZeroJoinHighSlow.lean` (`next`, `Evolution`) and `ZeroJoinHighSystem.lean` (`block`).

## Important

1. **The orchestrator's question: does the witness of "Most important" item 1 show that the eight states are
   indispensable? No, not in the generality stated. It shows a restricted statement, and that statement is
   ACCEPTED.**

   *The part that holds.* The transports of $U=(y,d,u,e,s,h)$ contain no $w$ or $r$. The constraint's $W$
   column is $H$ and its $R$ column is $0$. $R$ enters only $PW$. All three hold exactly, at all orders. So on
   every meridian arc where $H\ne0$, any solution of the closed $U$ system extends to an exact solution of
   everything except the transport of $r$: define $W$ by the constraint and $R$ by R.3. Two consequences
   follow:
   * (a) E1b's input $r_h\in\mathcal E$ (R.3) has no substitute at zero pairing without shear, so E1b cannot
     be run there.
   * (b) No argument confined to arcs with $H\ne0$ can do without the transport of $r$.

   *The part that does not hold.*
   * The witness is singular at the zeros of $H$, and every meridian has such zeros. There
     $H=\rho\,T|B_*|^2/(2b^2)$ is a positive multiple of the derivative of a periodic function. At a zero of
     $H$ the constraint is a condition on $U$ alone, without $W$ or $R$. At leading order these conditions kill
     the slow sector of the seven-state system on any arc through two zeros (§1).
   * On the closed meridian a seven-state argument (periodicity plus the zeros of $H$) is not excluded. Its
     open part is the oscillatory fast resonances.
   * On levels where $A=0$, $r=A\,Xh\equiv0$, so E1b's R.3 holds there verbatim. This contradicts the stated
     scope "every pairing profile … intervals of zeros of $A$".

   *What this changes.* The recommendation does not depend on the stronger claim. It rests on cost, and the
   lane's own replacement route also uses the eight states. So **B4.4b on 34's Lean route (M287 §5) and B4.4c
   on M287's step list stand.** Nothing here touches X318 or M303–M308.
2. **The cost comparison needs M287's scope.** The figures of 200–300 lines (B4.4b) and 1,300–2,100 lines
   (B4.4c) cover only the high-mode tests and Proposition A. They exclude the fixed modes and A4
   ([M287 REVIEW, Important 3](../M287/REVIEW.md)). The comparison with this route is like for like, so the
   conclusion holds, but [result.md](result.md) l. 22 and l. 66–68 should say so.
3. **The arc route (arc.md §§3–6) is sound in outline as a fallback.** Lemmas M and O and the $H$-ideal lemma
   F7 are ACCEPTED. Lemma 1 and the assembly are accepted in outline for B4.4b and B4.4c. For 34 the route is a
   CLAIM with the lane's two gaps. It is not on the critical path.

## Verdicts

| # | Result (with hypotheses) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| 1 | F1–F4: with $w,r$ as variables, the constraint and $Pw$ have no $1/A$. The $r$ column of $Pw$ is exactly $I'D$, so scaled $(P-p_u)W=I'R+m_WU+\dots$. $PU$ has no $w,r$ at any order, and $PR=-Am\,h_{\rm sc}$. The constraint's $w$ column is $H$ and its $r$ column is $0$ at all orders | **ACCEPTED** | [rows_r.py](rows_r.py) reproduced. **Second derivation** from X155's system as written in 34's Lean: `block` (`ZeroJoinHighSystem.lean:60`) and `Evolution` (`ZeroJoinHighSlow.lean:92`) give $Pw=(b/\Delta)s+p_uw+I\,r$ and $Pr=-Am\,h$ ($h$ is 34's `u`) | — |
| 2 | F5: row 1 has $r$ coefficient $HI'$. On the leading kernel it equals $JI'(h+F_*R+\mathcal GW)$, and the limit at $A=0$ exists with $\mathcal G=T(H/J)/I'$ | **ACCEPTED** | rows_r C5–C6 reproduced. Second derivation by hand: 34's `next` on `initial J H` $=\langle J,H,0,0\rangle$ gives $\Delta\,(TJ+(Ja+Hb)/\Delta,\ TH+p_uH,\ JI,\ HI)$. With M287's exact C5b, $Ja+Hb=\Delta(Jp_u-AmH)$, the $w$ coefficient on $s=-F_*w$ is $J(TF_*+AmF_*^2)=JI\mathcal G$ | — |
| 3 | D1: $m_W$ has no $h$ entry and is $O(A)$ on $U$. D2/D3: the leading $6\times6$ determinants are $\pm\det\mathcal F\,J^2I'\mathcal G$ on $(Y,s,w)$ and $\pm\det\mathcal F\,J^2I'$ on $(Y,s,h)$ | D1 **ACCEPTED** (symbolic). D2/D3 **ACCEPTED**: they are E1b Steps 4–5 and 11, which hold for every $A$ ($\Delta\ge(1+\eta)\beta^2$) | [check2.py](check2.py) reproduced. D2/D3 by themselves are exact arithmetic at 6 random rational points | — |
| 4 | F7, the $H$-ideal lemma: $c_w^{(i)}=(T+p_u)^iH$ and $c_r^{(i+1)}=Tc_r^{(i)}+I'Dc_w^{(i)}$. Scaled, every $(W,R)$ entry is a $T$-differential expression in $H$, bounded uniformly in $N$ | **ACCEPTED** | Proof checked. $c_w$ has no $D$ and $c_r$ has $D$-degree 1, so after scaling the factors are $\lambda^{5-d_i}$. This is the same recursion as 34's `next`: `w := d·T q.w + q.w·t`, `r := d·T q.r + q.w·i` | — |
| 5 | Failure point and witness (item 5; arc.md §2) | **ACCEPTED in the restricted form** of Important 1 (a)–(b), on levels with $A\ne0$ and arcs where $H\ne0$. **"The eight states are indispensable" is not shown** (§1) | §1 below; [review/slow_s.py](review/slow_s.py) | a global (closed-meridian) analysis of the system without the transport of $r$ |
| 6 | Lemma 1 (HM1): on an arc $\Gamma_0$ with $\lvert\beta\rvert,\lvert L_f\rvert\ge2c$, for $N\ge N_0$ and $\xi\le\epsilon_0$, $\lvert h\rvert\le CN^a\mathcal E$ and $\lvert W\rvert+\lvert R\rvert\le CN^a\xi^{-j}\mathcal E$. The constants do not depend on $\xi$, $n$ or $nA$ | **accepted in outline** in cases (I$_1$), (I$_j$), and in (Z) under the arc hypothesis | Lemma O and Lemma M **ACCEPTED** (proofs checked). Both leading models re-derived (§2). Uniformity in $nA$ checked structurally | the slaving with $R$ and the scaled error bookkeeping written out (E1b Steps 11–12 with the $R$ column); a test on real joining jets |
| 7 | Lemma 2 (HM2), Lemma 3 (HM3), Theorem: X155 continuation (11) for B4.4b and B4.4c | Lemma 2 **ACCEPTED** given Lemma 1. Lemma 3 and the Theorem **accepted in outline** for (I$_1$), (I$_j$). (Z): **CLAIM** (gaps of item 8) | §2 | the node step at levels $\xi'<F^\delta$ written out |
| 8 | Gaps for 34: (a) $A'(t_0)=0$ with $b\rho^2$ constant on the join; (b) $F_0\equiv C_0\ne0$ | **CLAIM** (analysis by hand; plausible) | arc.md §6. Note that $\widehat S=-T\log(b\rho^2)$ at $A=0$, which explains (a) | — (34 is built) |
| 8b | Numerical test of Lemma 1 on model meridians | **numerical** (float64), reproduced. The resonance scan is a consistency check, not evidence (Errors 5) | [arc_numeric.txt](arc_numeric.txt) | real reference data |
| 8c | Numerical input of Lemma 3: determinant ratio $\to\mathcal G$ at $O(1/N)$, uniformly in $\xi$ after scaling | **numerical**, reproduced | arc_numeric.txt | — |
| 9 | B4.4c at $j\ge2$ = Lemmas 1–2 + E1b verbatim | **CLAIM** (not checked by me beyond the scaling remark) | arc.md §6 Remark | a check of E1b Step 10 with Src from Lemmas 1–2 at $\xi\ge F^\delta$ |
| 10 | Cost and recommendation | **heuristic**. The conclusion (no gain) is right; the scope needs correcting (Important 2) | `wc` of the seven `ZeroJoinHigh*` files: 72, 157, 63, 162, 54, 73, 159; total 7,208 in 63 files | — |
| R | (mine) At zero pairing, on the slow manifold of the closed $U$ system, $d\tilde s/d\tau=\tilde h+O(A)$. At a zero of $H$ the scaled constraint is $Js+\Lambda^{-1}C_-U=\mathcal E$, with no $W$ or $R$ | **exact** (sympy, on the lane's rows) | [review/slow_s.py](review/slow_s.py), [output](review/slow_s.txt): S1–S3 | — |

**Reproduction.** I ran copies on cores 6–7 (`SW_CORES=6-7 swarm/sw run M298 swarm/M298/review/copy/<file>`):

| Script | Time | Result |
|---|---|---|
| check2.py (re-runs rows_r.py) | 2 min 15 s | output identical to rows_r.txt + check2.txt up to timings |
| arc_numeric.py | 1 min 55 s | output identical to arc_numeric.txt up to timings |
| [review/slow_s.py](review/slow_s.py) (mine) | about 1 min 45 s | all checks pass |

Every file the lane cites as evidence is in git, and so is every relative link in arc.md and result.md.

## 1. The witness, in detail

**Exact form.** Facts F2–F4 hold at all orders:
* the $U$ transports are closed in $U$;
* the scaled constraint is $Js+HW+\Lambda^{-1}C_-U=\mathcal E$, with $C_-U$ free of $W$ and $R$ (my S3);
* $R$ enters only $(P-p_u)W=I'R+m_WU+\Lambda^{-1}m_W^-U+\mathcal E$.

Let $U$ be any solution of the closed $U$ system on an arc where $H\ne0$. Put $W:=-(Js+\Lambda^{-1}C_-U)/H$
and $R:=((P-p_u)W-m_WU-\Lambda^{-1}m_W^-U)/I'$. Then the constraint, row $C_1=P C_0$ (since $C_0$ has no $R$
column), the six $U$ transports including $Ph=0$, and the $W$ transport all hold exactly. The family has
dimension six, slow and fast modes together. The lane's two-parameter family is its slow part. At zero pairing,
my S2 gives $\tilde s=s_0+h_0\tau+O(A)$, and the constraint gives $\tilde W=-\tilde s/F_*$, which is the lane's
$\tilde W=(c_0-h_0\tau)/F_*$.

The only equation this family can violate is the transport of $r$. Rows $C_2$–$C_5$ are built with that
transport, because the $R$ column of $C_1$ is $HI'$. In scaled form
$$\tfrac{d}{d\tau}(C_1x)-C_2x=\lambda^{-1}HI'\cdot(\text{defect of }R\text{'s transport}).$$
Hence the lane's version (all six rows hold, $R$'s transport fails) can only hold at leading order in
$\Lambda^{-1}$. An exact solution of $C_0$–$C_2$ and the other seven transports satisfies $R$'s transport
wherever $H\ne0$. The exact form above replaces it, and it proves Important 1 (a)–(b): on such an arc, the
equations other than $R$'s transport impose nothing on $U$ beyond its own closed transport.

**Why this does not give "indispensable" in general.**
* *Zeros of $H$.* On every meridian of every level, $H=\rho(g-\eta t)=\rho\,T|B_*|^2/(2b^2)$ (identity checked:
  $|B_*|^2=b^2+A^2/\rho^2$, $TA=0$). Since $\oint T|B_*|^2\,dl=0$, $H$ changes sign unless it vanishes
  identically. At an isodynamic join of order $j$, $H_j=(\rho/2b^2)\,f_j'$ with $f_j$ the first coefficient of
  $|B_*|^2$ in $\xi$ that is not constant on the join, so the same holds for $H_j$. At a zero $\tau_1$ of $H$
  the witness is singular, and the constraint becomes $Js+\Lambda^{-1}C_-U=\mathcal E$: a condition on $U$
  alone. On an arc through two zeros where $J\ne0$, the slow sector $\tilde s=s_0+h_0\tau$ must vanish at both
  zeros, so $s_0=h_0=0$ at leading order. Then $U=0$, and $W=-\tilde s/F_*$ vanishes too. So the seven-state
  system decides the slow sector at leading order without the transport of $r$, and without any Möbius
  condition.
* *The closed meridian.* Without $R$'s transport, the global problem becomes: periodic solutions of the closed
  $U$ system, with multiplier $e^{in\vartheta_L}$, subject to one linear condition at each zero of $H$.
  * Away from resonances of the monodromy this has only the zero solution.
  * Near slow resonances ($nA\oint I'/2\pi$ near an integer, exactly the regime without shear), the zeros of
    $H$ kill the slow modes with $O(1)$ constants.
  * Not analysed: the two oscillatory fast modes (scaled exponents $\pm i\Lambda\lvert\nu\rvert$,
    $\nu^4=\beta JB_0<0$) at resonant $N$, where the conditions at the zeros of $H$ have $O(\Lambda^{-1})$
    coefficients that may degenerate. Also not analysed: zeros of $J$, where the fast block has no dichotomy.

  This is a return-multiplier argument of the kind the eight-state pointwise route avoids. It is not excluded,
  and it is not shown.
* *Levels with $A=0$.* There $r=A\,Xh$ vanishes identically, so $R\equiv0$ and E1b's R.3 holds verbatim. At
  such a level $\tilde W'=O(\Lambda^{-1})$ (since $m_W=O(A)$ and $p_u=O(A^2)$; exactly $0$ on an interval with $A\equiv0$), $\tilde h$ is constant and $h+\mathcal GW=O(\Lambda^{-1})$.
  So the seven-state reduction decides whenever $\mathcal G$ is nonconstant there. On a slab with $A\equiv0$
  there is no witness at all.
* *Shear.* At a zero of $A$ of finite order, E1b's Src can come from shear, through dense irrational returns
  ([X155 REVIEW §8](../X155/REVIEW.md#8-pilot), with an inverse-distance loss). The witness works level by
  level, so it does not refute a six-row route with Src supplied globally. It is relevant where no shear is
  available: flat zeros and accumulating zeros.

**Decision.** The witness shows what the lane needed for its choice. E1b cannot be run at zero pairing, and any
argument on arcs avoiding the zeros of $H$ (Lemma 1 and E1b's (11) with Step 10) must carry $r$ and its
transport. "The eight states are indispensable" is not shown. What the eight states really buy is a pointwise
argument that is free of resonances and tolerates zeros of $J$ (X155 (10), Lemma 3). A seven-state argument on
the closed meridian would have to handle the fast resonances.

## 2. What I checked in the arc route

* **Lemma O.** (i) $c_{\rm obs}$ is 1-Lipschitz in $\phi$ for the sup norm, and $\phi$ is continuous in
  $(\sigma,\hat B)$ by Grönwall. (ii) Duhamel gives $\lvert\phi(\tau)x(\tau_1)-a(\tau_1)\rvert\le e_2+e_3+Ce_1$,
  and the definition of $c_{\rm obs}$ does the rest. Correct.
* **Lemma M.** From $H_j(c_1+c_2K)=J(c_3-c_4K)$ on $\mathbb R$ and the shift $l\mapsto l+L$:
  $c_2H_j=-c_4J$ and then $c_1H_j=c_3J$. If $F$ is nonconstant, all $c_i$ vanish. Correct. The clock is
  periodic up to a constant shift because on the join $\int e\,d\tau=\int p_u\,dl=\log b^2$ (M287 V-list), so
  $e^{-E}$ is periodic.
* **Leading models.**
  * (Z): $\phi_*=(-G_0,-(\tau-\tau_1)G_0-F_0)$, and $1,\ F_0',\ ((\tau-\tau_1)F_0)'$ are dependent iff $F_0$ is
    Möbius in $\tau$.
  * (I$_j$): $\tilde W=e^E(W_1+R_1K)$, and $G_je^E=dF_j/dK$ (since $dK/d\tau=e^{-E}$), giving
    $1,\ dF_j/dK,\ d(KF_j)/dK$.
  * In both cases the feedback of $U$ into $\hat B$ is $O(A)$ in (Z) (D1) and $O(\xi^j)$ in (I$_j$) (F7).
  * The $O(\Lambda^{-1})$ correction of $\sigma_R$ in (I$_j$), which the lane called its riskiest step, is
    $\xi^j$ times a bounded function. The reason: the $R$ column $\varrho$ of the scaled rows lies in the
    $H$-ideal at all orders (F7), and $\mathcal M^{-1}$ is bounded on the arc.
* **Uniformity in $nA$.** The scaled coefficients are polynomial in $A$ with $D$ absorbed into $\lambda$. The
  inverse $\mathcal M^{-1}$ is bounded uniformly in $A$, since $\Delta\ge(1+\eta)\beta^2$. Lemmas 1–3 use no
  periodicity. So $\kappa=nA$ enters only through the common phase. Correct.
* **Lemma 3.**
  * $\det\mathcal F\propto B_0\,q(L_f)\,q(L_fN_2)$, with $q=\beta\cdot$(a positive definite form). On an
    isodynamic join $\chi=0$, so $L_f=-4(fB_0\widehat S\beta,\ m_sJ)$ with $\widehat S\beta=-2(1+\eta)t\beta$,
    which is analytic and not identically zero.
  * $J^2G_j=J\dot H_j-H_j\dot J\not\equiv0$.
  * Finite order of the product holds by multiplying the lowest homogeneous parts.
  * The $C^{J_0}$ closeness $p_n-\det\mathcal M_0'=O(\Lambda^{-1}\xi^j)$ follows from F7 (the determinant is
    linear in the $W$ column).
  * The node step and the comparison of levels below $F^\delta$ follow X155 §4, with the second term
    $F^{1-\tau+\delta}$.

  I accept all of this in outline. The bookkeeping is not written out.

## Errors and overstatements

1. [result.md](result.md) l. 13, item 5 (l. 37) and [arc.md](arc.md) l. 81–83, l. 254 say "the eight states
   are indispensable". The correct statement is Important 1 (a)–(b): on levels with $A\ne0$ and arcs where
   $H\ne0$, the transport of $r$ is needed by every argument confined to such arcs. Whether an argument on the
   closed meridian can do without it is open (§1).
2. [arc.md](arc.md) l. 78–80 ("for every pairing profile near zero: flat zeros, intervals …"),
   [result.md](result.md) l. 11 and l. 97 ("fails at R.3 for every pairing profile that vanishes at $t_0$"):
   these are false on levels where $A=0$, where $r=A\,Xh\equiv0$ and R.3 holds verbatim. They also do not
   address Src supplied by shear at zeros of $A$ of finite order. Correct statement: on levels with $A\ne0$.
3. [arc.md](arc.md) l. 60–61 and result.md item 5 say R.3 verbatim would prove the estimate "from a false
   input". The input is unproved, not false: since 34 holds, $R$ is small a posteriori.
4. [arc.md](arc.md) l. 63–78: the witness "satisfies rows $C_0,\dots,C_5$ … They violate only the transport of
   the eighth state". Rows $C_2$–$C_5$ are built with that transport, so this holds only at leading order, and
   it cannot be improved (§1). The exact statement uses $C_0$, $C_1$ and the seven other transports.
5. [result.md](result.md) item 8b, "$c_{\rm obs}=0.68645$ at $nA\oint I'/2\pi=40,\dots,201$, so no
   resonance": the phase-removed arc computation contains no $\kappa$ by construction
   ([arc_numeric.py](arc_numeric.py) l. 212–224 varies only $n$, at $N\approx10^4$, where $c_{\rm obs}$ has
   converged). This is a consistency check. Uniformity in $nA$ holds by the structural argument (§2), not by
   this scan.
6. [result.md](result.md) l. 22–23 and l. 66–68: M287's 200–300 and 1,300–2,100 lines are for the high-mode
   tests and Proposition A only. Read: "the high-mode tests of B4.4b about 200–300, Proposition A about
   1,300–2,100; both exclude the fixed modes and A4 (M287 REVIEW Important 3)".

No mathematical error found in the arc route.

## Relation to the graph

Nothing contradicts a fact. Both results are new. They are notes on how
[776ed0e6](../../knowledge/graph/776ed0e6.md) (34) and [f78b2eda](../../knowledge/graph/f78b2eda.md) (M181) are
proved; they do not change what the facts say.

Proposed note on 776ed0e6 (also cited from f78b2eda):

> **Why the high-mode step carries $w=Xh+A\,Xs$ and $r=A\,Xh$ (M298; ACCEPTED by the M298 referee in this
> form).** In the scaled six-row system of X186/E1b at a join, the transports of $(y,d,u,e,s,h)$ contain no
> $w,r$. The constraint has $w$ column $H$ and $r$ column $0$, and $(P-p_u)W=I'R+m_WU$ with $R=r/\lambda^3$, at
> all orders. Hence, at a level with $A\ne0$, on every meridian arc where $H\ne0$, the constraint and all
> transports except that of $r$ are solved exactly by every solution of the closed $(y,\dots,h)$ system. So
> E1b's input $r_h\in\mathcal E$ has no substitute without shear, and every argument confined to such arcs
> needs the transport of $r$. Scope: at levels with $A=0$, $r\equiv0$. Every meridian has zeros of
> $H=\rho\,T|B_*|^2/(2b^2)$, and there the constraint is free of $w,r$. Whether an argument on the closed
> meridian can avoid $r$ is open. Evidence: [rows_r.py](../../swarm/M298/rows_r.py) C1–C5 (exact sympy); second
> derivation from 34's `block`/`Evolution`/`next` (`ZeroJoinHighSystem.lean:60`, `ZeroJoinHighSlow.lean:37,92`);
> [M298 REVIEW §1](../../swarm/M298/REVIEW.md).

Proposed note on f78b2eda (and on 776ed0e6 for case (Z)):

> **An arc route for the high modes at an isodynamic join, uniform in the pairing (M298; accepted in outline by
> the M298 referee).** Let the join be isodynamic of order $j\ge1$, at either pairing (B4.4b: $A(t_0)=0$, $j=1$;
> B4.4c: $A(t_0)\ne0$), and use the eight states. The route has three steps:
> 1. On one arc of the joining meridian with $\lvert\beta\rvert,\lvert L_f\rvert\ge c$, the six rows slave
>    $(y,\dots,h)$ to $(W,R)$. The slow pair together with the transported defect is observable iff $F_j=H_j/J$
>    is not a Möbius function of the clock $K$, where $K=\tau$ at zero pairing and $K\propto\int b^{-2}d\tau$
>    otherwise. Periodicity and analyticity along the join exclude Möbius $F_j$. The constants do not depend on
>    $n$, the level or $nA$.
> 2. $h$ and $R$ are transported around the meridian.
> 3. The pointwise six-row determinant $\pm\det\mathcal F\,J^2I'\mathcal G$ with X155's node lemma.
>
> This gives X155 continuation (11). The route does not use $A(t_0)\ne0$, $\lvert J\rvert\ge c$ off the arc,
> shear, or a pointwise second factor. Status: Lemma M, Lemma O and the $H$-ideal lemma are ACCEPTED; the
> assembly is accepted in outline; float64 checks on model meridians. For 34 itself ($A(t_0)=0$,
> $H\not\equiv0$ on the join) it is a CLAIM with two gaps: $A'(t_0)=0$ with $b\rho^2$ constant on the joining
> meridian, and $F_0$ constant and nonzero. It is not used by the formalization, since M287's step lists are
> cheaper. Evidence: [arc.md](../../swarm/M298/arc.md), [check2.py](../../swarm/M298/check2.py),
> [arc_numeric.py](../../swarm/M298/arc_numeric.py), [M298 REVIEW](../../swarm/M298/REVIEW.md).

## Open questions

1. **Seven states on the closed meridian.** At a level with $A\ne0$ near a join, suppose (i) the closed system
   of $(y,d,u,e,s,h)$ holds up to $\mathcal E$, (ii) $U$ is periodic on the meridian, and (iii) at each zero of
   $H$, $Js+\Lambda^{-1}C_-U=\mathcal E$. Does this give $\lvert U\rvert\le CN^a\mathcal E$, uniformly in $nA$?
   At leading order the slow sector is decided by two zeros of $H$. The open part is the oscillatory fast modes
   at resonant $N$, and zeros of $J$. A negative answer would establish "the eight states are indispensable"
   in full. The question is conceptual only; no formalization depends on it.
2. **Gap (a) of 34.** Can $A'(t_0)=0$ hold with $b\rho^2$ constant on the joining meridian, that is with
   $\widehat S\equiv0$ on the join? (34 only; 34 is proved and built.)

## What it answers

The brief asked three things.

1. Whether X186/E1b's six-row known-side estimate works at zero pairing, uniformly in $nA$. Answer: no, as
   posed. R.3 needs $R$ and Src is missing. The precise failure point is correct and exactly checked. The
   witness supports it in the restricted form of Important 1, which is the form the brief's "if it fails"
   branch needs: it justifies adapting 34's Lean route for B4.4b.
2. Whether the argument extends to B4.4c. The lane answered with a different estimate that keeps the eight
   states (the arc route). It covers B4.4b and B4.4c, including $j=1$ with zeros of $J$, and is accepted in
   outline.
3. The cost. No Lean gain over M287. That is right, with the scope correction of Important 2.

The premise was right for R25: the question was whether B4.4b and B4.4c could avoid 34's machinery, and the
answer (no gain) is now settled from both sides, M287 and M298. BRIEF_NOTES' remark that "the six-row route
already has what it needs at simple zeros of $A$" was not examined by the lane. It concerns Src from shear, which
the witness does not address (Errors 2).

## Tools and techniques

* **The $H$-ideal lemma (F7).** The $(w,r)$ columns of all rows are $T$-differential expressions in $H$, so the
  order of an isodynamic join scales out of every row, uniformly in $N$. Any six-row estimate at an isodynamic
  join can use it. In 34's Lean form it is the `w` and `r` fields of `Row.next`.
* **The second factor as an observability Wronskian.** X155 (21), M181 (A1) and M287's Schwarzian are the
  pointwise forms of "$1,\ F_j',\ (KF_j)'$ are independent on an arc". This explains why the factor is exactly
  "not Möbius in the clock". It is useful for exposition in the paper.
* **(Mine) Zeros of $H$ remove $W$ and $R$ from the constraint.** Every meridian has them, since $H$ is a
  positive multiple of $T|B_*|^2$, resp. $f_j'$. Two consequences:
  * A Möbius function has at most one zero on an arc where it is defined. So on a good arc containing two zeros
    of $F_j$, Lemma M holds without analyticity.
  * This is also the natural entry point for Open question 1.

## Next steps

* None needed for R25. Keep the recommendation: B4.4b on 34's route (M287 §5), B4.4c on M287's step list.
* If the fallback is ever needed, first run the lane's own proposal: Lemma 1 on real joining jets (M287's
  lemma1_check frames). Then write the slaving with $R$ (E1b Steps 11–12 with the $R$ column) in full.
* Open question 1 only as a low-priority conceptual lane, and not before the formalization of B4.4 is done.

My files are uncommitted, in [review/](review/):
* [review/slow_s.py](review/slow_s.py) and [review/slow_s.txt](review/slow_s.txt);
* the reruns in `review/copy/` (`check2.out`, `arc_numeric.out` and the copied scripts).
