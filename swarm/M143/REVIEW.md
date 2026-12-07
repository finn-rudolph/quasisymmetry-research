Last updated 2026-12-06 21:50 by the referee of M143 (Claude Opus 5.5)

# M143 review: Question A on flat tubes [d1f7594a] (Q1's composition)

**Verdict: the composition holds. Question A is answered yes. ACCEPTED.**

On every flat QS vacuum tube, `u` is a Killing field near `Γ`, so `u(|u|^2) = 0`. The proof is local on one arc of
`Γ`. It uses hypotheses 1-4 of the statement, hypothesis 6 only as `h_F ≠ 0`, and hypothesis 7 only as "locally
Euclidean". The level is exact through its inputs, chiefly (T) at `h_F ≠ 0` [a282cf5c]. It is not an independent
proof of (N).

I found no mathematical error in Q1's result. There are four points of precision (Errors), and one mislabelled
citation in X80 REVIEW and in [79ea58dd].

**What I read.**
- `swarm/M143/BRIEF.md` and `swarm/M143/result.md` (all).
- `statements/area_condition_vacuum.md` and its dictionary.
- The graph entries [d1f7594a], [38754102], [79ea58dd], [4033d044], [8af2d63b], [90f798f4], [a282cf5c], [c398917b],
  [aaa52484], [46fd0f2d], [065f135c], [3ce08a68], [93d5fe31], [881d8f5d], [30ee138c], [5c4e1065], [256043c4],
  [c94dfb8a].
- `swarm/M142/REVIEW.md` (all), and `swarm/M142/result.md` l. 1-130 (the composed argument, Links 1-2).
- `swarm/X80/lane/result.md` l. 1-210 (B, the reduction, the propagation, the axis data), and `swarm/X80/REVIEW.md`
  (all).
- From M126 `lane/result.md`: Sec. 1 (QS germ, (S1)-(S3), normalisation), Sec. 4.1-4.2 (Lemmas 4.1, 4.2, Thm 3,
  Cor. 3.1), the head of Sec. 5, Lemma 6.1 with its proof, and the head of Sec. 7. From M126 `REVIEW.md`: verdicts
  3-7.
- `swarm/X73/constant_curvature.md` (head), and M139 REVIEW verdicts 9-10 and its open questions.

**What I ran.** Everything ran on cores 14-15 with `SW_MEM_GB=1 swarm/sw run M143 ...`. The three reruns ran on
copies in `review/`, whose sha256 equals the originals. Their outputs match the originals line for line, timing lines
excepted.

| Script | What it supports | Time | Result |
|---|---|---|---|
| `review/chart/chart_check.py` (M139's brief writer) | Link 1: `dψ = (h dF − G dG)/w`; Hessian of `ψ` at the core `= diag(h_F, −1)/w_0` | 2.5 s | ALL PASS, identical |
| `review/propagation/propagation_check.py` (X80's referee) | Link 4(a): the Saint-Venant propagation in coordinate Christoffels, degrees 1-3 | 39 s | identical |
| `review/generic/generic_test.py 8` (X80's referee) | Link 3: the dictionary `σ = Re(g/K)`, `ν = Im(K̄g)/κ^2`, exact over Q(i) at 8 points of M126's flow | 23 s | identical |
| `review/axis_strain_chart.py` (mine, new) | Link 3, re-derived in a third way (below) | 0.8 s | ALL PASS |

## Verdicts

### 1. Question A: every flat QS vacuum tube is Killing near `Γ`, hence `u(|u|^2) = 0`. ACCEPTED.

`result.md`, Verdict and "The chain". The hypotheses are those of the statement; closed fibres (5) are not used.
Here is my check, link by link.

**Link 0 (developing chart). ACCEPTED, by hand.**
- A tubular neighbourhood of a short compact arc `Γ_0` is simply connected. A flat analytic metric has an analytic,
  orientation-preserving developing map there, injective after shrinking.
- The map carries `dB♭ = 0`, `div`, `[·,·]`, `g`, `μ` and `W` to their Euclidean forms.
- So `(B, u)` near `Γ_0` is a QS germ in M126's sense (`result.md` Sec. 1: analytic, the witness equations,
  `B ≠ 0`, `u ∥ B` and `W ≠ 0` on the arc; "ellipticity and closedness are not part of the definition").
- Shrinking the arc costs nothing: Link 4 ends with analytic continuation.

**Link 1 (the arc's data are a real solution of levels ≤ 5 with `w_0 ≠ 0`, `h_F < 0`). ACCEPTED, re-derived by
hand.**
- *Invariants.*
  - `L_u B♭ = d(g(u,B)) + ι_u dB♭ = 0` and `L_u B = 0` give `u(F) = 0`, hence `u(G) = u(H) = 0`.
  - `Γ_0` lies in one `u`-orbit, so `F = b^2` there and `G = H = 0`.
- *Chart.* With `B = grad χ` on the simply connected tube:
  - `dχ∧dF∧dG = W μ`, so `(χ, F, G)` is a chart near `Γ_0`, and `u = ∂_χ` (since `u(χ) = 1` and `u(F) = u(G) = 0`).
  - The map is injective near the compact arc, because `χ` is strictly increasing along it.
  - Its image contains a product `[a, b] × D`. On that product `H` and `W` are independent of `χ`, so `H = h(F, G)`
    and `W = w(F, G)`. No closed fibres are needed.
- *Flux.* `W u = ∇F × ∇G`, because both sides kill `dF` and `dG` and pair with `dχ` to `W`. Hence
  `W(B × u) = H∇F − G∇G`, and `dψ = (h dF − G dG)/w`.
- *Ellipticity.*
  - (D) at `(1, 0)` gives `h_G = 0`. The Hessian in `(F, G)` is `diag(h_F, −1)/w_0`; `chart_check.py` confirms this.
  - `dF` and `dG` vanish on `B` along `Γ` (`B(F) = G = 0`, `B(G) = H = 0`) and are independent there. So they are
    coordinates on every transverse plane, and hypothesis 6 is equivalent to `h_F < 0`.
  - `(B, u) → (B/b, b u)` sends `h_F → h_F/b^2`, so the sign is kept.
- *Levels and reality.* `H − h(F,G)` and `W − w(F,G)` vanish identically, so every level holds. Reality gives
  `Kb = conj(K)`, `gb = conj(g)` and `Qb = conj(Q)`. The thirteen constants and `w_0` are real (M126 Lemma 4.1;
  M142 REVIEW step 3, ACCEPTED).

This is exactly M142 steps 1-3 run on an arc. Their closed-axis uses (`χ` modulo its circulation in step 2; "if `dF`
vanished once ... straight" in step 1) are not needed. Hypothesis 4 gives `W ≠ 0` directly.

**Link 2 (constant level-≤5 data on the arc). ACCEPTED.**
- *The input.* [38754102] (proved, exact | ACCEPTED) is a statement on an arc: every real solution of levels ≤ 5 with
  `W ≠ 0` and `h_F ≠ 0` is Killing.
- *M142's referee stated the local form.* In M142 REVIEW, Important for the merge: "the real nonzero-h_F part of (R5)
  also follows locally, by the same proof through step 8 with constant data as the conclusion".
- *No global input in steps 4-8.* I read steps 4-8 in M142 REVIEW and in M142 `result.md` l. 55-66 and found none.
  - Step 4: `Q ≡ 0` on an arc goes to [8af2d63b] (real data, every sign of `h_F`). Otherwise `Q ≠ 0` on a subarc.
  - Steps 5-6: the flow X, the slope guard and [d5aef20e] are local.
  - Step 7: the kernel of evaluation on germs of the subarc is local.
  - Step 8: (T) [a282cf5c] is an algebraic statement at the field's own profile. It covers every complex
    `h_F ≠ 0`, so the complex dilation to `δ = 1` (M142 REVIEW, Link 4) costs nothing.
  - Step 9 (a helix cannot close) is the only closed-axis step, and it is not used.
- *Hypotheses matched.* The data are real, so `K Kb = κ^2 > 0` pointwise (`4 Im(K̄g) = w_0 ≠ 0`). The chart
  `t c d ≠ 0` is met on the subarc.
- *Conclusion.* `k`, `g/K` and `c` are constant on a subarc, so `τ = Im(g/K − 2c)` is constant. X73's
  `constant_curvature.md` l. 9 confirms that "Killing" means constant data.
- *Scope.* Analyticity extends this to all of `Γ_0`.

**Link 3 (constant data give `S = 0` on the arc). ACCEPTED. I re-derived it in a third way.**
- *M126 Thm 3(c).* It is accepted only in outline there (M126 REVIEW v3). It gives `S|_Γ0 = 0` iff `z` is constant,
  where `z = −conj(g/K)/ω_0`.
- *X80's frame route.* X80 v3 (ACCEPTED, by hand) gives `S_NN = −κ'/κ` and `S_NL = −σ'/(2ν)`.
- *My route: the bundle chart* (`axis_strain_chart.py`, exact, general functions).
  - On the core the inverse metric in `(χ, F, G)` is `[[1, 0, 0], [0, A, B_c], [0, B_c, C]]`, with
    `A = |dF|^2`, `B_c = ⟨dF, dG⟩` and `AC − B_c^2 = w_0^2`. Also `u = ∂_χ`, and `χ` is arclength there.
  - So `S = ½ ∂_χ g_ij` on the core involves only `A'` and `B_c'`. The map `(A', B_c') → S` has rank 2:
    `S|_core = 0` iff `|∇F|^2` and `⟨∇F, ∇G⟩` are constant along the arc.
  - In the frame `N = ∇F/|∇F|`, `L` it gives `S_NN = −κ'/κ`, `S_NL = −σ'/(2ν)` and `S_LL = κ'/κ`. These are X80's
    (3), from neither Frenet tube coordinates nor M126's commuting fields.
- *The dictionary* (M126 Thm 3(a), ACCEPTED; the same script). `∇F ↔ 2K` and `∇G ↔ 2g` give `A = 4|K|^2`,
  `B_c = 4 Re(K̄g)`, and `AC − B_c^2 = (4 Im(K̄g))^2 = w_0^2`.
  - Hence `g/K = σ + iν`, with `σ = ⟨∇F,∇G⟩/|∇F|^2` and `ν = W/(4κ^2)`.
  - So constant `k` and `g/K` give constant `κ` and `σ`, and `S = 0` on the arc.
  - `generic_test.py` confirms the dictionary on M126's flow.

**Link 4 (`S = 0` on an arc ⇒ `u` Killing near `Γ`). ACCEPTED, by two independent routes.**
- *(a) X80's propagation [79ea58dd].*
  - I read `result.md` l. 68-123. It works in a flat chart around an arc. It uses `S(B, ·) = 0`, `tr S = 0`,
    `B = u = T` on the axis, the vacuum form of `∇B` (symmetric, trace-free) and `W = 4κ^2(τ + β) ≠ 0`.
  - It uses no ellipticity, no closed fibres and no closed axis.
  - X80's referee re-derived it with coordinate Christoffels. My rerun matches.
- *(b) M126 Lemma 6.1(ii)* (M126 REVIEW v7, ACCEPTED). I read the proof.
  - Constant `κ`, `τ` and `Q̃` make every multipole `c_n = c̃_n e^{inΘ}`, by Lemma 4.2 and induction. So `χ − s` is
    independent of `s` in Frenet coordinates.
  - The screw generator `Z` then satisfies the witness equations and `Z(F) = Z(G) = 0`. Since `W ≠ 0`, `Z = u`.
  - Link 2 supplies exactly constant `κ`, `τ` and `Q̃ = c` (real data).
- *Continuation.* Either route gives `L_u g = 0` near the arc. `L_u g` is analytic, so it vanishes on the connected
  tube.

**Link 5. ACCEPTED.** `u(|u|^2) = (L_u g)(u, u)`.

**Hypotheses.** Q1's table is correct. The chain needs the following, and the tube supplies all of them:
- real data;
- `W ≠ 0` (hypothesis 4);
- `h_F ≠ 0` (from hypothesis 6);
- analyticity (the statement's standing assumption);
- flatness, on a chart around an arc.

It does not need closed fibres, a closed `Γ` or any holonomy condition.

### 2. Local (germ) form, both signs of `h_F`. ACCEPTED.

`result.md`, "What it proves", local form.
- *Statement.* Let `g` be flat and `(B, u)` real-analytic near a compact arc `Γ_0` of a field line, with the vacuum
  and witness equations, `B ≠ 0`, `u ∥ B` and `W ≠ 0` on `Γ_0`, and the normal Hessian of `ψ` nondegenerate
  (`h_F ≠ 0`). Then `u` is Killing near `Γ_0`, and `κ > 0`, `τ` and `Q̃` are constant.
- *Both signs.* Links 0-4 use no sign: [38754102], [8af2d63b], [c398917b] and [90f798f4] hold for real data at every
  sign of `h_F ≠ 0`, and Link 4 uses none.
- *In R^3.* Every real-analytic QS vacuum germ along an axis arc with `W h_F ≠ 0` is Killing. By analyticity, `u` is
  then Killing on every connected domain of analyticity containing the arc. This is M126's own template (Sec. 7:
  "If (R4) has no solution with `h_F<0`, then every elliptic QS germ is Killing"), now realised at level 5 for both
  signs.
- *Consistency.* The known non-Killing vacuum germs ([93d5fe31], X7 Lemma 3) lie in the rank-one stratum, `W ≡ 0`, so
  they are outside the hypotheses.
- *Missing for a higher grade:* nothing. One imprecision in Q1's text of the statement: the analyticity of `(B, u)`.
  It is automatic in developing charts for a `C^1` witness where `W ≠ 0`, but the fact should state it (Errors 3).

### 3. Every flat QS vacuum tube has nontrivial holonomy around `Γ`. ACCEPTED, by hand.

`result.md`, "What it proves", consequence 3.
- *`τ ≠ 0`.* Killing gives `S = 0` on `Γ`. M126 Cor. 3.1 (ACCEPTED) then gives constant `κ > 0` and
  `τ = Ω cosh d ≠ 0`. Independently, Thm 3(b)'s Riccati equation with `a' = 0` gives
  `2τ/κ^2 = (ω_0^2|z|^2 − h_F)/ω_0 ≠ 0` for `h_F < 0`.
- *Closing the argument.* With trivial holonomy the developing map descends to the tube and maps `Γ` to a closed
  immersed curve in R^3 with constant `κ` and `τ ≠ 0`. By M142 step 9, `V = τT + κm` is then constant and
  `∮ V·T ds = τL ≠ 0`, which is impossible for a closed curve.
- *Consequence.* For the statement's "Answers" clause: no flat QS vacuum tube has the metric of a domain in R^3. The
  examples are the helical quotients of item 7. This re-derives (N) with `W ≠ 0`, but not independently.

### 4. Question B again. ACCEPTED (trivial).

Every tube is Killing, so B's conclusion holds. B was already proved by M139 and X80 [2b5e496e].

### 5. "What stays open". ACCEPTED, with one pointer corrected (Errors 2).

- `h_F = 0` and `W = 0` are excluded by hypotheses 6 and 4.
- With a definite Hessian, `W = 0` forces `κ ≡ 0` (X80 v3, with `dF` invariant under `u`), that is a straight axis.
  Such an axis closes only through holonomy.
- Nothing inside A stays open.

### 6. Pressure paragraph and the reading of [46fd0f2d] (a). Not graded, as Q1 marks them.

- *Pressure.* The paragraph agrees with [256043c4] and [c94dfb8a].
- *[46fd0f2d] (a).* I agree with Q1's reading. M139 open question 3 asks whether the sub-branches occur on a flat tube
  with an elliptic axis, which includes `W ≠ 0`. Every such tube is Killing, so no non-Killing occurrence exists.
  Items (b) and (c) are untouched.

## Errors and overstatements

1. **Evidence level, `result.md`, Proposed graph change items 1-2.**
   - *The inconsistency.* Q1 proposes `[proved | ACCEPTED]` for the new fact and `[exact | ACCEPTED]` for
     [d1f7594a].
   - *The fix.* Both should be `[exact | ACCEPTED]`, "level exact through its exact inputs", as for [aaa52484] and
     [38754102].
2. **`result.md`, What stays open 1: "Degenerate closed axes in R^3 belong to A0 [881d8f5d]".** This pointer is
   imprecise.
   - [881d8f5d] is an implication for stellarator-symmetric fields in which `W` has a simple zero at the symmetry
     crossing.
   - The real `h_F = 0`, `W ≠ 0` question is (R5) at `h_F = 0` ([4033d044] Missing (a), [30ee138c]).
   - The `W → 0` limit is `statements/degenerate_axis.md`.
   - (N_h) allows closed axes with `h_F = 0`.
3. **`result.md`, the new fact's statement.**
   - *Missing.* It says "g real-analytic" but not "`B` and `u` analytic". Add that (or "a `C^1` witness, which is then
     analytic where `W ≠ 0`").
   - *Undefined.* Say "an arc of a field line on which `u ∥ B` (an axis arc)". Also define `F = |B|^2`,
     `G = B(F)` and `W = μ(grad F, grad G, B)`.
4. **`result.md`, Link 3: "X80's referee checked it numerically (`generic_test.py`)".** The check is exact over Q(i)
   at 8 random points, not numerical.
5. **Not Q1's error: `swarm/X80/REVIEW.md` l. 74 and l. 149, and the evidence text of [79ea58dd].**
   - *The error.* They cite "M126 Thm 4 (b)" for the level-2 Riccati equation and "Thm 4 (c)" for the strain
     formulas.
   - *The correct citation.* Both are M126 **Theorem 3** (b) and (c) (`lane/result.md` l. 335-403). Theorem 4 is
     level 3.
   - Q1 cites the right theorem. The graph text of [79ea58dd] should be corrected.

## Relation to the graph

Nothing in the graph is contradicted. The result is new as a closed statement. Its inputs are all in the graph.

**New fact (proposed text).**
- title: "Flat QS vacuum germs along an axis arc with W h_F != 0 are Killing (M143)"
- kind: side result
- group: "Area condition"
- tags: N, vacuum, near-axis
- status: proved
- statement: "Let g be a flat metric and (B, u) real-analytic near a compact arc Gamma_0 of a field line of B, with dB^flat = 0, div B = 0, div u = 0, [u, B] = 0 and g(u, B) = 1. On Gamma_0 let B != 0, u be parallel to B, and W = mu(grad F, grad G, B) != 0, where F = |B|^2 and G = B(F). Assume that the normal Hessian of psi (d psi = mu(B, u, .)) is nondegenerate on Gamma_0, equivalently h_F != 0, of either sign (elliptic iff h_F < 0). Then u is a Killing field of g near Gamma_0, hence on every connected domain of analyticity containing it. Also kappa > 0, tau and the Frenet quadrupole are constant on Gamma_0. In R^3: every real-analytic QS vacuum germ along an axis arc with W h_F != 0 is Killing, and its axis is a circular helix (tau != 0 when h_F < 0)."
- evidence: [exact | ACCEPTED] "Composition, by hand (M143 REVIEW, verdicts 1-2).
  - The arc's data are a real solution of all levels with w_0 != 0 and h_F != 0 (M126 (S1)-(S3), Lemma 4.1; M142
    steps 1-3 on an arc).
  - (R5) for real solutions with h_F != 0 [38754102], local by M142 steps 4-8, gives constant k, g/K, c.
  - The axial strain S_NN = -kappa'/kappa, S_NL = -sigma'/(2 nu), with g/K = sigma + i nu, gives S = 0 on the arc
    (X80 v3; M126 Thm 3(c); re-derived in the bundle chart, `swarm/M143/review/axis_strain_chart.txt`).
  - X80's propagation [79ea58dd], or M126 Lemma 6.1(ii) (M126 REVIEW v7), gives u Killing.
  - Level exact through (T) at h_F != 0 [a282cf5c]."
- files: `swarm/M143/result.md`, `swarm/M143/REVIEW.md`, `swarm/M143/review/axis_strain_chart.py`,
  `swarm/M143/review/axis_strain_chart.txt`.
- uses: [38754102], [79ea58dd].
- notes:
  - Not an independent proof of (N): it rests on the same (T) at h_F != 0.
  - h_F = 0 is open ([30ee138c]).
  - The known non-Killing vacuum germs [93d5fe31] have W = 0 identically, outside the hypotheses.

**[d1f7594a]: open → proved.**
- kind: side result.
- title: for example "The area condition in vacuum on flat tubes holds: every flat QS vacuum tube is Killing
  (Question A; M139, X80, M143)".
- statement: Q1's text (item 2) with two changes. Add "No flat QS vacuum tube has trivial holonomy around Gamma (none
  is a domain in R^3)". Write "(M143)" for "(Q1)".
- evidence: [exact | ACCEPTED], "M143 REVIEW verdicts 1, 3"; depends on the new fact.
- notes, as Q1 proposes:
  - Replace "Probably settled ... Left open ..." by the confirmation.
  - Drop the counterexample profile and the Codazzi note, or keep one line saying they predate the answer.
  - Replace the holonomy note by verdict 3.
  - Keep the [u, N] note and the pointer to [5c4e1065].

**Notes on other facts (no status change).**
- [79ea58dd]:
  - "Open: [d1f7594a]" becomes "realised: (R5) real h_F != 0 [38754102] gives A ([d1f7594a], proved)".
  - Correct "M126 Thm 4 (b)" to "M126 Thm 3 (b)" (Errors 5).
- [38754102], [4033d044]: "germ form for every flat metric: the new fact".
- [5c4e1065]: its vacuum analogue is proved ([d1f7594a]). On flat analytic full-profile tubes, X82 [256043c4] leaves
  exactly the pressure analogue of [38754102] (real germ rigidity, (R6_p) [c94dfb8a]).
- [46fd0f2d] (a): answered "no non-Killing occurrence" on flat QS vacuum tubes (verdict 6). (b) and (c) stay open.
  The merge may split (a) off as answered.
- [065f135c], [2b5e496e], [958cc407], [f1cc4d3d]: they stay proved. Their notes "a counterexample must ..." become
  moot.

**Outside the graph (orchestrator).**
- `statements/area_condition_vacuum.md` and `statements/README.md`: an "Answered: A yes (M143)" pointer.
- `rounds/R16/RESULTS.md` l. 152: the row is now refereed.

## Open questions

1. **The germ form at `h_F = 0`.** Is every real-analytic QS vacuum germ in R^3 along an axis arc with `W ≠ 0` and
   `h_F = 0` Killing?
   - This is the real part of (T) at `h_F = 0` [30ee138c], lifted to germs. It is the last case in which an axis arc
     with `W ≠ 0` does not yet force Killing.
   - The merge may attach it to [30ee138c] as a note rather than as a new fact.
2. **Vacuum QS germs with `W ≢ 0` and no nondegenerate axis.** With the germ form, a non-Killing analytic vacuum QS
   germ in R^3 has no axis arc (`u ∥ B` on a field line) with `W h_F ≠ 0`.
   - Do non-Killing germs with `dF∧dG ≢ 0` exist at all?
   - [46fd0f2d] (c) and Q5 [b4e9106f] ask special cases. This question is not needed for the problem's goal, which
     requires an elliptic axis.

## What it answers

- **The brief's three questions are answered.**
  1. The composition holds, with every hypothesis matched (verdict 1).
  2. It proves A in full, and more: the arc-local germ form for both signs of `h_F`, and nontrivial holonomy of every
     tube.
  3. The graph change is above.
- **Premise.** The brief asked a bookkeeping question that the project needed: [d1f7594a] was open only for want of a
  referee of this composition (R16 record, row "A"). In R^3, A is (N) with `W ≠ 0`, already proved [2f15dd88]. The
  flat generalisation was known to be stronger than the goal needs (dictionary; M139 REVIEW). So the answer closes a
  node and settles the vacuum half of the area-condition programme. It does not move the goal itself.
- **What follows.**
  - In vacuum the "rigidity of germs ⇒ Killing from the axis" template is complete on flat metrics. A flat metric
    with holonomy brings nothing beyond R^3: every flat QS vacuum tube is a helical quotient.
  - Remaining in vacuum: `h_F = 0` and `W = 0` axes, and germs without an axis. None of these enters the goal's
    elliptic setting.
  - With pressure, the same template applies on flat analytic full-profile tubes: X82 [256043c4] already gives
    "`S = 0` on an arc ⇒ `K` Killing". So the area condition with pressure [5c4e1065] on such tubes reduces to real
    germ rigidity at some finite level ((R6_p) [c94dfb8a]). Level 5 is not enough there ([1c5c866f]).

## Tools and techniques

- **The axial strain in the bundle chart.**
  - *The fact.* On any tube on which `(χ, F, G)` is a chart with `u = ∂_χ` and a `χ`-independent first row
    `(F, G, h)` of `g^{-1}`, `S` on the core is `−½ g (∂_χ g^{-1}) g`. It vanishes iff the core values of `|dF|^2`
    and `⟨dF, dG⟩` are constant.
  - *Scope.* This needs neither flatness nor Frenet frames. It gives `g/K = σ + iν` directly from (L2)'s
    `4 Im(K̄g) = w_0`.
  - *Use.* It is a two-line route to "constant level-2 data ⇔ `S|_axis = 0`". With pressure, the analogous chart
    (X65's (9) with `P' ≠ 0`) should give X82's axis functions the same way. That is worth trying before any new
    Frenet computation (`review/axis_strain_chart.py` as a template).

## Important

1. Close [d1f7594a] in the round's merge (proposed texts above). No accepted fact is wrong.
2. Correct the citation "M126 Thm 4 (b)" to "Thm 3 (b)" in [79ea58dd]'s evidence text (Errors 5).

## Next steps

1. **Graph merge** (recording only): the new fact, the status change of [d1f7594a], and the notes above.
2. **Pressure, the useful continuation** (as proposed in R16 and X85): real germ rigidity with pressure at a
   nondegenerate elliptic axis. With X82 it would close [5c4e1065] on flat analytic full-profile tubes, exactly as
   here.
   - The vacuum chain shows the shape: constant data from an orbit-closure argument, then `S = 0`, then propagation.
   - The missing piece is the pressure analogue of (T) at level 6 ((T_p) [0b7ac780], (R6_p) [c94dfb8a]). No new lane
     is needed beyond those already proposed.
3. **No lane on `h_F = 0` germs for this question's sake.** It does not touch the goal. It is the same problem as
   (T) at `h_F = 0` [30ee138c] and should be scheduled, if at all, on (R5)'s account.
