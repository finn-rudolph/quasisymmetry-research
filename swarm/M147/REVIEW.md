# Review of M147: the composition (N) <= (T) at h_F != 0 as a short text (6 Dec 2026, from 22:12)

Referee of lane M147 (Claude Opus 5.5). I read the brief, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, all of
`composition.tex`, the scripts in `check/` and `brief/`. Against the sources I read:
- M126 `lane/result.md` §1, §4.1-4.2 (Lemmas 4.1, 4.2, Theorem 3, Cor. 3.1) and Lemma 6.1;
- M24 `theorem.md` Lemmas N and K;
- M142 `result.md` ("The composed argument") and `REVIEW.md` (steps 1-9, "The sign and the precise statement of
  (T)", "Errors");
- M144 `REVIEW.md` verdicts 1-5 and "Relation to the graph";
- X88 `raw.py`, X88 REVIEW verdict 7 and "Own engine" (`review/own.py`);
- X73 `zero_quadrupole.md`, `one_slope.md` (head), `constant_curvature.md` (head), X73 `BRIEF.md` l. 15;
- X75 `result.md`, `alt1.md`; X84 `algebraic_centre.md` (head); X78 `critical_psi.md` l. 13-28; X83 `tree.md` (root);
- the graph statements of [2f15dd88], [aaa52484], [a282cf5c], [30ee138c], [c398917b], [8af2d63b], [38754102],
  [4033d044], [90f798f4], [9a2c8571], [9307579c], [64f35a61], [c0286807], [bd5c8b3e], [beca9ab9], [d5aef20e],
  [0e11e0c0] and [4e61c220].

**Summary.**
- **No gap.** The composition is correct.
  - I re-derived every step of `composition.tex` outside the cited results (C1)-(C7) by hand.
  - I checked each cited result's hypotheses against its graph statement or its source.
  - I confirmed the decisive algebraic input, that D and the eight rows are Laurent in t, c, d only, in a second engine.
- **Grades.** Theorem 1 (the stronger form) and Corollary 2 ((N)) are ACCEPTED as implications from (C1)-(C7). Since
  (T) at h_F != 0 [a282cf5c] is proved, both are proved, level exact through their inputs.
- **The text gives one more result:** "(T) at h_F = 0 => (D)" is now ACCEPTED as an implication. M144 REVIEW verdict 5
  had it accepted in outline.
- **Prunings.**
  - (a) Decided for the composition: ACCEPTED. Inside (T) the question stays open, and it is bookkeeping only.
  - (b) ACCEPTED for the text.
  - (c) I agree.
- **Small fixes.** There are seven, none mathematical, listed under "Errors and overstatements". One to note: the
  level-4/5 rows [c0286807] carry no referee grade, and the text calls them "confirmed by an independent engine"
  without saying so.

## Reproduction (this review)

Copies in `review/`; runs through `swarm/sw run M147`, `SW_MEM_GB=1`.

| Command | Result | Time |
|---|---|---|
| `review/first_test.py` (copy of `brief/first_test.py`) | `FIRST TEST PASSED`; output identical to `brief/first_test.txt` (`review/first_test_rerun.txt`) | 0.9 s |
| `review/endgame.py` (copy of `check/endgame.py`) | `ENDGAME CHECK PASSED` (`review/endgame_rerun.txt`) | 0.5 s |
| `review/closure.py` (copy of `check/closure.py`) | identical to `check/closure.txt` (`review/closure_rerun.txt`) | 10 s |
| `review/closure_indep.py` (mine: TOML `assumes` + every evidence `depends_on`) | old 26, new 23, old - new = {4e61c220, 5c076437, 9a2c8571}, new - old = {} (`review/closure_indep.txt`) | 1 s |
| `review/laurent_second_engine.py` (mine, on the X88 referee's `own.py`) | `SECOND ENGINE LAURENT CHECK PASSED` (`review/laurent_second_engine.txt`) | 12 s |
| `review/killing_endgame_check.py` (mine) | `KILLING ENDGAME CROSS-CHECK PASSED` (`review/killing_endgame_check.txt`) | 1 s |
| `latexmk -pdf composition.tex` (scratch copy) | 7 pages, no undefined reference, no overfull box; one hyperref duplicate-destination warning | - |

## Verdicts

Notation as in `composition.tex`.
- A *pair along Gamma* has items 1-3 of (N): real C^2 fields, an embedded closed C^1 curve, and no definiteness.
- omega = w_0/4, t = 1/kappa^2, a = g/K = x + iy, c = Q Kb/K.

1. **The field step (Prop. 3, Remark 4). ACCEPTED (by hand, line by line).**
   - **Statement.** For every pair along Gamma:
     - u(F) = u(G) = u(H) = 0;
     - on Gamma, u = B/F, F = b^2 and G = H = 0;
     - W u = grad F x grad G holds on **all** of N, so u(W) = 0 on N and W is constant on Gamma;
     - if W != 0 on Gamma, then u is analytic on {W != 0}, grad F = 2 b^2 T' and kappa > 0;
     - a closed elliptic Gamma has W != 0 (W = -Hess psi(Z, Z) with Z = grad F x B, in the normal plane).
   - **Check.**
     - Cartan's formula gives L_u(B.dx) = 0.
     - The identity W u = grad F x grad G holds also where grad F x grad G = 0, because both sides vanish there. So
       u(W) = div(grad F x grad G) - W div u = 0 needs neither definiteness nor W != 0.
     - grad F = 2 (nabla_B B) because nabla B is symmetric.
     - B x grad psi = B - F u gives G = d psi(Z), so dG_p = Hess psi_p(., Z_p) at the critical point p.
     - Signs agree with [9307579c] and M142 REVIEW step 1 (whose Z is the negative of this one).
   - **Scope.** "W != 0 at one point of Gamma => W = w_0 != 0 on Gamma" is correct and sharpens M143/M144.
   - **Free extension.** Part (c) also works with definiteness at a **single** point p. kappa > 0 holds on all of
     Gamma by the u-flow argument (closedness only), so Z_p != 0 and W(p) != 0. Then Prop. 5(c) gives h_F < 0. The text
     does not say this; see Errors 3.

2. **The flow box (Prop. 5). ACCEPTED (by hand).**
   - (a): (chi, F, G) are coordinates on U, with u = d_chi and chi-fibres intervals, so H = h(F, G) and W = w(F, G).
     The germ of h at (1, 0) is H o (F, G)^-1 on a transversal disc, so it is the same for every arc, by
     connectedness.
   - (b): B x (Wu) = H grad F - G grad G; closedness gives h_G(1, 0) = 0.
   - (c): the Hessian of psi~ at (1, 0) is diag(h_F, -1)/w_0; (F, G) restricted to Pi_p is a local diffeomorphism, so
     definiteness holds iff h_F < 0.
   - (d): reality of the data and of the constants (derivatives of log|w|).
   - This replaces M142's global chart (chi mod circulation) by flow boxes. The replacement is correct and simpler.

3. **The Riccati identity (Lemma 6). ACCEPTED (by hand, and two checks).**
   - **By hand.**
     - y = Im(Kb g)/kappa^2 = omega t, and K'/K = a - 2c = kappa'/kappa + i tau.
     - a' = h_F - a^2 + 4 i omega t c; its real part with 2 Im c = omega t - tau gives h_F = x' + |a|^2 - 2 omega tau t.
     - This is equation (2) of the field with delta = -2i omega, which I verified by hand: Dt, Da, Dc, Dd follow from
       (L2) and b = a + delta t.
     - It is the real part of M126 Theorem 3(b) with M126's z = -conj(a)/omega, and its mean over a loop is (LM)
       [4e61c220].
   - **Checks.**
     - `check/endgame.py` reran.
     - My own check (`review/killing_endgame_check.py`) takes a different route. It builds Killing data directly in a
       Bishop frame (K = kappa0 e^{i tau0 s}, Q = q e^{2 i tau0 s}, g := K' + 2 Kb Q) and reads h_F off (L2). It finds
       M126 Lemma 6.1(i), h_F = 4|Q~|^2 - tau0^2, and Lemma 6 with x' = 0 gives the same value. At tau0 = 0,
       h_F = 4|Q~|^2 > 0, since w_0 = 8 kappa0^2 Im Q~ != 0.
     - Physical sanity: axisymmetric vacuum fields have hyperbolic circular axes, because Delta* psi = 0 has no strict
       extremum (M24 Lemma K). This is the sign the theorem predicts.

4. **The chart and the Laurent property (C3, Lemma 7). ACCEPTED (exact, two engines from the raw rows).**
   - **First engine.** `brief/first_test.py` reran identically. It uses X88's raw-row engine (section K = 1).
   - **Second engine.** I used the X88 referee's own engine (`swarm/X88/review/own.py`: section Kb = 1, no X88
     code).
     - It asserts the pivots 8cd/t (for r_2 and s_2 each) and 32cd.
     - With all thirteen profile constants and delta symbolic, the seven field components and all eight
       fixed-profile rows lie in Q[t^+-1, c^+-1, d^+-1, a, u, v, eta, delta, profiles].
   - **Why the rows lie in Lambda.** The rows become elements of Lambda once the jets are replaced through
     r_{j+1} = D r_j + u r_j. This uses D(Lambda) ⊂ Lambda, which holds because the components of D lie in Lambda.
   - **Inputs.**
     - The raw rows are C3, in [64f35a61] (ACCEPTED; independent engine, M126 REVIEW v4), and the level-4 and level-5
       rows of [c0286807] (exact, **no referee grade**: an identity test at seven rational points in an independent
       engine, X73 REVIEW v0).
     - Lemma 7's hypotheses are met: the data are analytic, barred (L2) holds by conjugation (h_F is real),
       delta = w_0/(2i) != 0, every level holds, and K Kb Q Qb = kappa^2 |Q|^2 != 0.

5. **The trichotomy (Prop. 8). ACCEPTED (by hand).**
   - **Q = 0 on A_0.** (C6) matches [8af2d63b] and X73 `zero_quadrupole.md`. For real data at level 4, k is constant
     at every sign of h_F, and then g/K = -delta/(2k) is constant. So (t, a) is constant.
   - **Q != 0.**
     - The evaluation kernel I in Lambda is prime, because the analytic functions on an interval form a domain.
     - I is D-stable by the chain rule, and R_1..R_8 lie in I.
     - The Jacobson Nullstellensatz gives I(V(I)) = I.
     - A moving P gives D != 0 on C(S) and dim S >= 1.
   - **dim S >= 2.** S has exactly the properties that [a282cf5c]'s graph statement excludes:
     - irreducible, D-invariant and in t c d != 0;
     - the eight rows hold in C(S), and D != 0 on C(S);
     - the profile values are complex, with w_0 h_F != 0 and no exceptional set.
   - **The graph statement needs no guard and no "t not constant".** It derives both itself ("On such an S the slope
     derivatives are not identically zero and t is not constant"). So M142's case "t constant on S" (step 7) is indeed
     redundant at this level.
   - **dim S = 1.**
     - Algebraicity does not depend on the chart. The coordinates of X73's eight-dimensional frame quotient lie in the
       differential field generated by P, whose transcendence degree is 1. So (C5) applies.
     - "Killing" in [c398917b] and [90f798f4] means that kappa, tau and the Frenet quadrupole are constant (X73
       `BRIEF.md` l. 15). This is the text's reading.
     - x = 2 Re c follows from Im(a') = 0. I re-derived it.
   - **dim S = 0.** This case is immediate.

6. **The endgame (Prop. 9). ACCEPTED (by hand).**
   - kappa > 0 makes the Frenet frame and tau analytic on the closed curve. Constant on an arc then means constant on
     Gamma.
   - V = tau T + kappa m is constant, and tau L = V.(gamma(L) - gamma(0)) = 0.
   - On the arc, x' = 0 and tau = 0, so Lemma 6 gives h_F = x^2 + omega^2 t^2 > 0.
   - This re-proves the non-elliptic clause of [9a2c8571] ("a closed axis of constant curvature ... is a circle with
     constant axis data and h_F > 0") without M126 Cor. 3.1. It needs only kappa, tau and x constant on one arc.

7. **Theorem 1 and Corollary 2. ACCEPTED as implications from (C1)-(C7).**
   - **Theorem 1.** Let (B, u) be a real C^2 pair along an embedded closed C^1 curve, with W(p) != 0 at one point and
     h_F != 0 of either sign. Then:
     - W is a nonzero constant on Gamma;
     - Gamma is a circle with constant kappa and Frenet quadrupole;
     - h_F > 0;
     - u is Killing on the component of {W != 0} that contains Gamma.
   - **The step to (iii).** (C7), M126 Lemma 6.1(ii), is quoted correctly: "if kappa, tau, Q~ of a QS germ are
     constant on an arc, u is Killing" (M126 l. 523-524, ACCEPTED in M126 REVIEW v7). It is applied along A_0, and
     analytic continuation of sym grad u extends the conclusion.
   - **Corollary 2** is (N) exactly as stated in [2f15dd88].
   - **Status in the graph.** All of (C1)-(C7) are ACCEPTED, and (C4) is proved in the graph. So both results are
     proved, level exact through their inputs (the precedent of [aaa52484]).
   - **Missing:** nothing mathematical. For a full replacement of M142's evidence, see Errors 3.

8. **(T) at h_F = 0 => (D) (`composition.tex` §7, "What Theorem 1 leaves open" (b)). ACCEPTED as an implication
   (by hand).**
   - **Statement.** Assume (T) at h_F = 0 [30ee138c] (same rows form). Then no real C^2 pair along a closed curve has
     W != 0 at a point and h_F = 0.
   - **Proof.** The proof of Theorem 1 runs unchanged at h_F = 0, with these replacements:
     - Prop. 3 and Prop. 5 do not use the sign of h_F.
     - (C6) holds at every h_F.
     - [c398917b] holds "at all twelve [thirteen] constants: for real data", h_F = 0 included. Its h_F = 0 faces are
       ACCEPTED (M137 REVIEW).
     - [30ee138c] replaces (C4).
     - Prop. 9 gives h_F > 0, a contradiction.
   - **Grade.** This upgrades M144 REVIEW verdict 5 (accepted in outline, traced at the level of M142's steps) to
     ACCEPTED, with the weaker hypothesis W != 0 at one point.

9. **Pruning (a). For the composition: ACCEPTED (verdicts 4, 5). For (N)'s dependency set: ACCEPTED as stated.**
   - [d5aef20e] and the one-slope theorem stay in (N)'s closure through [a282cf5c] (its statement contains the
     passage from the rows to Phi) and through [0e11e0c0] (which Uses [d5aef20e]; X84 `algebraic_centre.md` l. 7 cites
     X73's one-slope theorem directly).
   - X78 `critical_psi.md` l. 15 computes "with those [recovered] profiles frozen".
   - The remaining question is stated correctly and is bookkeeping: do all nodes of (T) at h_F != 0 hold for S given
     in rows form, without evaluating Phi on S?
   - Even then the one-slope theorem stays, because [0e11e0c0] uses it directly.

10. **Pruning (b). ACCEPTED (reading).**
    - X75 `alt1.md` l. 3 splits on h_F ("first suppose h_F != 0. Then X^2 = h_F != 0"). The dilation keeps
      h_F != 0.
    - grep finds no reference from `alt1.md`, `alt2.md`, `alt3.md` or `arclength.md` to `alt1_zero.md`,
      `alt1_half.md`, `alt1_rone.md` or M137.
    - The graph must keep the h_F = 0 branch, because verdict 8 uses it.

11. **Pruning (c). Agreed (a recommendation, not a mathematical claim).**
    - The one-slope theorem has its own grade: X73 REVIEW v2 and the addendum of 2026-12-05, which made the complex
      case ACCEPTED.
    - It has its own files and a direct user, [0e11e0c0], that does not need the recovery.
    - Filed only as evidence of [d5aef20e], it hides that dependency.

12. **Dependency sets (result.md §4). ACCEPTED (exact bookkeeping).**
    - `check/closure.py` reran identically. My own closure over the TOML front matter gives the same sets.
    - The direct users of [d5aef20e] in the new closure are exactly [0e11e0c0] and [a282cf5c].
    - [9307579c] is in neither closure, because M142's step 1 used it in its text only. The text reproves it
      (verdict 1).

13. **Corrections to M142 (result.md §6). Accurate.**
    - Items 1-3 and 5-8 are simplifications, not errors in M142. The four corrections of M142 REVIEW are carried out
      in the text.
    - Item 4 (Q's frame holonomy on a closed axis) was already made in M142 REVIEW step 4 ("Only local Bishop frames
      are required").

**Incidental.** The internal critical read (NOTES.md, 11 items) was applied; I find all eleven fixes in the text. The
text is 7 pages against the brief's "about 5"; this is fine.

## Errors and overstatements

1. **`composition.tex` l. 110-112, (C3): "rows exact, each confirmed by an independent engine: M126 REVIEW v4, X73
   REVIEW v0".**
   - C3 ([64f35a61]) is ACCEPTED. The level-4/5 rows [c0286807] are "exact | no referee grade" in the graph.
   - Correct statement: "C3 ([64f35a61], ACCEPTED, independent engine, M126 REVIEW v4); the level-4/5 rows [c0286807]:
     exact, no referee grade: an identity test at seven rational points in an independent engine (X73 REVIEW v0)".
   - It matters for §7's "where a counterexample could live" and for S2-6. These rows are the lowest-graded input of
     the text. M145 works on them.
2. **`composition.tex` l. 382-384: "the proof of Proposition 8 applies verbatim to any real solution of levels <= 5
   on an arc ... and gives [38754102]".**
   - The proof gives constant data on a **subarc**. Extending to the whole arc needs analytic data, which is automatic
     for data from an analytic germ.
   - Correct statement: "... gives the field-level (analytic) form of [38754102]".
3. **`composition.tex` l. 70 (Corollary 2) and §0.** (N) is stated with definiteness at every point and a C^2
   witness.
   - [aaa52484]'s graph statement also claims the X53 v4 extension: a C^1 witness and definiteness at one point.
   - The text's proof gives this in one line (verdict 1, free extension). For the witness, C^1 suffices for every step:
     the flow, div u, and psi in C^2 with its Hessian at critical points.
   - Add a remark, or keep M142's evidence item for the extension, if the merge replaces [aaa52484]'s dependencies.
4. **`result.md` headline, l. 3, and commit 18a4439 ("composition.tex and pdf").** `composition.pdf` is **not in
   git**: `.gitignore` l. 27 has `*.pdf`. The brief asked for it.
   - Either force-add it (299 KB, as `reports/guide.pdf` is),
   - or say that it is a build product of the tracked `.tex`.
5. **`result.md` l. 155 (graph change 1): "Tools: ... [bd5c8b3e]" for X88's field.** [bd5c8b3e] is the theorem
   dim S <= 3. The field derivation is X88 `proof.md` §1 / `raw.py`, which is not a fact of its own. See Relation to
   the graph, item F.
6. **`result.md` l. 228: "Closedness enters once".** The text, §7, says "Proposition 3(c) and Proposition 9". For
   Corollary 2 closedness enters twice: kappa > 0 in Prop. 3(c), and tau = 0. For Theorem 1 it enters once. This is
   trivial.
7. **`composition.tex`.** hyperref warns "destination with the same identifier (name{equation.2})" from `\tag{L2}`.
   This is cosmetic.

No error in an accepted fact was found.

## Relation to the graph

Per result. "New" means new relative to the graph as of the round-16 merge (M143/M144 are not merged yet).

- **Corollary 2 ((N) from (T)):** already known, [aaa52484]. This is new evidence: a self-contained text with a
  smaller direct input set.
- **Theorem 1 (the stronger form):** new as a graph fact. M144 proposed it as [F], pending merge. M147 sharpens the
  hypothesis to W != 0 at one point and shrinks the inputs.
- **Prop. 8 as a local statement:** new evidence for [38754102], with fewer direct inputs.
- **(T) at h_F = 0 => (D):** new as an ACCEPTED implication. M144 proposed [D], pending merge.
- **Prunings and the closure:** notes on [a282cf5c], [c398917b], [9307579c] and [2f15dd88], and a new fact for the
  one-slope theorem.
- Nothing contradicts a fact.

Proposed texts (graph style):

**A. [aaa52484], new evidence item.** level exact, grade ACCEPTED.
- Verdict: "Self-contained text (M147 `composition.tex`, 7 pp.).
  - Field step proved: W u = grad F x grad G on the whole neighbourhood, so W is constant on Gamma without
    definiteness. Flow boxes on arcs replace the global chart.
  - Trichotomy on the closure S of the frame-quotient orbit (t, c, d, a, u, v, eta) on an arc with Q != 0. The kernel
    of evaluation is a D-stable prime of C[t^+-1, c^+-1, d^+-1, a, u, v, eta] containing the eight rows. No slope guard
    and no recovery are needed, because D and the rows are Laurent in t, c, d only (two engines).
  - Cases: Q = 0 by [8af2d63b]; dim S = 0 gives constant data; dim S = 1 by [c398917b] at h_F != 0; dim S >= 2 by
    [a282cf5c] in its rows form.
  - Endgame from (L2) alone: h_F = (Re g/K)' + |g/K|^2 - 2 omega tau/kappa^2. A closed curve with constant curvature
    and torsion has tau = 0 (V = tau T + kappa m), so h_F > 0.
  - Every step re-derived by the referee; cited hypotheses checked against the graph statements (M147 REVIEW, verdicts
    1-7)."
- depends_on: [a282cf5c], [c398917b], [8af2d63b], [64f35a61], [c0286807] (and the field fact of item F, if created).
- Files: `swarm/M147/composition.tex`, `swarm/M147/check/endgame.py`, `swarm/M147/check/endgame.txt`,
  `swarm/M147/brief/first_test.py`, `swarm/M147/brief/first_test.txt`, `swarm/M147/review/laurent_second_engine.py`,
  `swarm/M147/review/laurent_second_engine.txt`.
- verdict_refs: `swarm/M147/REVIEW.md#Verdicts`.
- Keep M142's evidence item. It covers the C^1 and one-point extension through X53 v4, unless the text adds Errors 3.
- For S2-6, the M147 item's depends_on is the minimal input set.

**B. New fact (merge with M144's proposed [F]).**
- Title: "Closed QS vacuum axes with W not identically 0 and h_F != 0 are Killing circles with h_F > 0".
- Statement: "Let (B, u) be a real C^2 pair along an embedded closed curve Gamma with items 1-3 of [[2f15dd88]] (no
  ellipticity), with W(p) != 0 at one point p of Gamma. Then W is a nonzero constant w_0 on Gamma. If the profile
  constant h_F (after |B| = 1 on Gamma) is nonzero, then Gamma is a circle with constant curvature and Frenet
  quadrupole, h_F = 4|Q~|^2 > 0, and u is a Killing field near Gamma (a rotation). Locally: on an arc with W != 0 and
  h_F != 0, the axis data are constant on a subarc and u is a screw-motion Killing field near the arc."
- Status: proved.
- Evidence:
  - exact | ACCEPTED (M144 REVIEW v3, with W != 0 on Gamma);
  - exact | ACCEPTED (M147 Theorem 1, `composition.tex`; M147 REVIEW verdicts 1-7).
- depends_on (M147 item): [a282cf5c], [c398917b], [8af2d63b], [64f35a61], [c0286807]. Files also
  `swarm/M126/lane/result.md` (Lemma 6.1(ii), l. 521-550).
- Note: "Ellipticity (h_F < 0) contradicts h_F > 0: this gives (N) [[2f15dd88]]. What stays open for closed axes: W
  identically 0 on Gamma (equivalently W = 0 at one point), and W != 0 with h_F = 0 ([D])."

**C. M144's proposed [D] (or [30ee138c]'s note): the implication, upgraded.**
- "(T) at h_F = 0 [[30ee138c]] implies [D]. The proof of M147 Theorem 1 runs unchanged at h_F = 0, with [[30ee138c]]
  in place of (T) at h_F != 0 and [[c398917b]] at all constants for real data. The endgame gives h_F > 0, a
  contradiction (M147 `composition.tex` §7; M147 REVIEW verdict 8, ACCEPTED as an implication; it upgrades M144 REVIEW
  verdict 5)."
- Hypothesis of [D]: W != 0 at one point of Gamma.

**D. [38754102], new evidence item.** level exact, grade ACCEPTED.
- Verdict: "M147 Prop. 8 proves the analytic (field-level) form directly. Q = 0 is handled by [8af2d63b]. Otherwise the
  evaluation prime of the Laurent chart ring gives S: dim 0 means constant data, dim 1 is [c398917b], and dim >= 2 is
  [a282cf5c]. No slope guard, recovery or [90f798f4] is used as a direct input (M147 REVIEW verdict 5)."
- depends_on: [a282cf5c], [c398917b], [8af2d63b], [64f35a61], [c0286807].
- Scope: data analytic on the arc. The conclusion holds on a subarc, and on the arc by analyticity.

**E. New fact: X73's one-slope theorem.** I agree with result.md §5 item 3 as written:
- statement: "On the complexified chart K Kb Q Qb w_0 != 0, a solution through level four with g/K or gb/Kb constant
  has constant data in the frame quotient, at every choice of the profile constants";
- grade: exact | ACCEPTED (X73 REVIEW v2 and addendum 2026-12-05);
- its files as listed there.
- Make [0e11e0c0] and [d5aef20e] depend on it.

**F. Tool fact (or a note on [beca9ab9]): the raw-row field.**
- Title: "X88's raw-row field D and the eight fixed-profile rows are Laurent in t, c, d (X88 §1)".
- Statement: "On the fixed-w_0 quotient chart, the field D solved from (L2), C3 and W11 (pivots 16cd/t and 32cd) and the
  eight fixed-profile rows lie in C[t^+-1, c^+-1, d^+-1, a, u, v, eta], with coefficients polynomial in delta and the
  thirteen constants. So the closure of an orbit on t c d != 0 satisfies them with no further guard."
- exact | ACCEPTED:
  - X88 `raw.py`; the X88 referee's own engine `review/own.py` (section Kb = 1);
  - M147 `brief/first_test.py` and M147 REVIEW `review/laurent_second_engine.py`;
  - X88 REVIEW v7 (coefficientwise agreement with X64's export).
- depends_on: [64f35a61], [c0286807].
- This would replace "[bd5c8b3e] as tool" in A and B. It is also the natural statement of (T)'s setting.

**Notes.**
- **[c398917b]:** result.md §5 item 4 as written (the h_F != 0 part uses `arclength.md`, `alt2.md`, `alt1.md` up to
  its h_F = 0 split, `alt3.md`, [58f63063] and [90f798f4]; the h_F = 0 faces are needed for (D), not for (N)).
- **[a282cf5c]:** result.md §5 item 5 as written.
- **[9307579c]:** result.md §5 item 6 as written.
- **[2f15dd88]:** result.md §5 item 7. Add "(C1)-(C6), with [c0286807] the lowest-graded".
- **[4033d044], [c398917b]:** "twelve constants" should read "thirteen" (M142 REVIEW, Errors, second item). The lists
  name thirteen. This was flagged on 5 Dec and is still in the graph text.

## Open questions

1. **Pruning (a) inside (T).** For each node of (T) at h_F != 0 ([bd5c8b3e], [0e11e0c0], [5d4db2d5], [28d6e278],
   [669e3fa2], [5e09f856], [935284c5]): does its proof hold for S given only by the rows in C(S), without evaluating
   Phi on S? If all do, [d5aef20e] and [7f4c1a9f] leave (N)'s closure, and the one-slope theorem stays. If X89/M148
   replace the threefold half by a uniform rows-form argument, the question reduces to [0e11e0c0].
2. **Closed axes with W identically 0** (equivalently W = 0 at one point, verdict 1). What are the pairs along a closed
   curve with W = 0 on Gamma? This is not needed for (N), since an elliptic axis has W != 0. It is the other half of
   the degenerate axes ([7e947c5b]).

## What it answers

- **The brief's three tasks are done.**
  - (1) The text: one readable proof of Corollary 2 with exactly listed inputs (C1)-(C7). (C7) is used only for "u
    Killing".
  - (2) The three prunings are decided, with checkable reasons.
  - (3) The stronger form costs nothing: the endgame is the pointwise form of (LM).
- **Premise.** The brief asked what the round needs: a readable top layer for S2-6 and the true input set of (N). It
  did not ask for new mathematics, and none was needed.
- **For the equilibrium problem.**
  - (N) rests on exactly: M126's hierarchy and (L2); the rows C3 and [c0286807]; (T) at h_F != 0; [c398917b] at
    h_F != 0; and [8af2d63b].
  - A counterexample to (N) can only come from an error in one of these.
  - Closed QS vacuum axes with W != 0 somewhere are Killing circles (hyperbolic, h_F > 0) whenever h_F != 0. The only
    open closed-axis cases are h_F = 0 ([D], which follows from (T) at h_F = 0) and W identically 0 on Gamma.
- **Weaker than asked: nothing.** Pruning (a) inside (T) is left as a stated question, as the brief's stop rule
  allows.

## Tools and techniques

- **The guard-free orbit closure.** If the field and the rows are Laurent polynomials in the coordinates a chart
  inverts, then the evaluation kernel of an orbit is a D-stable prime containing the rows. No guard and no rational
  first integrals are needed.
  - For M145-b (level 6): check first whether the level-6 pivots are monomials in t, c, d.
  - This is also the cleanest form for a formalization.
- **The pointwise Riccati identity as a closing argument.** h_F = x' + |a|^2 - 2 omega tau/kappa^2 together with
  V = tau T + kappa m turns "constant data on an arc of a closed axis" into "circle, h_F > 0" for every sign. It needs
  nothing beyond (L2).

## Important

- **No accepted fact is shown wrong or incomplete.**
- **The composition (N) <= (T) at h_F != 0 is ACCEPTED in M147's self-contained form,** with the direct inputs
  [a282cf5c], [c398917b] (h_F != 0 part), [8af2d63b], [64f35a61] and [c0286807].
- **"(T) at h_F = 0 => (D)" is now ACCEPTED as an implication.**
- **`composition.pdf` is not in git.** It is gitignored (Errors 4).
- **The text's lowest-graded input is [c0286807]** ("no referee grade"). M145's hierarchy chapter is the place to
  raise it.

## Next steps

1. **Graph merge:** items A-F and the notes above.
2. **Text fixes in `composition.tex`:** Errors 1-3 (about five lines). Rebuild, and decide on Errors 4.
3. **S2-6 (formalization scoping).**
   - Secs. 0 and 2-6 need vector calculus, analytic ODE facts, Frenet equations, and a prime ideal in a Laurent ring
     with a derivation.
   - A Lean top layer with (C1)-(C6) as axioms is a small, well-posed first target. Prop. 3 and Prop. 8 are the
     natural first pieces.
4. **Pruning (a) inside (T):** about 2 h of reading. It is worth doing only after X89/M148 settle the threefold half
   (open question 1).
5. **An h_F = 0 version of the text** is now one paragraph, given (T) at h_F = 0 (verdict 8). No separate lane is
   needed.
