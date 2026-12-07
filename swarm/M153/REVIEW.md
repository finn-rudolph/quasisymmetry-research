# Review of M153: scoping a formalization of the proof of (N) (7 Dec 2026)

Referee of lane M153 (Claude Opus 5.5), cores 8-13. I read `BRIEF.md`, `BRIEF_NOTES.md` with the brief writer's
scripts (`brief/gcd_modp.*`, `brief/gcd_cert_size.*`, `brief/closure_post_round.*`), `result.md`, `NOTES.md`, all of
`scoping.tex`, `graph.py`/`graph.txt` (and `graph.json` for the nodes below), `modchain.py`/`modchain.txt`. Against the
sources I read:
- M147 `composition.tex` (all) and `REVIEW.md` (verdicts, open question 1, next steps 3);
- `statements/N_proof_nodes.md` Secs. 1, 2, 5;
- M152 `lemma.md` Secs. 6-8, `result.md` (alt. 2), `gen/curve_ii.py` (`nonzero_branch_resultants`);
- M145 `hierarchy.md` l. 207, X89 `REVIEW.md` (certificate table), X78 `REVIEW.md` l. 1538-1546;
- for the corrections: `knowledge/graph/0e11e0c0.md`, `knowledge/graph/a282cf5c.md` and `1acb4528.md` (depends_on),
  X84 `algebraic_centre.md` l. 1-12 and 45-62, X84 `REVIEW.md` l. 52-66, 80-86, 218-226, X73 `one_slope.md` (head),
  X78 `logarithmic_unbounded.md` l. 38-48, X78 `stationary_wall.md` l. 1-5, 23, 51, X83 `tree.md`, `result.md`,
  X84 `position_infinity.txt`;
- mathlib4 master `d22dddb` (7 Dec 2026, a few hours after M153's `e4b540f`), shallow clone, by grep; the external
  items on the web.

**Summary.**
- **Finding 1 (the guarded modular route for M152's hardest closing) holds, and I reproduced it with my own code**
  (own parser, Sylvester matrices, modular determinants, interpolation and CRT; no flint resultant). It does **not**
  contradict the brief writer's measurement. The brief writer's gcd-mod-p argument is right for an *exactly known*
  pair. What fails is the extrapolation in `BRIEF_NOTES.md`, that an *a priori* degree bound would do and only
  $R_i \bmod p$ is needed. I add a stronger fact: random coefficients on the same supports reach the Sylvester
  bounds exactly. So the degree drop is specific to the coefficients, and **no bound that depends only on the supports
  can serve as the guard**. Routes A and B are sound. I ran B myself.
- **The library map is accurate** on the 30 declaration names I checked, and all its "missing" claims are confirmed.
  One understatement: places of one-variable function fields are partly present (L-CURVEF is "partial", not
  "missing").
- **The analyticity-free, ψ-free top layer (finding 3) is correct.** I re-derived (a) and (b) line by line. It
  removes analyticity from the top layer: no analytic continuation along Γ, no analytic ODE solutions, no analyticity
  of $P$ or $Q$. It does not remove *harmonic regularity*. (N) is stated for $C^2$ fields, so $C^2\Rightarrow C^k$
  (Weyl's lemma) is still needed, unless (N) is stated for $C^k$ fields. M153 says so. Missing: the inputs
  (C1)-(C3), (C5), (C6) must be restated for $C^k$ jets with an explicit $k$. Their proofs are jet computations, but
  this is not written. Grade: accepted in outline.
- **The size estimates are heuristics, labelled as such.** The graph matches the round's proof. I found one missing
  direct edge ([90f798f4] into (T)) and two bookkeeping slips. Weyl's lemma, which (N) as stated needs, is in no total.
- **All four corrections are right**, including the C8 one, which M153 had not checked. I also confirmed the C8
  pruning that M153 leaves implicit.

## Reproduction (this review)

Runs through `SW_CORES=8-13 SW_MEM_GB=2 swarm/sw run M153 ...`. Input: `scratch/M152/nz_resV.pkl` (M152's
regenerable intermediate $RV_k$, sha256 `3e29d24cc6c1eb56...f3c6`; not in git, as it should be; `modchain.txt` does
not record the hash, so it is recorded here).

| Command | Result | Time |
|---|---|---|
| `review/modguard_check.py scratch/M152/nz_resV.pkl --crt` (own code) | $B_k$: 192/322/480 terms, $U$-degrees 22/25/30, $W_0$-degrees 9/14/18 (as M153); assignment bounds 445/2 and 554/3 (as M153); $\bar R_i$ at 6 primes: degree 413/516, order 5/7; random coefficients on the same supports (3 trials): degree 445/554, order 2/3, so the bounds **are** the generic values; exact $R_i$ by CRT (229 and 284 primes $<2^{31}$, Hadamard 7077 and 8794 bits): degree 413/516, order 5/7, 4678/5945-bit coefficients (as M153's flint run); exact guards hold at 65521 and $2^{31}-1$, gcd of $R_i/W_0^{\mathrm{ord}}$ mod $p$ is 1; the brief writer's pair `nz_RU.pkl` (degrees 434/543, order 0) contains $R_1/W_0^5$ resp. $R_2/W_0^7$ as a factor (gcd degree 408 resp. 509) | 275 s (`review/modguard_check.txt`) |
| copy of `modchain.py scratch/M152/nz_resV.pkl --exact --eval` | identical to `modchain.txt` up to timings (`review/modchain_rerun.txt`) | 136 s |
| mathlib grep, web | `review/mathlib_check.txt` | |
| `pdflatex scoping.tex` (in my scratchpad; PDF not committed) | compiles, 13 pages | |

## Verdicts

1. **Target graph** (`graph.json`: 63 nodes = 44 proof + 18 library + the goal; 92 + 72 edges; scoping Sec. 1).
   **Accepted in outline** (a scoping artefact; completeness is heuristic, as M153 says).
   - Checked: the graph carries all 18 non-tool facts of the brief's 20-fact closure; the choices (rows form, M148,
     four rows plus (16), X89) agree with M147 REVIEW, M148 REVIEW, X89 REVIEW and M145 REVIEW Errors 2; the five
     $\sigma$-classes (3795 terms) agree with M145 `hierarchy.md` l. 207; X89's machine steps agree with X89 REVIEW's
     certificate table; SURF correctly has no X88 (I) premise, since X84's referee removed the position-dimension
     input (X84 REVIEW l. 83-86).
   - **Missing edge:** [90f798f4] (KIL) is a direct premise of (T) [a282cf5c] (the case $t$ constant on $S$). In the
     graph, C4 reaches KIL only through SURF. Today's closure is unchanged, but if M146-a replaces SURF, KIL would
     wrongly drop out of C4's closure.
   - **The C8 pruning** (scoping Sec. 1.1: C8 is not needed). This is correct. [1acb4528] as stated uses C8 (its
     verdict: "Inputs: X78 5(b) ... and C8"). But [0e11e0c0](i) applies X83 only at the generic prime over $t=0$ of
     the $(t,x)$-projection. There the residue of $x$ is transcendental, so the constant-centre case that C8 excludes
     cannot occur. For (N), [1acb4528] is needed only for primes with a non-constant centre residue. That scope
     should be written into the graph (see Relation to the graph).
2. **Size** (scoping Sec. 2, `graph.txt`): 70-167k Lean lines restated, 93-233k as written, 3-15 person-years.
   **Heuristic** (as labelled).
   - The basis, 1-3 Lean lines per word of proof text, is plausible for dense research text: about 30-90 characters
     of Lean per word, a de Bruijn factor of roughly 5-15. It is not calibrated on any node of this proof.
   - The upper end in person-years is about 16-18, not 15: 167k lines at 200 lines/week.
   - L-REG (Weyl's lemma, 3-6k) is attached to no node, so it is in neither total. For (N) with its $C^2$ hypothesis,
     add it. "As written" already uses the restated top layer (L-ANA is excluded too), so "as written" refers only to
     the surface leaves.
   - Next grade: a calibration. Formalize one node (F1 or TRI, see Next steps) and measure lines per word.
3. **Library map** (scoping Sec. 2.2). **ACCEPTED as a survey.**
   - I checked 30 names in mathlib master `d22dddb`; all exist as claimed (`review/mathlib_check.txt`):
     - the inverse and implicit function theorems: `HasStrictFDerivAt`/`ContDiffAt.toOpenPartialHomeomorph`,
       `ImplicitFunctionData.contDiffAt_implicitFunction`;
     - ODEs: `IsPicardLindelof`, `ODE_solution_unique*`, `gronwallBound`;
     - curves: `naturalParameterization`, `HasUnitSpeedOn`;
     - harmonic functions: `HarmonicAt.analyticAt`, only on $\mathbb C$;
     - the Nullstellensatz and dimension: `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`,
       `isJacobsonRing_localization`, `Algebra.trdeg`, `exists_finite_inj_algHom_of_fg`;
     - derivations: `Derivation.liftOfSurjective`, `Differential.uniqueDifferentialAlgebraFiniteDimensional`;
     - valuations: `LocalSubring.exists_le_valuationSubring`, `AlgebraicGeometry.Scheme.ord`;
     - complete local rings: `PowerSeries.exists_isWeierstrassFactorization`, `IsAdicComplete.henselianRing`;
     - schemes: `IsFinite.of_isProper_of_locallyQuasiFinite`;
     - resultants: `resultant_eq_zero_iff`, `exists_mul_add_mul_eq_C_resultant`;
     - vector fields: `VectorField.lieBracket`.
   - The Poincaré lemma for 1-forms on convex sets is present
     (`Mathlib/MeasureTheory/Integral/CurveIntegral/Poincare.lean`).
   - Confirmed missing:
     - Frenet frames, curvature and torsion;
     - Puiseux series and Newton polygons;
     - Weyl's lemma;
     - harmonic implies analytic on $\mathbb R^n$;
     - analytic ODE solutions (explicit TODO, `PicardLindelof.lean` l. 546);
     - Hilbert polynomials of graded modules (TODO);
     - $\dim=\operatorname{trdeg}$.
   - **Understatement:** L-CURVEF is marked missing. But `FunctionField.ringOfIntegers` has an `IsDedekindDomain`
     instance (separable case, hence characteristic 0), and with `IsDedekindDomain.HeightOneSpectrum.valuation` it
     gives the finite places of a one-variable function field over $F(X)$, and lying-over. So "a nonconstant element
     has a pole" is close to present (take $X=1/t$). The expansion $\mathcal O_v\to\mathbb C[[p]]$ is what is
     missing. L-CURVEF should be "partial", perhaps 1-3k lines.
   - The external items exist as cited (web):
     - arXiv 2604.13514 and 2602.12772;
     - the three GitHub repositories;
     - the Zulip thread of 7-10 Jan 2026: several hundred KB of certificates, stack overflow in `linear_combination`
       and in a hand-written kernel-reduced checker, `native_decide` with a 3-minute build;
     - AFP `Formal_Puiseux_Series`, 17 Feb 2021. M153's date is right; the brief notes' "Feb 2026" is wrong.
4. **Modular guard measurement on M152's alt.-2 closing, branch $W_0\ne0$, $q\ne0$** (`modchain.py`, scoping
   Sec. 3.2). **ACCEPTED.** Reproduced with an independent implementation (table above). Copy rerun: see the table.
   - Exact statement:
     - the inputs $B_k=RV_k/q^j$ have the sizes above;
     - $R_1=\operatorname{Res}_U(B_{3P},B_{34})$ and $R_2=\operatorname{Res}_U(B_{3P},B_{45})$ (formal $U$-degrees)
       have degree 413 and 516, order 5 and 7 at $W_0=0$, and coefficients of 4678 and 5945 bits;
     - the Sylvester assignment bounds are 445/554 (degree) and 2/3 (order); the row-max bounds are 533/666;
     - so a modular check with these guards fails ($\gcd$ of the $W_0^{L}$-stripped reductions is $W_0^3$). M153 says
       "unsound"; strictly the check *fails*, and it would be unsound only if the guards were dropped.
   - **The stronger form (mine):** for random coefficients on the same supports, the resultants have exactly degree
     445/554 and order 2/3. So the drop to 413/5 and 516/7 comes from the actual coefficients. No support-based bound
     (Sylvester, weighted Sylvester, Newton polygon or mixed volume) can be attained. A $p$-adic reason that no
     one-prime check can work: a common root $w$ of $R_1,R_2$ with $v_p(w)\ne0$ reduces to $0$ or $\infty$, and
     $\bar R_1,\bar R_2$ share both. So the exact extreme coefficients are needed.
   - **Settling the "contradiction" with the brief.** The brief writer's pair `nz_RU.pkl` is the certified pair
     times extra factors of degree 26 and 34. On that pair, with its exact integers known, the argument "degree kept
     mod $p$ and gcd 1 mod $p$ imply gcd 1 over $\mathbb Q$" is correct and needs only a few bytes beyond the exact
     $R_i$. But the exact $R_i$ are the 0.6 MB that must be stored or recomputed. The sentence in `BRIEF_NOTES.md`
     ("The same argument with an a priori degree bound needs only $R_i\bmod p$ ... not the 4.9-Mbit integers") is
     false for this closing. The brief's 0.6 GB figure for Bézout cofactors is not in question.
   - **Routes.**
     - Route A is sound: a polynomial of degree $\le D$ is fixed by $D+1$ values, and the formal determinant commutes
       with evaluation. Its "about 40 s natively" is extrapolated from $w=1..5$, and the entries grow with $w$, so
       label it an estimate.
     - Route B is sound. I ran it in my own numpy code: 93 s + 164 s with 31-bit primes. M153's "about 13 s" with
       flint is a plausible estimate, not a run.
     - The recommendation (A for a kernel, B natively, and the exact degree and order as stored data) is right.
5. **Trust base classification** (scoping Sec. 3.1, counts 5/26/18/4/1). **Accepted in outline.**
   - Spot checks agree:
     - X89's certificate table;
     - the X75 `alt1_jets` complement (primary exact; second engine mod two primes; the referee's own exact `std`
       exceeded 1.5 GB, X78 REVIEW l. 1542-1546);
     - the census (inputs re-derived by X84's referee, the 2198 `std` runs in one engine, X84 REVIEW l. 17-19,
       67-69, 103-104).
   - The soundness rules stated are right:
     - a nonzero minor mod $p$ is a sound rank lower bound;
     - a modular unit ideal is not a certificate;
     - the census is sound in principle (degree $\le2197$, 2198 points).
   - The two format gaps (symbolic exponents; the census) are real.
   - The per-step classes of the surface leaves come from sub-agents. I did not check them all.
6. **Analyticity-free, ψ-free top layer** (scoping Sec. 5 item 4). **Accepted in outline** (re-derived by me).
   - (a) Choose a subarc $J$ with $I_J$ maximal ($\Lambda$ is Noetherian); then $I_{J'}=I_J$ for all $J'\subset J$,
     and $I_J$ is prime by the local argument given. $D$-stability needs only $P\in C^1$ and $P'=D(P)$. The Zariski
     closure of $P(J)$ is $V(I_J)$, so (C5)'s "algebraic orbit" is $\operatorname{trdeg}=1$. In each case of the
     trichotomy $P$ is constant on a subarc. For $\dim S=1$: (C5) gives $\kappa,\tau,c$ constant, then $x=2\Re c$,
     $y=\omega t$, $u=-v=2i\tau$, $\eta=0$.
   - (b) $\Omega=\{s:\ Q(s)\ne0,\ P\equiv P^*\text{ near }s\}$ is open. It is closed because $|Q|=|c^*|>0$ passes to
     limits, $P$ is continuous at the limit, $D(P^*)=0$, and $D$ is locally Lipschitz near $P^*$ ($t^*c^*d^*\ne0$).
     So either $Q\ne0$ on all of Γ and $P\equiv P^*$, or $Q\equiv0$ on Γ, and then (C6) holds on overlapping arcs.
     The endgame then needs only the Frenet frame of a closed $C^3$ curve.
   - Ellipticity: at $p\in\Gamma$, $\operatorname{Hess}\psi_p(v,w)=\langle D_v(\mathbf B\times\mathbf u)(p),w\rangle$,
     and both uses of ellipticity (M147 Prop. 3(c) and Prop. 5(c)) go through with $\alpha=(\mathbf B\times\mathbf
     u)\cdot d\mathbf x$ in place of $d\psi$. I checked both: $G=\alpha(Z)$; $D\alpha_p=\operatorname{diag}(h_F,-1)/w_0$
     pulled back.
   - **What it does and does not remove.** It removes:
     - analytic continuation along Γ;
     - analyticity of Γ, of $P$ and of $Q$;
     - Theorem 1(iii)'s analytic strain argument, which (N) does not need.
     It does not remove regularity. Every input is stated for analytic QS germs, so (C1)-(C3), (C5), (C6) must be
     restated for $C^k$ jets with an explicit $k$ (M153: "about 10"). Their proofs are finite-order jet identities,
     so this is expected, but it is not written. With (N)'s $C^2$ hypothesis, $C^2\Rightarrow C^k$ for harmonic $\mathbf
     B$ is still needed (L-REG). The saving is therefore the analytic-ODE theory and the analytic estimates beyond
     smoothness. It is real but modest: L-ANA 4-8k against L-REG 3-6k.
   - Next grade: write (a), (b), the ψ-free definition and the $C^k$ interface into M147's text, with the value of
     $k$, and have it refereed.
7. **Order and milestones** (scoping Sec. 4). **A recommendation; I agree.**
   - M1 (the top layer with (C1)-(C6) as axioms) is the right first milestone.
   - It can be smaller than 6.4-15k lines: state (C4) and (C5) for $D$-stable primes of $\Lambda$ with
     $\operatorname{trdeg}\ge2$ or $=1$. Then TRI needs neither the Nullstellensatz nor L-DIM (see Tools).
8. **Changes ranked by payoff** (scoping Sec. 5). **Recommendations.**
   - Items 1-3 and 6 follow from the findings.
   - Item 5 (valuations instead of compactifications in X88 (III) and M148 Prop. 1) is an untested proposal from a
     sub-agent: CLAIM.
9. **Where a counterexample could live** (scoping Sec. 6). **Accepted as a list.** It is consistent with the trust
   table and the spot checks above.
10. **Corrections** (result item 10). **All four confirmed.**
    - (1) `knowledge/graph/0e11e0c0.md` note (ii). In X84 the metric slopes are $x\pm\beta t$; $x_t/\beta=\pm1$ (a
      constant metric slope) is the one-slope case (`algebraic_centre.md` l. 7, X84 REVIEW l. 58). $x=k\pm i\beta t$
      is the constant family $r=\pm i$, excluded by the transverse determinant ($1565704557953024/27$, l. 54-57).
      The note conflates the two. The slip seems to come from the summary in X84 REVIEW l. 223.
    - (2) M152 `lemma.md` Sec. 6 ("Only [0d12eb98] 5(a) ... uses F") and the Sec. 8 table ("5(b), C8: E, G, R") are
      incomplete. X78 `logarithmic_unbounded.md` l. 43 (5(b)) and `stationary_wall.md` l. 23 and 51 (C8) both use
      the Taylor flow. **The C8 part, unchecked by M153, is confirmed.** Within (N) only 5(a) and 5(b) matter, since
      C8 is pruned (verdict 1).
    - (3) `swarm/X84/position_infinity.txt` (in git) reads "FAILED (timeout after 105 s (killed))". It is a
      timed-out run. The field it would print is checked only through the importing scripts (`position_samples.py`,
      `position_constant.py`).
    - (4) [8af2d63b] lives at $Q=\bar Q=0$. The chart $\Lambda$ inverts $c,d$, so this is true by definition, and C6
      needs rows at $Q=0$. That the other leaves compute on raw rows is the sub-agents' reading; I did not check it
      leaf by leaf.

## Errors and overstatements

- `scoping.tex` Sec. 3.2 and `result.md` item 4: the support for "It is not a Sylvester-structure effect: no
  weighting of $U$ beats the assignment bound" is not in `modchain.py`. The statement is true in a stronger form
  (verdict 4: generic coefficients reach the bounds); cite `review/modguard_check.txt`.
- `scoping.tex` Sec. 3.2: "So the cheap modular certificate is *not sound* here" should read: its guard conditions
  fail, so it certifies nothing; dropping the guards would be unsound.
- Route A "about 40 s" and Route B "about 13 s" (`result.md` item 4, scoping Sec. 0 and 3.2): the first is
  extrapolated from five small evaluation points, the second is not run. Label both "estimate".
- `result.md` item 2 and scoping Sec. 0: "3-15 person-years" should read "3-16 person-years" (167k lines at 200
  lines/week). Also, Weyl's lemma (L-REG, 3-6k) is in no total, though (N) as stated ($C^2$) needs it. This is either
  a missing node or a choice to state (N) for $C^k$ fields; say which.
- `scoping.tex` table "Proof nodes": HAN 3-8k, but `graph.json` has 4-9k.
- Library map, L-CURVEF: "missing" should be "partial" (verdict 3).
- `graph.py`: add C4 → uses KIL ([90f798f4] is a direct premise of [a282cf5c]).
- `modchain.txt`: the input `scratch/M152/nz_resV.pkl` is not in git (correctly), but its sha256 is not recorded (rule
  COMMON "Git"). It is `3e29d24cc6c1eb5637f755ab0d1dcb3ae9c95ec344c2410bd45f3f9598eff3c6`.
- `BRIEF_NOTES.md` (brief writer, not the lane), first-test item 4, last sentence ("The same argument with an a priori
  degree bound needs only $R_i\bmod p$"): false for this closing (verdict 4). The same notes date AFP
  `Formal_Puiseux_Series` to Feb 2026; it is Feb 2021.

## Relation to the graph

M153 is a scoping. It proves no new fact about the equilibrium problem. Proposed graph changes:

1. **Correct the note of [0e11e0c0]**, item (ii). Proposed text: "(ii) at the prime over $s=\infty$:
   $x_t/\beta=\pm1$ (a constant metric slope $x\pm\beta t$) is excluded by X73's complex one-slope theorem; otherwise
   the profile-free field forces the constant family $x=k\pm i\beta t$ ($r=\pm i$) or the moving family
   $(x-k)^2=\beta^2(t^2-4Ct-4C^2)$; (iii) a first transverse layer gives $b_C=0$ in both: $\beta C=0$ in the moving
   family, $\beta=0$ in the constant one (X84 `algebraic_centre.md` l. 7, 45-57)." Grade unchanged.
2. **New evidence on M152's certificate** (attach to M152's certificate fact, or to whatever fact the graph merge
   keeps for the format). Proposed text: "In `curve_ii_alt2.json`, branch $W_0\ne0$, $q\ne0$, the final eliminants
   $\operatorname{Res}_U(B_{3P},B_{34})$ and $\operatorname{Res}_U(B_{3P},B_{45})$ have exact degree 413 and 516,
   order 5 and 7 at $W_0=0$, and 4678- and 5945-bit coefficients. Their Sylvester bounds, 445/554 and 2/3, are the
   values for generic coefficients on the same supports. So a modular closing guarded by a priori bounds fails, and
   a sound modular closing needs the exact extreme coefficients: stored eliminants checked at $D+1$ integer points,
   or CRT to a Hadamard bound." Level exact; ACCEPTED (M153 `modchain.txt` with flint; referee
   `review/modguard_check.txt`, independent code with CRT).
3. **Scope note for [1acb4528] within (N)** (pruning (a) inside (T), M147 REVIEW open question 1, partial answer).
   Proposed text: "For (N), [1acb4528] is used only through [0e11e0c0](i), at the generic prime over $t=0$ of the
   $(t,x)$-projection, where the residue of $x$ is transcendental. The constant-centre input C8 (X78
   `stationary_wall.md`) is therefore not needed for (N)." Accepted in outline (M153 scoping Sec. 1.1; checked by
   the referee against X83 `tree.md` and the [0e11e0c0] note).
4. **Evidence note for [2f15dd88] (N) / M147's composition (optional; or wait until it is written).** "The composition
   needs no analyticity: subarc stabilization in the Noetherian ring $\Lambda$ gives the prime, and ODE uniqueness at
   the zero $P^*$ of $D$ gives global constancy. It then holds for $C^k$ pairs, given $C^k$ versions of (C1)-(C3),
   (C5), (C6), which are not written." Accepted in outline (M153 Sec. 5 item 4, re-derived by the referee).
5. **M152 `lemma.md`** is outside the graph. Its "which leaves use F" (Sec. 6, Sec. 8) should list 5(b) and C8. For
   M152 or the graph merge; M152 is running now.

## Open questions

1. Which $k$ makes (C1)-(C3), (C5), (C6) hold for $C^k$ pairs? Do their proofs use anything beyond finite jets?
   (M145's Theorem (H) is stated for formal expansions; M126's QS germ is analytic by definition.)
2. Can M152's last alt.-2 closing be replaced by eliminants whose degree and order are generic for their supports?
   Then a mod-$p$ check with support-based guards is a certificate, with nothing stored. Route C: smaller eliminants,
   as in the $W_0=0$ branch (degrees 10 and 32).
3. Lean kernel cost of reflective polynomial identities at $10^3$-$10^5$ terms, and of integer determinants of order
   about 50 with $10^4$-bit results (M153's P1, P3). This is the binding unknown for the certificate layer.
4. Does X88 (III) go through with places of the generic fibre instead of the projective closure (scoping Sec. 5
   item 5)?

## What it answers

- The brief asked for five things: the target and its graph, per-node library needs and sizes, the trust base, the
  order, and what to change. All five are delivered, at the depth a 30-minute run allows.
  - Two things are measured or checked: the guard measurement (verdict 4) and the library names (verdict 3).
  - The rest is a well-organized reading, partly by sub-agents, with heuristic sizes.
  - The failure modes the brief named are stated plainly: a computation no kernel can check at its size (the
    Bézout identity), and steps without a certificate format (symbolic exponents, the census).
- **Premise.** A full formalization (3-16 person-years) is not within the swarm's reach. The brief's real value lies
  in three by-products, and M153 delivers them:
  - the list of the lowest-graded places;
  - kernel-oriented certificate design: stored eliminations, exact guards, a parametric-exponent format;
  - the analyticity-free top layer, which also simplifies the human proof.

  The brief asked the right question for that purpose. Its one factual premise beyond the repository, the cheap
  modular route, is what the lane corrected.

## Tools and techniques

- **A test for whether modular guards can work.** Before designing a mod-$p$ closing for a resultant step, compute
  the resultant mod $p$ once with the true coefficients and once with random coefficients on the same supports
  (`review/modguard_check.py`, about 10 s here). If the two degrees and orders agree, a support-based a priori bound
  is attained, and the cheap closing (mod-$p$ resultant, guards from the bound, gcd mod $p$) is a certificate with
  nothing stored. If they disagree, as here, the exact extreme coefficients must be supplied (Route A or B).
- **CRT for the extreme coefficients only (an idea, untested).** To learn only the exact degree and order, reduce the
  formal Sylvester determinant mod $z^{D-\deg+1}$ at $W_0=1/z$, and mod $W_0^{\mathrm{ord}+1}$ at $0$. That is about 33
  and 6 coefficients instead of 446 evaluation points per prime, so roughly 10 times less work than Route B. The
  number of primes is unchanged.
- **The top layer in ideal form.** Stating (C4)/(C5) as "no $D$-stable prime $I\subset\Lambda$ containing the rows,
  with $D\ne0$ on $\operatorname{Frac}(\Lambda/I)$ and $\operatorname{trdeg}\ge2$ (resp. $=1$)" lets TRI use $I_J$
  directly. Neither the Nullstellensatz nor $\dim=\operatorname{trdeg}$ is then needed for M1.

## Important

- **Graph:** the note of [0e11e0c0] mis-attributes the exclusion of $x=k\pm i\beta t$ to the one-slope theorem
  (proposed text above). The fact's grade is unaffected.
- **M152 (now in its fix round; I did not touch its files):** `lemma.md` Sec. 6 and the Sec. 8 table understate the
  uses of clause F. 5(b) (`logarithmic_unbounded.md` l. 43) and C8 (`stationary_wall.md` l. 23, 51) use the Taylor
  flow too. For M152's format: on the hardest closing, an a priori degree bound is never attained, so the exact degree
  and order of each eliminant must be stored data. A mod-$p$ gcd guarded by formal bounds is not a certificate there.
- **Brief notes:** the claim in M153 `BRIEF_NOTES.md` that an a priori degree bound plus $R_i \bmod p$ suffices
  should not be carried into later briefs or into M152's format.
- No accepted fact is shown wrong.

## Next steps

1. **Write the analyticity-free top layer** into M147's composition: (a), (b), the ψ-free ellipticity, and the $C^k$
   interface of (C1)-(C6) with the value of $k$. This is a short lane or referee task (about 1-2 h) with an immediate
   payoff for the human proof. It also settles open question 1.
2. **Pilots P1-P3 with a toolchain** (elan and a mathlib cache, 4-8 GB). They decide whether the certificate layer
   stays in Lean or goes to Isabelle. Add a calibration pilot: formalize F1 (M147 Prop. 3, about 40 lines of text)
   and measure Lean lines per word. That turns verdict 2 from a heuristic into an estimate.
3. **M152 format:** store eliminants (Route A) or exact degree/order guards for resultant closings. Run the
   generic-coefficient test (Tools) on every closing to see where the cheap route is sound.
4. **M146-a** (one valuation argument for curves and surfaces) stays the highest-payoff simplification, as M153 says.
   It would remove L-SURF, L-FUCHS, the census, and the surface half's single-engine steps.
