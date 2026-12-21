# M287 referee report · 20 December 2026

Lane reviewed at `9fe9c4a` (unchanged at `5920151`; neither `swarm/M287/` nor any `ZeroJoinHigh*.lean`
changed since). Read: [BRIEF](BRIEF.md), [BRIEF_NOTES](BRIEF_NOTES.md), [INBOX](INBOX.md), [NOTES](NOTES.md),
[result](result.md), [proof](proof.md), [inbox_test](inbox_test.md), all four scripts and outputs, the scratch
file; M181 [proof](../M181/proof.md) §§1–3 and [REVIEW](../M181/REVIEW.md); M280
[B4.4](../M280/proofs/B4.4.md), [split](../M280/split.md), [REVIEW](../M280/REVIEW.md); the 34 files the step
list cites (`System`, `Slow`, `Wronskian`, `Layer`, `Block`, `Point`, `View`, `Track`, `Trace`, `Path`,
`Curve`, `Periodic`, `Ratio`, `Constants`, `Shear`, `Cyclic`, `First`, `Second`, `Pressure`, `Force`,
`Basic`, `Geometry`, `ZeroJoinHigh`), and X317's drafts in `~/Code/mhd_wt/X317` (readable from this sandbox:
`FamilyTranslation.lean`, `FiniteOrderFrontier.lean`, `result.md`, `review/back_translation.md`).

**Lean was reachable from the referee's sandbox** (`SW_CORES=10-11 swarm/sw lean-pressure M287 …`; the 34
modules are up to date in the cache). So, unlike the lane, I could build: the lane's scratch file, and a new
file with the ring-level core of the step list (below).

## Important

1. **Verdict for the B4.4c proof writer: yes, work from [proof.md](proof.md) §§1–2 for the high-mode tests
   (Proposition A in 34's form).** The mathematics of every new step is sound (checked line by line, below), and
   the ring-level core is now **built in Lean**: O0–O3 (§2.2) and `Layer₀` with `Good.advance`, `Good.pivot`,
   `obstruction₀` (§2.6 Step 1), against 34's own `Row.next`, `Row.minor`, `Row.obstruction`, `Row.advance`,
   `Row.pivot`, `Row.wronskian`: [review/layer0_orders.lean.txt](review/layer0_orders.lean.txt) (277 lines,
   axioms `propext`, `Classical.choice`, `Quot.sound` only; 7–21 s). The writer should start from that file
   (it builds as `lean-pressure/scratch/M287R2.lean`, untracked).
2. **B4.4c's statement must carry the orbit of the action on the joining leaf.** 34's `Join.path` gets the
   magnetic return path from `lines_return` (`ZeroJoinHighPath.lean:98,100`), which reads `HasAngularLeaves`
   at $t_0$ and `IsRegularAngularAction.orbit`; at an isodynamic leaf both are vacuous (no primitive
   representation; M280's referee notes the same at [REVIEW l. 62](../M280/REVIEW.md#L62)). M280's B4.4c
   ("`HasIsodynamicJoin`, `IsRegularAngularAction`, a joint family") does not give it. B4.4 itself is fine:
   X317's `QS.FiniteOrderFrontier` takes `FrontierSetting`, whose `translation.orbit t₀` is exactly
   `HasAngularOrbit Φ Z (X t₀) M N 1`. So whoever states B4.4c should pass `IsFamilyTranslation` (or the
   orbit at $t_0$ in the chart `X t₀`), as the lane says (proof.md §1.3 A1). B4.4c is not among X317's
   drafts yet.
3. **The lane's cost (1,300–2,100 lines) is for Proposition A only.** Not covered and not costed:
   (A4) the constructor `meridian_inputs` of `Inputs`, which reads `ZeroJoinSetting`, including three uses of
   `h.leaves` through 03 (`AngularDefect.proof.1 … h.leaves …` at `ZeroJoinMeridianReference.lean:84`,
   `ZeroJoinStrain.lean:69,96`: smoothness of the current defect, the strain identity, defect transport), which
   need angular leaves on the whole band, false at $t_0$; and Proposition B (fixed modes). proof.md §3.3 and §4
   list these readers and exclude them; result.md does not say so. Both are needed
   before B4.4c's high-mode theorem can be assembled. A4 should be scoped before the writer's estimate is
   believed (likely route: B4.1d, X317's `QS.TranslationDefect`, in place of 03).

## Verdicts

| # | Result (with hypotheses) | Grade | Evidence | Missing for the next grade |
|---|---|---|---|---|
| R1 | `obs = −J² I Δ det[q₀;q₁;q₂;q₃]` as a ring identity of `Data`, any $A$; 34's slow block is M181 (20) | **CLAIM** (exact on random instances) | [obs_identify.py](obs_identify.py) C1, C5, reproduced. Not load-bearing: the Lean route never uses it | a symbolic proof (one `ring` in Lean); not needed |
| R2 | At an isodynamic join of order $j\ge1$ (any $A$), in the jet domain: `obs ∈ Z_{2j}` and $Y_{2j}(\texttt{obs})=\binom{2j}{j}I^7J^6\Delta^7\big(3(DG)^2-2GD^2G-(2D\pi+\pi^2)G^2\big)$, $D=T/I$, $G=DF$, $F=Y_jH/J$, $\pi=p_u/I$ | **ACCEPTED** | My derivation: O2 (Lean, `prod_order`) gives $Y_{2j}(\text{minor})=\binom{2j}{j}(\dots)$; `left_eq`/`right_eq` of the built `Layer₀` give $p(J)^2W^{-1}\,$pivot; 34's `pivot_calc` with $D\to E$ gives $(i/W)^3(i\,pJ)^4(3(E\tilde G)^2-2\tilde GE^2\tilde G)$; the bracket identity C4 (checked by hand; the lane's scratch theorem `M287.bracket` builds). Lane: [obs_order_j.py](obs_order_j.py) on two-variable series with $[X,T]\ne0$, reproduced | — |
| R3 | O0–O3: for a commutative ring $R$, field $K$, ring map $p$, derivations $X,T$ with $X(Ta)=T(Xa)+\kappa\,Ta$, $D_K(pa)=p(Ta)$: $Z_n$ is an ideal; $Y_n(ad)=pa\,Y_nd$ for $d\in Z_n$; $a\in Z_m,d\in Z_n\Rightarrow ad\in Z_{m+n}$, $Y_{m+n}(ad)=\binom{m+n}{m}Y_maY_nd$; with `CharZero K` the minor rule; if $D_K\,p(X^ia)=0$ ($i<n$) then $Ta\in Z_n$, $Y_n(Ta)=D_K(Y_na)$ | **ACCEPTED** (Lean) | [review/layer0_orders.lean.txt](review/layer0_orders.lean.txt): `Zp_mul`, `coeff`, `prod_order`, `minor`, `smooth`, `Zideal`; standard axioms | — |
| R4 | `Layer₀` (proof.md §2.6 Step 1, fields `prod ker smooth coeff minor dp dy pa pt hW zH yH`): `out (l.next T g) = Row.advance E (p g.i/W) (E F) (out l)` for good rows; pivot rule; `obstruction₀`: `Row.obstruction T g J H = 0 → 3(E(EF))²−2(EF)E(E(EF)) = 0` | **ACCEPTED** (Lean) | same file, `Layer₀.Good.advance`, `Good.pivot`, `obstruction₀`; this is a second engine for C9 (34's definitions, not the lane's Python transcription). The lane's C3 ($\pi$-form pivot) and C4 also build (lane scratch, [review/scratch_run1.txt](review/scratch_run1.txt)) | — |
| R4b | Frame formulas: $(\nabla\times B\times B)\cdot T=-\tfrac{A}{\rho^2}TA$; $\cdot N=b(kb-Nb)-\tfrac{A}{\rho^2}NA$; $\cdot N+\tfrac12N\Lambda=b^2(k-\eta n)$; $T\Lambda=2b^2(g-\eta t)+\tfrac{2A}{\rho^2}TA$, for $B=bT+(A/\rho^2)R$; shear $-2(1+\eta)^2t$ on an isodynamic join; F6 meridian identities | **ACCEPTED** | [lemma1_check.py](lemma1_check.py) reproduced; **independent re-derivation** [review/frame_cartesian.py](review/frame_cartesian.py) in Cartesian coordinates with an explicit flux function $\psi(\rho,z)$, $A(\rho,z)$ (3 seeds × 2 points, exact, with the negative control): [output](review/frame_cartesian.txt) | — |
| R4c | Appendix (B4.4b, zero pairing, outside the brief): `J`, `Δ`, `quad` of 34 hold verbatim on an isodynamic join; `obs` by `View.constants`, $c=0$, Lemma 2 at order one, and M181 Lemma 3 by the monotone function $w=T\rho+c_0\bar\rho\zeta$ | **accepted in outline**; Z6 (Lemma 3's last step) **ACCEPTED** | by hand against the source; Z6 checked line by line ($Tw=-\tfrac{c_0^2}{2}(\rho-\bar\rho)^2(\rho+\bar\rho)$, F6d exact) | Z3/Z4 written against 34's lemmas; a build |
| R5 | Step list for the four tests at $A(t_0)\ne0$, finite $j$: `IsoJoin`; P1–P10; V1–V7; G1–G6; `Layer₀` instance; N1–N4; Step 4 | **mathematics ACCEPTED; Lean-level list accepted in outline** | every new argument checked by hand (details below); reused 34 statements confirmed by building the lane's `#check` file; cited line numbers checked mechanically ([review/cite_lines.txt](review/cite_lines.txt)) | build of P1–P10, G1–G6, N1–N4 |
| R6 | Audit: every join-specific input of `zeroJoin_high_modes` enters through `Uniform.tests`, apart from the construction of `Inputs`; list of readers of zero pairing and of strength variation | **ACCEPTED** for the abstract route; list **accepted in outline** | Lean: `Uniform.cartesian` is proved (standard axioms) for an arbitrary `Meridian`, and `#print Uniform/Inputs/Tests` shows no pairing hypothesis; [audit.py](audit.py) reproduced; my grep of all `ZeroJoin*.lean` for `pairing_zero`, `speed_ne_zero`, `.leaves`, `HasAngularLeaves` gives exactly the lane's list, with one wrong file name (below) | the per-file classification of the 30 `Join` files is by reading |
| R7 | Cost 800–1,300 + 250–400 + 250–400 lines | **heuristic** | my build calibrates the ring part: O0–O3 ≈ 112 nonblank lines (lane: 90–120), `Layer₀` ≈ 113 (lane: 120–150) | scope: excludes A4 and Prop B (Important 3) |
| R8 | Inbox test: neither the two-point elimination of $h$ nor bad arcs at zeros of $J$ gives a cheaper route | **CLAIM** (heuristic); C7, C8 **exact** | [inbox_test.md](inbox_test.md); C7, C8 reproduced; I checked the Schwarzian identity $3u'^2-2uu''=-2u^2\{F;\tau\}$, $u=F'$, by hand | estimates, not scaling counts |
| A1–A3 | A1 orbit at $t_0$ needed (Important 2); A2 $a(t_0)\ne0$ at nonzero pairing, by $K\parallel B$, $\lvert B\rvert=\lvert A\rvert/\rho$, $\rho$ const on $S$ impossible; A3 order transfer from `HasFluxStrengthJet` (family time) to $X$-derivatives (triangular induction) | A1 **ACCEPTED**; A2 **ACCEPTED**; A3 **accepted in outline** | A1 from `Path.lean:91–193` and `AngularAction.lean:51–60`; A2, A3 checked by hand (below) | A3: Lean design of the pull-back of `f.X` to $(t,u)$ |

Reproduction (cores 10–11, `SW_CORES=10-11 swarm/sw run M287 <copy>`, copies in `review/copy/`): lemma1_check
1.7 s, obs_identify 1.3 s, obs_order_j 0.2 s, audit 0.6 s; all exit 0, stdout identical to the committed `.txt`
files. Lean (`swarm/sw lean-pressure M287 lake lean scratch/…`): the lane's scratch file builds (warnings only,
2 min 16 s, mostly module replay), [review/scratch_run1.txt](review/scratch_run1.txt); my file, final run 7 s,
[review/lean_layer0_run2.txt](review/lean_layer0_run2.txt). All lane evidence files are in git.

### What I checked by hand in R5

* **V1–V7.** From 34's definitions: `H_eq` $H=\rho(g-\eta t)$, `pu_eq` $p_u=2\eta t$ (any $A$), `Cyclic.J`
  $J=(1+\eta)\beta$, `Data.Δ`, $\gamma=AHc$. On the join $p(H)=0$ (V2 at $i=0$ and G3), so $g=\eta t$,
  $q=-(1+\eta)t$, $p_u=2g$, and $p(p_u)W=T_KW$ with $W=b^2$ (`View.Tb`). Correct.
* **Step 2 fields.** `pa`: `slow.a − slow.t` $=H(C\,\gamma A-V_1\beta A)$ (unfold `block`, `dd`, `du`), so
  $p(\texttt{slow.a})=p(\texttt{slow.t})$; `pt` from V4 and `View.scale`. `dy`: $Y_j(\Delta\,Ta)=p\Delta\,Y_j(Ta)$
  (O1, O3) $=p\Delta\,T_K(Y_ja)=p(I\Delta)\,D(Y_ja)$ (`scale_d`). `smooth`: O3 with `Point.comm`, `View.map`.
  V7: G3 gives $H=\rho\,T\Lambda/(2b^2)$ in `Q` ($b$ a unit), $T\Lambda\in Z_j$ by O3 and V2. All correct.
* **First factor (§2.5).** `Cyclic.degenerate` in the domain `Q` gives shear $=0$; under $p$, with V3,
  $c\big((1+\eta)(q-t)+\eta q\big)=-2c(1+\eta)^2t$; $p(c)=-p(\ell)\ne0$, $p(t)\ne0$ by `Track.vanish` and
  `turns`. Correct; `depair`, `quartic` are indeed not needed.
* **G4** ($\beta\not\equiv0$ on $S$): at a maximum of $u=\langle y,B\rangle$ on $S$,
  $0=Du[B]=\lvert B\rvert^2+\langle y,\nabla\mathcal H\rangle$ ($DB[B]=\nabla\mathcal H$ by force balance), and
  $\nabla\mathcal H=b^2\beta N$ on $S$. Correct, and cleaner than M181's "curvature remark".
* **G6** (Lemma 2 by extrema). If $F=r_0$ then $T\lambda=r_0(1+\eta)b\varpi$ with
  $\varpi=2Xp+X\Lambda=2\ell b^2\beta$ (I re-derived the second form of G2 from the first). $j\ge2$: $\varpi$
  constant $\ne0$ (V6), a maximum of $X^j\Lambda$ forces $r_0=0$; $j=1$: $\varpi=2P_1+X\Lambda$, max and min
  force $X\Lambda$ constant if $r_0\ne0$; $r_0=0$ gives $X^j\Lambda$ constant. Each case contradicts `exact`.
  Correct, uniform in $j$.
* **N1–N4.** The proofs of `Ratio.no_one`, `Ratio.wronskian`, `Ratio.affine` go through with $E=W\cdot$`dot`:
  $E$ is a derivation, `Ratio` is closed under $E$ (`Ratio.dot`, `Ratio.mul`, $W$ tracked by $b^2$), and
  $Ex=1$ means `dot x` $=W^{-1}$, tracked by $b^{-2}>0$, so the generalized `track_ratio` gives a strictly
  increasing function along the returning path. Chain: `obstruction₀` → $E(EF)=0$ → $EF=0$ →
  `Ratio.constant` → G6. Correct.
* **G5** (tower). The induction $P(n)$ with T0–T4′ and the identities `Xr`, G2, `inv_e`, `Xn`,
  `Curvature.Xk` closes; T3 is right ($X(Tu)=T(Xu)+\ell k\,Tu$). The lane correctly notes that `Analytic`
  (a trace at the base point only) is not enough for G6, which needs the explicit function $X^j\Lambda$ on $S$.
  For $j=1$ no tower is needed: $X\Lambda=2\ell b^2\beta-2P_1$ on $S$ by G2.
* **P1–P10.** `lines_return` reads `act` only through `chart_independent` (needs $a(t)\ne0$), so P1 with a joint
  chart and its orbit is right. For a rotation-invariant $u$ the path derivative is still $b\,Tu$ (P4); for
  smooth $u$ the rotation orbit gives $Ru=Rv$ on $S$ (P8, P9); $\langle DT[R],N\rangle=0$ (P7). Correct.
* **A2.** If $a(t_0)=0$, `decomposition` gives $F K=AB$ on $S$, with $K=R$ there $\lvert B\rvert=\lvert A\rvert/\rho$,
  so $\rho$ is constant on $S$. Then $\nabla\rho$ is normal to $S$ everywhere, but at a highest point the normal
  is parallel to $e\perp\nabla\rho$. Correct. (In Lean the joint chart $X_0$ of $S$ gives this without Lagrange
  multipliers: $d\rho\circ DX_0=0$ everywhere and $\langle e,DX_0(u_0)\cdot\rangle=0$ at the maximum.)
* **A3.** With $\tilde F(t,u)=F(X_tu)$ and $Y=a(s)X=\partial_t+z\,\partial_u$ (up to a term flat on $S$):
  $Y^i\tilde F-\partial_t^i\tilde F\in\mathcal O_{j-i+1}$ for $i\le j$ by the stated induction (I re-did it), and
  $X^i=a^{-i}Y^i+\sum_{m<i}c_{i,m}(s)Y^m$. Correct; the family is a local diffeomorphism in $(t,u)$ because
  $ds(\partial_tX)=1$ and $DX_t$ has rank two.

## Errors and overstatements

1. [proof.md l. 123](proof.md#L123) and [l. 449](proof.md#L449): `ZeroJoinMeridianReference:210` is
   `ZeroJoinReference.lean:210` (the file `ZeroJoinMeridianReference.lean` has fewer lines). The use is
   `speed_ne_zero`, as stated.
2. [result.md](result.md) "Most important" and row 7: "Proposition A in 34's form is much cheaper than M280
   estimated … total about 1,300–2,100". Correct as a comparison of the coefficient tests (M280's 3,000–6,000 had
   the same scope), but the total excludes A4 and Proposition B, as proof.md §4 says and result.md does not.
   Read: "Proposition A (the four tests plus A2, A3): about 1,300–2,100 lines; B4.4c also needs A4 and
   Proposition B."
3. [result.md row 1](result.md) and [proof.md §0.1](proof.md#L27): "exact" for C1 means exact arithmetic on
   random instances of a polynomial identity, not a symbolic proof. Harmless (not used), but grade it CLAIM.
4. [proof.md §4](proof.md#L483): "0 (re-basing only)" for about 1,330 reused lines. Re-basing `Point`,
   `View`, `Track`, … from `Join` onto `Join₀` is mechanical but not free (every `b.join.setting.…` and
   `b.setting.…` access). A few dozen lines, not zero.

No mathematical error found.

## Relation to the graph

The lane changes how [f78b2eda](../../knowledge/graph/f78b2eda.md) (proved) is formalized, not what it says.
Nothing contradicts a fact. New evidence for its Proposition A and Lemmas 1–3, proposed as a note on f78b2eda:

> **Lean-route form of Proposition A (M287, ACCEPTED by the M287 referee).** At an isodynamic join of finite
> transverse order $j\ge1$, for either pairing, companion 34's slow observation coefficient `obs` lies in the
> flux-order ideal $Z_{2j}$ at every point of the join, and its order-$2j$ coefficient is
> $\binom{2j}{j}I^7J^6\Delta^7$ times M181's bracket (A1). On the join $\pi_0=D\log b^2$, and the bracket is
> $-2b^{-8}u^2\{F_j;\tau\}$, the Schwarzian of $F_j$ in the clock $\tau=\int b^{-2}dI$ ($u=dF_j/d\tau$).
> Rescaling the slow rows by $b^2$ turns 34's recursion into its own `Row.advance` for the derivation
> $E=b^2D$, so 34's `Row.wronskian` applies verbatim. Evidence: M287 [proof.md](../../swarm/M287/proof.md)
> §2.2, §2.6; Lean build of the flux-order lemmas and the rescaled layer in
> [layer0_orders.lean.txt](../../swarm/M287/review/layer0_orders.lean.txt) (standard axioms); exact series checks
> [obs_order_j.py](../../swarm/M287/obs_order_j.py), [obs_identify.py](../../swarm/M287/obs_identify.py).
> Also new proofs (ACCEPTED): $\beta\not\equiv0$ on an isodynamic join by the maximum of $\langle y,B\rangle$
> (replaces the curvature remark of M181 §1); M181 Lemma 2 by the extrema of $X^j\Lambda$, uniformly in $j$;
> the last step of M181 Lemma 3 by the monotone function $w=T\rho+c_0\bar\rho\,\zeta$, without the area
> integral (M287 proof.md §2.3 G4, G6, §5 Z6).

## Open questions

1. Can the inputs of `Uniform` other than `tests` (A4: `meridian_inputs`, `divergence_departure`, the three
   03-uses of `h.leaves`) be built at an isodynamic join, for either pairing, from B4.1d (`QS.TranslationDefect`)
   instead of 03? What does `pairing_profile` become at $A(t_0)\ne0$?
2. Can G6 avoid the function-level tower G5 for $j\ge2$, for example by running the extremum argument with traces
   at every base point (one `View` per point)? That would remove the 250–400 lines the lane assigns to G5.
3. Does the rescaling by $W$ with $\pi=D\log W$ also simplify 34's own second layer (shift by $c$, `Ratio.solve`
   with $M$), or B4.4b's fixed modes?

## What it answers

The brief asked for Proposition A at nonzero pairing as the four `Visible` tests of 34, with the setting, the
audit and the cost, and whether 34's `obs` is the right coefficient. All four parts are answered. `obs` is the
right coefficient (R2, now with a Lean-checked core); the setting differs from 34's `Join` in five fields
(`chart`, `speed`, `pairing`, `order`, `exact`); the abstract route is pairing-free (R6, confirmed by the
statement of `Uniform.cartesian`); the isodynamic case is simpler than 34's in both factors (no `depair`,
no quartic, no second layer). The premise was right: B4.4c cannot be formalized without this, and the
alternative ideas of M280's referee do not avoid it at order one (R8, heuristic). What the brief did not ask for
and B4.4c still needs: A4 and Proposition B (Important 3), and a B4.4c statement with the orbit at $t_0$
(Important 2). M298 (running) concerns zero pairing; the lane's inbox test indicates that a two-point version at
nonzero pairing needs the same Schwarzian bracket, so Proposition A is not expected to disappear from B4.4c.

## Tools and techniques

* **Flux-order ideals in a non-commuting jet domain** (O0–O3): $Z_n$, $Y_n=p\circ X^n$ with
  $[X,T]=\kappa T$, Lean-checked and independent of the geometry. Any finite-order statement on a join in 34's
  jet domain can use them (B4.4b at order one, finite truncations at infinite order).
* **Change of clock in a Wronskian test.** If the twist of a first-order recursion is $\pi=D\log W$, rescaling two
  entries by $W$ and replacing $D$ by $E=WD$ reduces it to the untwisted recursion. 34's Wronskian lemma is
  reused unchanged, and the obstruction becomes a Schwarzian in the new clock.
* **Two elementary geometric lemmas** that replace analytic or integral arguments: the maximum of
  $\langle y,B\rangle$ on a compact magnetic surface ($\lvert B\rvert^2+\langle y,\nabla\mathcal H\rangle=0$ there),
  and the monotone function $w$ for curvature proportional to radius.

## Next steps

1. **Launch the B4.4c Proposition A proof writer** from proof.md §§1–2, seeded with
   [review/layer0_orders.lean.txt](review/layer0_orders.lean.txt). Order: split `Join` into `Join₀`; P1–P10;
   V1–V6, G1–G4; tests `J`, `Δ`, `quad`; G5 at $j=1$ via G2, then all $j$; G6, N1–N4, `v.layer`, test `obs`;
   A2, A3. It needs the orbit at $t_0$ as a hypothesis (Important 2).
2. **A short audit lane for A4** (Open question 1), before or beside the writer: the generalization of
   `ZeroJoinSetting` and `meridian_inputs` to an isodynamic join at any pairing.
3. **Proposition B step list** (M181 §4), as M280's referee proposed; with 1–2 it completes B4.4c.
4. **B4.4b** can use the lane's appendix (proof.md §5) as its step list for the high-mode tests after Z3/Z4 are
   written against 34's lemmas; the fixed modes are separate.

My files (uncommitted): [review/](review/) — `layer0_orders.lean.txt` (Lean, builds as
`lean-pressure/scratch/M287R2.lean`), `lean_layer0_run1.txt`, `lean_layer0_run2.txt`, `scratch_run1.txt`,
`frame_cartesian.py`/`.txt`, `cite_lines.txt`, `copy/` (reruns).
