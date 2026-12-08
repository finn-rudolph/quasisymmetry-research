Last updated 2026-12-08 by the referee of M163 (Claude Opus 5.5, cores 0-7, 4 GB)

# M163 review: a readable form of (T) (independent lane; Fable xhigh, 6 h)

Scope: `swarm/M163/lane/` as collected (checked against its `SHA256SUMS.txt`: all OK), `BRIEF.md`, `BRIEF_NOTES.md`,
`statements/T_level5.md` and its dictionary. Read in full: `result.md` (1071 lines), `NOTES.md`; read line by line:
`work/resonant_exact.py` (the interval certificate of Theorem G) and the proofs of Theorems B, C, D, E, F, G in
`result.md` §3. Sources compared: M149 `REVIEW.md` (verdicts 6-11), M145 `hierarchy.md` (transport identity (4),
Lemmas L, K, (15), (16)), M161 `REVIEW.md` (open question 3), X73 `fibers.md` through the graph, and the graph facts
a6f912ca, a282cf5c, 30ee138c, 4033d044, c398917b, 90f798f4, 38754102, d5aef20e, 145cd31a, 9229f3d5, 1ca70906,
07a01a20, bf6c8cd9, ad3f9f88, 73fb89f3, c1e7083a, 79b92cce.

**Headline.** Everything the lane proves is correct and reproduces. I accept Theorems A, B, C, E, F and G.1-G.5 and
the parts of D. The decisive new result, Theorem G.3-G.5, I re-derived independently.

The answer to the user's question is weaker than what the repository already knows, and the lane could not have
known this. Its "clean form of (T)" is Theorem C: every nonconstant solution of the fifth-order system is isolated,
or equivalently there are finitely many such solutions, each an algebraic curve. The repository already proves that
the number is zero. On the chart $U$, over $\mathbb C$, at every $\delta\neq0$, (T), (R5) for algebraic orbits and
constant curvature together give (R5) on $KK̄QQ̄\neq0$ (4033d044, "Missing" note). So the readable statement in this
direction is

> **(T\*)** every $D$-invariant subvariety of $Z(\kappa)$ consists of zeros of $D$; equivalently, every solution of
> the fifth-order system on $U$ is constant. It is proved.

The brief withheld this.

The lane's own contributions:
- **Theorem B.** A short exact proof of (T) for constants outside a closed set of codimension $\ge2$. The reason is
  that $Z(\kappa)$ is a fibre of a rank-6 "profile map" and so is a curve there. The exceptional set is not computed.
- **Theorem G.** The first certified resonant Killing data on the chart: a real axisymmetric Killing circle with
  $h_F>0$, and 15 helical points. There the tangent space of the invariant scheme is two-dimensional, so any
  argument through tangent spaces of $V(D^kR_i)$ that includes stationary points must fail. The truth is decided at
  second order instead.

My own addition: at the certified circle, with the constants fixed, the invariant scheme is the fat point
$\mathbb C[x_1,x_2]/(x_1,x_2)^2$ (numerical). In particular $Da\cdot Db$ lies in the local ideal to the first power,
so these data are not a counterexample to M161's open first-power question [79b92cce].

Nothing in the graph is contradicted.

## Reruns and own checks

All runs through `swarm/sw run M163` with `SW_CORES=0-7`, `SW_MEM_GB=4`, on a copy of the lane in my scratch
directory (the lane's `pyenv` symlinked; the repository `.venv` has the same python-flint 0.9.0). Logs are in
`review/logs/`, my own scripts and outputs in `review/indep/`.

| What | Command | Time | Result |
|---|---|---|---|
| Theorem A, three ways | `work/syzygy_explicit.py`, `work/syzygy_pointwise_laurent.py`, `work/syzygy_proof.py` | 7 s, 4 s, 18 s | identical to `work/out/` (timings aside); `det A` factors as stated |
| Weights, mirror map | `work/symmetries.py` | 1 s | as `work/out/symmetries.txt` |
| Level-5 coefficients | `work/h4col.py` | 2 s | as stated in §3.2 |
| Theorem B | `work/fibre.py` | 6 s | rank 6 at two points of $\mathcal Z$; minors of $A$; rank $[A\mid r]$ on the polar strata, as in §3.2 |
| Theorem F | `work/killing.py 1`, `work/killing.py 5` | 2 s, 3 s | F.1 rank 7, F.2 tangent dimension 10 at both seeds |
| Theorem F, second engine | `review/indep/killing_indep.py` (own; Singular through `qslib.singular.run` on `rows_chart.txt`/`field.txt`, all 14 constants as variables, own Fraction ranks) | a few seconds | at the seed-1 datum: $D(p)=0$, $R_i(p)=0$ exactly; rank $\Lambda=7$; rank $[d\Xi_4\Lambda^k]_{k<7}=7$; rank $[dR_i\tilde\Lambda^k]=11$, so the Zariski tangent space in $U\times\mathbb C^{14}$ has dimension 10 (`killing_indep.txt`) |
| Theorem E, $n=4$ | `work/level4_source_check.py` | 10 s | as stated |
| Theorem G, certificates | `work/resonant_exact.py axi`, `work/resonant_exact.py` | 8 s each | Krawczyk test passed (box radius $10^{-30}$, 60 digits); $5\times5$ minor $[-790.445\ldots]$; $\Omega=-0.04719\ldots$ (axi), $0.1948\ldots$ (helical); parity identities exact |
| Lane's own cross-check | `work/resonant_check_laurent.py axi` / `hel` | 16 s, 17 s | as `work/out/resonant_check_laurent.txt` |
| The 15 family points | `work/resonant_family.py 19/20 10`, `21/20 10` | under 3 min each | 11 + 4 new points pass (Krawczyk, rank $\ge5$, $\Omega\ne0$, all eight $\rho\ne0$); the up-run fails at $\delta=(21/20)^5$, as the lane says |
| Theorem G, independent re-derivation | `review/indep/indep.sing` + `indep_driver.py` (own; Singular on the **jet form** `rows_jet.txt`, jets $r_j,s_j$ built from `field.txt`; own solution for $h_{FF},\ell_{FF},h_{FFF},m_{FFF},h_{FFFF}$; mpmath) | about 10 s | Part I: the lane's seven equations (E) (dumped by `review/indep/dump_eq.py`, which is the lane's code cut off before the solve) equal mine **exactly** at 3 axisymmetric and 2 helical random rational points. Part II, at the certified 40-digit point: residuals $\le10^{-39}$; spectrum $0,\pm0.5126,\pm1.1661,\pm1.4520i$; $[dR_i\Lambda^k]$ has singular values $3.78,\dots,0.44,10^{-40},9\cdot10^{-41}$; $dR_0..dR_7$ kill $e_+,\Lambda e_+$ to $10^{-39}$; $D''[e_1,e_2]\notin\operatorname{Im}\Lambda$ (normalised obstruction $-0.00979$); $\det(\Lambda\mp2\lambda)=\pm0.78824$; $\rho_1,\rho_2$ equal to the lane's to all 15 digits printed (`indep_driver.txt`) |
| Fat point at $p^*$ (my question) | `review/indep/fatpoint.py hess_axi.txt K`, $K=2,4,8,12$ | < 1 s | see verdict 9 and Relation 5 (`fatpoint.txt`) |

Not rerun: the exploratory floating-point scripts (`resonant_search*.py`, `onemode*.py`, `onemode_curve_c.py`,
`probe*.py`, `zdim.py`). I graded them from their outputs and the lane's descriptions.

## Verdicts

Notation as in the lane: $\kappa$ is the 14 constants, always $\delta\neq0$. $Z(\kappa)=V(R_0,\dots,R_7)\subset U$,
$Z_\infty=V(D^kR_i)$, $\operatorname{Stat}=\{D=0\}$, and $\mathcal K$ is the Killing data in $U\times\mathbb C^{14}$.

1. **Theorem A (the eight rows are four).** These are explicit identities in $\mathcal O\otimes\mathbb Q[\kappa]$
   expressing $R_4,\dots,R_7$ through $R_0..R_3, DR_1, DR_2$, together with their mirror images.
   - Grade: **ACCEPTED** (exact, all constants symbolic, two independent exporters in the lane; reproduced).
   - Not new. The same identities are M149 Theorem 1 (A1), (A2), (A1′), (A2′) (ACCEPTED in M149 REVIEW, with a
     Singular second engine), M145's genuine-row corollary [9229f3d5], and M160's Lemma H'' [1ca70906], which uses
     $R_5$ as the scalar row where the lane uses $R_3$.
2. **Theorem B.1 (profile map).** $\det A=-\delta^8t^{-2}Da\,Db$. On $U^\circ=\{Da\,Db\ne0\}$, $Z(\kappa)$ is the
   fibre of $\Pi=(\Xi_4;M;\Xi_5)$ over $(h_{FFF};m;h_{FFFF})$.
   - Grade: **ACCEPTED** (exact; reproduced).
   - Not new in content: it is X73's cubic recovery [d5aef20e] (rank $3+1_{Da\ne0}+1_{Db\ne0}$; constancy of $\Phi$
     is equivalent to levels $\le5$), here in chart form with an explicit determinant.
3. **Theorem B.2-B.4 (count; exceptional set).** The incidence variety $\mathcal Z$ is irreducible of dimension 15
   and dominates $\mathbb C^{14}$, and $\Pi$ has generic rank 6. $\mathcal E_0=\{\kappa: Z(\kappa)$ has a component
   of dimension $\ge2\}$ lies in a closed, scaling-stable set of dimension $\le12$. For $\kappa\notin\mathcal E_0$,
   $Z(\kappa)$ is empty or a curve, so (T) holds there trivially.
   - I read the proof line by line. The stratification of $\{Da\,Db=0\}$, the Krull bound, the exact rank tests at
     rational points, and the Chevalley argument for $\dim\overline{\pi(Y)}\le\dim Y-2$ are all correct.
   - Grade: **ACCEPTED** (exact).
   - Scope: generic constants only. $\mathcal E_0$ is not computed, and for any given $\kappa$ (for example a physical
     one), "$\kappa\notin\mathcal E_0$" is an unperformed Gröbner computation (the lane's `zdim.py` did not finish in
     5 minutes). So B does (T)'s job at no specified $\kappa$.
   - B.2 is the brief writer's first test (rank 6), made into a theorem.
4. **Theorem C (isolation and finiteness equivalents of (T)).** For a smooth affine $X$, a derivation $D$ and finitely
   many $R_i$: (T) $\iff$ (C1) $\dim(Z_\infty\setminus\operatorname{Stat})\le1$ $\iff$ (C2) finitely many curves
   $\iff$ (C3) isolation $\iff$ (C4) rigidity. "Isolated $\Rightarrow$ algebraic" is added.
   - The proof is correct and elementary: minimal primes of a $D$-stable ideal are $D$-stable in characteristic 0,
     and Lemma 1 covers analytic curves. The hypotheses hold for the chart: $U$ is the complement of a hypersurface
     in $\mathbb C^7$, hence smooth affine, and the rows are regular on it.
   - Grade: **ACCEPTED**.
   - Superseded in content: on $U$ the list in (C2) is empty (Relation 1).
5. **Theorem D (fields) and Corollary D′.** (i), (ii) and (iv) do not use (T); (iii) and D′ do. The lane's labelling
   is accurate.
   - Grade: **ACCEPTED** for each part, as stated.
   - (iii) and the finiteness in D′ are superseded: there are no non-Killing realizations with $Q\ne0$, over
     $\mathbb C$ on the chart by Relation 1, and for real data at $h_F\ne0$ by [38754102].
   - The congruence statement in D′ is uniqueness for the ODE plus Part B, and does not need (T).
   - (ii) inherits B's scope: no specified $\kappa$.
6. **Theorem E (every level: one scalar plus the $W$-conditions; the divergence identity).** I read the proof line by
   line and it is correct. `level4_source_check.py` reproduces.
   - Grade: **ACCEPTED**.
   - Mostly a rediscovery. The mechanism is the transport identity, M145 (4) = X60 (7) = X73's compatibility lemma,
     with M145's Lemmas L, K and (15) for all orders.
   - The exact form (DI) with $\varepsilon_W=1/W-1/w$, and E.3, are small new variants.
   - The lane itself says the chart form at orders $\ge6$ is unchecked (§5 item 4).
7. **Theorem F (generic Killing data are rigid at level 5).** $\mathcal K$ is irreducible of dimension 10. At generic
   points: F.1, $\Lambda$ is invertible and $[d\Xi_4\Lambda^k]_{k<7}$ has rank 7; F.2, $V(D^kR_i)$ is smooth of
   dimension 10 at $(p,\kappa)$, so it equals $\mathcal K$ nearby.
   - The logic is correct; it is a rank computation at a random rational point plus semicontinuity.
   - Reproduced at seeds 1 and 5, and re-derived at seed 1 with Singular on the chart rows and my own ranks.
   - Grade: **ACCEPTED**.
   - Same kind of statement as M126 Theorem 5 [07a01a20], which is at the 11-jet near nondegenerate Killing jets.
     The set conclusion follows from Relation 1.
8. **Theorem G.1, G.2 (local form at a constant solution; reversing symmetry).** G.1: at a stationary point,
   $T_pZ_\infty$ is the largest $\Lambda$-invariant subspace of $\bigcap_{i\le3}\ker dR_i$. G.2: for symmetric
   constants, $\theta$ reverses $D$ and $\Lambda$ anticommutes with $\Theta$.
   - Both are correct. G.1 follows from $d(D^kf)(p)=df(p)\Lambda^k$ at $D(p)=0$ together with Theorem A.
   - Grade: **ACCEPTED**.
   - The parity is known in substance (M128 [fa5003f0], M140 [c1e7083a], M149 Lemma 9a and verdict 10).
9. **Theorem G.3 (certified resonant data; (T₁) false).** At a real, symmetric, axisymmetric Killing datum $p^*$ in
   $U$ ($Q\ne0$; in real form $t=1$, $\delta=-0.72729i$, $h_F=+0.1322$), and at 15 helical points of a curve through
   it, $\dim T_pZ_\infty=2$, spanned by an oscillating pair $\pm i\omega$ ($\omega=0.51260\ldots$ at $p^*$).
   - Evidence:
     - The Krawczyk test (code read line by line; exact rational coefficients; `mpmath.iv`, 60 digits) puts a unique
       solution of the seven equations (E) in a box of radius $10^{-30}$.
     - An interval $5\times5$ minor gives rank $\ge5$, and parity plus the $R_7$ relation give $T_p\supseteq$ the
       two eigenvectors.
     - Independently, I re-derived (E) from the jet form of the rows in Singular: exactly equal to the lane's (E) at
       five random rational points. I re-evaluated the datum at 40 digits: same spectrum, same 2-dimensional
       kernel, rows annihilating the mode.
   - Grade: **ACCEPTED** (exact certificate, re-derived independently).
   - The helical points have $h_F=+0.1306$ in real form at $\delta=1$. The other 14 do not print $h_F$.
   - "$p^*$ is the zero-torsion point of the curve" is numerical (the torsion changes sign between
     $\delta=(19/20)^7$ and $(19/20)^8$): CLAIM.
   - **My addition (numerical, CLAIM).** At $p^*$, with $\kappa^*$ fixed, the restricted Hessians of the combinations
     of $D^kR_i$ ($i\le3$, $k\le K$) whose linear part vanishes span all of $\operatorname{Sym}^2T_p^*$, for every
     $K\ge2$. The smallest singular value is 0.03-0.04, against noise of $10^{-40}$. Hence $\mathfrak m_p^2\subset
     I_p$ (Nakayama), and $\mathcal O_p/I_p\cong\mathbb C[x_1,x_2]/(x_1,x_2)^2$, a fat point of length 3. Each of the
     three frequency components ($x_1^2$, $x_1x_2$, $x_2^2$, weights $2\lambda,0,-2\lambda$) is killed separately
     (`review/indep/fatpoint.txt`).
10. **Theorem G.4 (no invariant surface through $p^*$).** $D''(p^*)[e_1,e_2]\notin\operatorname{Im}\Lambda$, which
    is certified by $\Omega\neq0$ in interval arithmetic and by my own left-null-vector test.
    - The proof is correct: a surface tangent to $T_p$ must solve the second-order invariance equation at frequency 0.
    - Grade: **ACCEPTED**.
11. **Theorem G.5 (second-order rigidity, constants free).** Hypotheses: $\dim T_p=2$, $\lambda_1=-\lambda_2\neq0$,
    $\pm2\lambda$ not eigenvalues, and some $\rho_1(R_i)$ and some $\rho_2(R_{i'})$ nonzero. Conclusion: near
    $(p,\kappa)$ in $U\times\mathbb C^{14}$ the invariant locus is $\mathcal K$, as a set.
    - I read the proof (§3.7) line by line and it is correct. The hypotheses at $p^*$ and at the helical datum are
      certified; at $p^*$ I re-derived them ($\det(\Lambda\mp2\lambda)=\pm0.788$; all eight $\rho\neq0$, equal to
      the lane's).
    - Grade: **ACCEPTED**.
    - The conclusion "$Z_\infty=\mathcal K$ near $(p^*,\kappa^*)$" is right as a statement about sets; the scheme is
      not reduced, which the lane says. It is the method of M149 Proposition 10 [ad3f9f88] (real bounded solutions,
      fixed constants), extended to complex solutions with the constants free.
    - The set conclusion also follows globally from Relation 1. What is new is a local proof that does not go
      through (T), at data where the first-order mechanism of F fails.
12. **Theorem G.6 (one surviving mode: a dichotomy).** The proof is correct (Section 3.7, the same expansion).
    - Grade: **ACCEPTED** as a general statement.
    - The examples (existence of one-mode data, real ones included, and nonzero $r_{i,2}$ at them) are floating
      point: CLAIM (numerical).
    - By Relation 1 the first alternative never occurs on $U$: it would be a nonconstant solution in $Z$.
13. **The one-mode continuation (§6; `onemode_curve_c` v3/v4, `onemode_curve_fit`).** This run looked for a point
    with all $r_{i,2}=0$, the codimension-4 locus where order three would decide.
    - v3 phase 0.9 stopped at the time limit at $|s|=0.0056$. v4 stopped at the time limit at $|s|=0.0052$, after
      steps had collapsed below $10^{-4}$. Phase 0.4 failed at $|s|\approx0.07$. v1/v2 are invalid
      (non-holomorphic normalisation, as the lane says).
    - Unfinished, **not a result**. The "branch running to infinity" reading and the fits are heuristic, and the lane
      says so.
    - Relation 1 does not settle this search, because a point with $r_{i,2}=0$ is not a solution. It does settle
      that some $r_{i,k}\ne0$ at every one-mode datum.
14. **§4 ("why it holds") and the flat-metric dictionary.** The level counting and the "first-order arguments" thesis
    are heuristic.
    - The flat-metric picture is a rediscovery (X77, M139, X80; the area condition [d1f7594a]).
    - The lane says the dictionary from $Z_\infty$ to jets of metrics is unproved (§5 item 6): not graded.

## Errors and overstatements

None of these is a mathematical error in a proof. Most come from the information the brief withheld.

1. `result.md` l. 5-9, l. 143-145, Theorem D (iii), Corollary D′ (l. 168-172): "finitely many nonconstant solutions
   up to shifts"; "a profile has only finitely many non-Killing realizations".
   - These are true but vacuous. On $U$, over $\mathbb C$, at every $\delta\ne0$ there are none (Relation 1), and
     for real data at $h_F\ne0$ none by [38754102].
   - Correct statement: (T\*) above, "every solution of the fifth-order system on $U$ is constant".
2. l. 27-30, l. 229-231, l. 310 ("(T₁′) is open"), §5 item 2b (l. 941-946): (T₁′) is not open relative to the
   repository. $Z_\infty(\kappa)\setminus\operatorname{Stat}=\emptyset$ on $U$, so it holds vacuously. Its only proof
   goes through (T), so it is no independent route.
3. l. 33-34 and §4 l. 871 ("a uniform first-order argument cannot work"): this needs the qualifier "over all of
   $Z_\infty$, stationary points included". The lane itself qualifies it at l. 27-30 and l. 891-893.
   - Since $Z_\infty\subset\operatorname{Stat}$ on $U$, every failure of first-order rigidity is necessarily at
     stationary points, and (T₁′) has no test points at all.
   - Precise reading: an argument that bounds the Zariski tangent spaces of the scheme $V(D^kR_i)$ fails. An
     argument working with the radical (valuations, as the actual proof does) is not touched.
4. §5 item 2a (l. 936-938) and §6 (l. 1014): "near every Killing datum all solutions of the fifth-order system are
   constant" is called open, and a "local hidden-symmetry theorem at fifth order" is proposed as a goal. Both hold
   globally on $U$ by Relation 1. What is open is a proof of them that does not use (T).
5. l. 80 and l. 12-13 ("(T) is trivial off a set of codimension 2"): this is accurate, but the set is not computed
   and may well be empty (Open question 1). The conceptual part is generic only. The §2 table (l. 303) "proves (T)
   for $\kappa\notin\mathcal E_0$" is correct with that proviso.
6. l. 293-294 ("Such data exist, also real ones, and at the examples computed the second alternative holds"): the
   evidence is floating point; it should say "numerically".

## Relation to the graph

1. **The clean form is already proved.** Complex (R5) on $KK̄QQ̄\neq0$ is recorded inside 4033d044's "Missing" note
   (round 17), composed from (T) [a6f912ca] (with [a282cf5c], [30ee138c]), (R5) for algebraic orbits [c398917b] and
   constant curvature [90f798f4]. Through the dictionary (`statements/T_level5.dictionary.md`, whose rows were
   checked coefficient by coefficient in X88's review), this is $Z_\infty(\kappa)\subset\operatorname{Stat}$ on $U$.
   It is the "not ugly" statement the user asked for, and it deserves its own entry. Proposed text:

   > **(T\*) on the level-5 chart: every invariant subvariety of the eight-row locus is stationary.** Fix complex
   > constants with $\delta\ne0$ (no condition on $h_F$). Every irreducible $D$-invariant $S\subset Z(\kappa)\subset U$
   > consists of zeros of $D$. Equivalently $Z_\infty(\kappa)\subset\operatorname{Stat}$; equivalently, every
   > holomorphic solution of $P'=D(P)$ with values in $Z(\kappa)$ is constant ("the fifth-order conditions force a
   > Killing field on $KK̄QQ̄\ne0$"); equivalently, $D t,\dots,D\eta\in\sqrt{(D^kR_i)}$.
   > Status: proved (composition). Dimension $\ge2$ by (T) [a6f912ca]; dimension 1 by (R5) for algebraic orbits
   > [c398917b] (complex, $k\not\equiv0$); constant $t$ by [90f798f4]. Parts: (T), [c398917b], [90f798f4].
   > Reformulations: M163 Theorem C ((T) alone $\iff$ (C1)-(C4); (T\*) $\iff$ (C2) with no curves). Local
   > independent proofs near Killing data: M163 Theorems F, G.5.

   Side note: `statements/N_proof_nodes.md` l. 184 still says "At $h_F=0$, (T\*) is *open*", which has been stale
   since round 17.
2. **Theorem B, new as a statement about $Z(\kappa)$.** Proposed text:

   > **The level-5 locus is a fibre of a rank-6 profile map, and a curve off codimension 2 (M163 Theorem B).** On
   > $U$, with $\delta\ne0$: $\det A=-\delta^8t^{-2}Da\,Db$, where $A$ is the coefficient matrix of
   > $(m_{FFF},\dots,m_{GGG})$ in $(R_1,R_2,DR_1,DR_2)$. On $Da\,Db\ne0$, $Z(\kappa)$ is the fibre of
   > $\Pi=(\Xi_4,M,\Xi_5)$ over $(h_{FFF},m,h_{FFFF})$. The incidence variety is irreducible of dimension 15 and
   > dominates the 14 constants, and $\Pi$ has generic rank 6. The set $\mathcal E_0$ of $\kappa$ at which $Z(\kappa)$
   > has a component of dimension $\ge2$ lies in a scaling-stable closed set of dimension $\le12$; off $\mathcal E_0$,
   > $Z(\kappa)$ is empty or a curve, and (T) holds by dimension. Exact, ACCEPTED (M163 REVIEW, verdicts 2-3).
   > $\mathcal E_0$ is not computed.

   Compare X73 Proposition 3 [145cd31a], accepted in outline. It says that the upper values supporting orbits whose
   closure has dimension $\ge2$ have closure of dimension $\le3$ at fixed lower constants. That is a sharper count
   for (T)'s purpose, but it concerns orbits, not $Z$ itself. B.1 is [d5aef20e] in chart form.
3. **Theorem G, new.** It is the $Q\neq0$, $h_F>0$, certified counterpart of M149's exact $Q=0$, $h_F<0$ helices
   [bf6c8cd9] and of its numerical helices A, B, C (M149 verdict 7). Proposed text:

   > **Resonant Killing data on the level-5 chart: the linearised fifth-order system is not rigid, the second order
   > is (M163 Theorem G).** There are real constants with
   > $\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$ and $\delta\ne0$, and a real stellarator-symmetric Killing datum $p^*\in U$
   > ($Q\ne0$; axisymmetric, a Killing circle; in real form $t=1$, $\delta=-0.727286667714\ldots i$,
   > $\omega_F=4.29036439513\ldots$, $\ell_{GG}=-3.885960254\ldots$, $m_{FGG}=19.3876937188\ldots$,
   > $h_F=0.1322\ldots$), such that $\dim T_{p^*}V(D^kR_i)=2$. The tangent space is spanned by an oscillating mode
   > pair $\pm0.512601699672\ldots i$ invisible to all eight rows. The same holds at 15 certified points of a curve
   > of helical symmetric Killing data (one: frequency $0.767048742823\ldots$, torsion $\pm0.1194$, $h_F=0.1306$).
   > At $p^*$ and at that helical point, the second-order numbers $\Omega$ and $\rho_j(R_i)$ ($j=1,2$, $i\le3$) are
   > nonzero and $\pm2\lambda\notin\operatorname{spec}\Lambda$ ($\Omega\ne0$ and all $\rho\ne0$ also at the other 14
   > points; $\det(\Lambda\mp2\lambda)$ is not printed there). Hence no invariant surface passes through $p^*$, and
   > near $(p^*,\kappa^*)$ in $U\times\mathbb C^{14}$ the invariant locus is the Killing family as a set; it is not
   > reduced as a scheme. Exact (Krawczyk certificate, interval minors), ACCEPTED; the equations (E) and the datum
   > were re-derived independently from the jet form of the rows (M163 REVIEW, verdicts 9-11). Numerically (CLAIM,
   > referee): at fixed $\kappa^*$ the scheme at $p^*$ is $\mathbb C[x_1,x_2]/(x_1,x_2)^2$.

   Possible place: next to [bf6c8cd9] and [ad3f9f88] under (R4), (R5). The axisymmetric datum is a Killing circle
   with $h_F>0$, the class to which [f27f23fa] reduces closed axes. It is stellarator symmetric, so it is outside
   the nondegenerate set of M126 Theorem 5 [07a01a20], consistent with that fact.
4. **Theorem F.** Proposed as evidence under [07a01a20]: "At level 5 already, generic Killing data on the chart are
   rigid: $d\Xi_4$ observes $\Lambda$ (rank 7), and $V(D^kR_i)$ is smooth of dimension 10 = $\dim\mathcal K$ in
   $U\times\mathbb C^{14}$ (M163 Theorem F; exact, ACCEPTED, second engine at one seed)."
5. **M161's open question [79b92cce]** (is $Da\cdot D(a+\delta t)$ in $I_\infty$ to the first power?). The certified
   data are real level-5 degenerate helices with $w_0h_F\ne0$ whose centre mode is invisible to the rows. This is the
   local situation M161 asked about, now certified on the chart (M149 had it at $Q=0$, and numerically at $Q\ne0$).
   - My fat-point computation (verdict 9) gives $\mathfrak m_{p^*}^2\subset I_{p^*}$, so $Da\cdot Db\in I_{p^*}$
     locally.
   - These points are therefore no counterexample to the first power. The global question stays open.
   - M161's lemma (with $J$ invertible) does not apply here, since $\Lambda$ has the eigenvalue 0 at every
     symmetric datum.
   - Proposed evidence line for 79b92cce: "At M163's certified resonant Killing datum (real, axisymmetric,
     $h_F\ne0$) the local ring of $V(D^kR_i)$ at fixed constants is $\mathbb C[x_1,x_2]/(x_1,x_2)^2$, so $Da\,Db$ is
     in the local ideal to the first power (numerical, 40 digits; M163 REVIEW, verdict 9)."
6. Theorems A and E are already in the graph ([9229f3d5], [1ca70906]; the transport identity of M145/X60/X73).
   Theorem C is a reformulation; it belongs in a note on (T) [a6f912ca], not in its own fact.

## Open questions

1. **(T⁰): is $\mathcal E_0$ empty?** That is, is $Z(\kappa)$ empty or a curve for every $\kappa$ with $\delta\ne0$?
   - If yes, (T) follows from Theorems A and B alone, with no case tree.
   - At a given $\kappa$ this is one elimination in 7 variables, with $R_0$ monic of degree 2 in $\eta$, and $R_3$,
     $DR_1$, $DR_2$ monic of degree 3.
   - In general it is the jump locus of $\Pi$: the $6\times6$ minors of $J_P$ on $\mathcal Z\cong\mathcal B$.
   - No evidence either way.
2. **The resonant locus.** Where is $\dim T_pZ_\infty\ge2$ on $\mathcal K$, in the symmetric family and in general?
   Do $\Omega$ or the $\rho_j(R_i)$ vanish on it? In the symmetric case this is seven polynomial equations of degree
   $\le10$ in seven unknowns.
3. **Reducedness.** Is $V(D^kR_i)$ at fixed $\kappa$ ever non-reduced at a point where $\mathfrak m^2\not\subset I$?
   Such a point is the only place where M161's first power [79b92cce] can fail locally at a Killing point, since $Da$
   and $Db$ both vanish on $\operatorname{Stat}$. Is the length of the fat point bounded on $\mathcal K$?
4. **A proof of (T\*) without (T).** Theorems F and G.5 prove (T\*) locally near generic and near the certified
   resonant Killing data. Could a global proof be assembled from local ones? That would need properness: nonconstant
   solutions accumulating at no Killing datum must be excluded at infinity, which is where the valuation casework
   of the actual proof lives.

## What it answers

The user asked for a not-ugly statement similar to or more general than (T), with a conceptual proof, or else
"irreducibly computational, and why".

- **Statement.** The lane gives correct equivalents (Theorem C) and a correct generic reason (Theorem B). The best
  statement in its direction, (T\*) = "every solution of the fifth-order system on the chart is constant", is
  stronger, readable, and already proved in the repository. The lane's Theorem C plus Relation 1 is exactly the
  bridge between (T) and (T\*): (T\*) is (C2) with no curves.
- **Conceptual proof.** Only at generic constants: a dimension count, B.3. There is no conceptual proof on
  $\mathcal E_0$, and the lane says so.
- **"Irreducibly computational, and why".** Not settled, but with precise obstacles: the uncomputed jump locus
  $\mathcal E_0$, and Theorem G. The genuine insight is G: the invariant scheme is not reduced at certified real
  Killing data on the chart, and there the answer is decided by explicit second-order numbers, not by counts. This
  rules out tangent-space arguments over all of $Z_\infty$. It does not rule out arguments through the radical.
- **Premise check.** The brief (and the dictionary, which I checked) poses (T) faithfully. It defines "(T)'s job" as
  orbit closures of dimension $\le1$, as M142/M147 use it. It withholds every route to (T) and, implicitly, the fact
  that the solution set on $U$ is empty. As a result:
  - the lane's headline (finitely many nonconstant solutions) is weaker than what is known;
  - its §5 items 2a/2b and the one-mode search for a first alternative of G.6 were aimed at questions the repository
    has settled.
  
  For a readability question, the brief should have stated (T\*) and asked for a conceptual proof of (T\*) or of
  (T). Withholding "there are no solutions at all" removed the one fact that makes the statement beautiful.
- **For the equilibrium problem.** No change: (N) is proved, and nothing here bears on a graph grade. Two things
  matter for round 18's aim (a more conceptual proof):
  - B shows that the generic case of (T) needs no casework;
  - G shows that a uniform first-order rigidity argument over all of $Z_\infty$ cannot replace the casework, even
    near Killing circles with $h_F>0$, the very configuration to which (N) reduces closed axes.

## Tools and techniques

- **Profile-map / incidence-variety count** (Theorem B and its general form). If the conditions through a level
  determine exactly $\dim U-1$ constants as functions on the chart, and one fibre has a 1-dimensional tangent space,
  then the exceptional constants have codimension $\ge2$. It is reusable at level 6 (where the profile map is
  generically injective) and for the stellarator-symmetric section.
- **Certified resonant Killing data.** A symmetric ansatz reduces "$\dim T_p\ge2$" to seven equations in seven
  unknowns, which are then certified by Krawczyk with exact rational coefficients (`resonant_exact.py`,
  `resonant_family.py`). It gives exact test points for any claimed first-order argument.
- **Second-order rigidity with the constants free** (G.5, and the general expansion in the amplitudes of the
  surviving modes sorted by frequency, §3.7). It extends M149 Proposition 10 to complex solutions and varying
  constants.
- **Fat-point check** (mine, `review/indep/fatpoint.py`). Hessians of $D^kR_i$ at a zero of $D$ by the recursion
  $H_{Df}=\sum_m(\partial_mf)H_{D_m}+\Lambda^\top H_f+H_f\Lambda$. A rank test on $\operatorname{Sym}^2T_p^*$ then
  decides $\mathfrak m^2\subset I_p$. It is cheap, and it is the natural local test for first-power questions like
  [79b92cce].

## Important

1. **Record (T\*) as a fact** (Relation 1, proposed text). It is the not-ugly answer to the user's question, it is
   already proved by composition, and at present it exists only inside 4033d044's "Missing" note.
   `statements/N_proof_nodes.md` l. 184 calls it open at $h_F=0$, which is stale.
2. **Do not enter (T₁′) or "near every Killing datum all solutions are constant" as open facts** (Errors 2, 4).
   Relative to the repository both hold.
3. **Files cited as evidence must go into git with the merge.** Nothing in `swarm/M163/lane/` or
   `swarm/M163/review/` is tracked yet. For the lane, `result.md`, `NOTES.md`, `work/*.py` and `work/out/*.txt`
   are cited (all under 2 MB; `rows/rows_chart.txt` is 1.3 MB). Leave out the `__pycache__` directories, `pts_1_6.pkl`
   and the `.npy` caches: they are exploratory and regenerable, and no accepted result depends on them. The review
   files total 292 KB.

## Next steps

1. **Compute $\mathcal E_0$** (Open question 1), on the cluster if needed. Start with $\dim V(R_0,R_1,R_2,R_3,DR_1,
   DR_2)$ at random $\kappa$ mod $p$ with an elimination adapted to the monic structure (eliminate $\eta$ with $R_0$,
   then $u,v$). Then the $6\times6$ minors of $J_P$ on $\mathcal Z$. If $\mathcal E_0=\emptyset$, (T) has a
   case-free proof, a direct gain for round 18's aim.
2. **A lane on "(T\*) by local-to-global"** (Open question 4). Theorems F and G.5 cover neighbourhoods of the Killing
   family. What remains is compactness at the boundary of $U$ and at infinity, which is where the actual proof's
   casework sits. Such a lane would show whether that casework is essential.
3. **Map the resonant locus** (Open question 2), and check M149's helices A, B, C with the lane's certificate code.
   This turns M149 verdict 7 into exact facts.
4. **Settle [79b92cce] at the certified data exactly.** Interval-certify my fat-point rank at $p^*$, cheap with the
   lane's Krawczyk box. Then look for Killing data where $\mathfrak m^2\not\subset I_p$ (Open question 3).
