Last updated 2026-12-06 by Q1, checking agent of round 17 (Claude Opus 5.5); moved here as lane M143's result.md by the
orchestrator (the user's decision).

# Q1 review: Question A on flat tubes [d1f7594a], composed from the local real (R5) [38754102] and X80's propagation [79ea58dd]

## Verdict

**The composition holds, and Question A is answered yes. ACCEPTED.** This is a by-hand composition of ACCEPTED
inputs. Its level is exact through those inputs, as for [38754102]. On every flat QS vacuum tube of
`statements/area_condition_vacuum.md`, `u` is a Killing field near `Γ`, so `u(|u|^2) = 0`.

The proof works on any arc of `Γ`. It uses hypotheses 1-4 of the statement, and hypothesis 6 (ellipticity) only
through `h_F ≠ 0`. It uses none of the following: closed fibres (hypothesis 5), the closedness of `Γ`, or the
holonomy (hypothesis 7 enters only as "locally Euclidean").

The note on [d1f7594a] asked a referee to confirm that X80's implication needs (R5) only for real data with
`h_F < 0`. It does. A flat tube supplies exactly such data on every arc: real data, `w_0 ≠ 0`, `h_F < 0`.

Nothing inside Question A stays open. Three things the composition does not reach all lie outside A: germs with
`h_F = 0` (degenerate normal Hessian), axes with `W = 0` (straight axes, which can close only with holonomy), and the
pressure analogue [5c4e1065]. This is **not an independent proof of (N)**: it rests on the same (T) at `h_F ≠ 0`
[a282cf5c].

**What I read.** The statement and its dictionary; the graph entries [d1f7594a], [38754102], [79ea58dd], [4033d044],
[2f15dd88], [90f798f4], [8af2d63b], [c398917b], [a282cf5c], [30ee138c], [256043c4]. From X80: `lane/result.md` l.
1-210 (Question B, the reduction for A, the propagation, the axis data) and all of `REVIEW.md`. All of
`swarm/M142/REVIEW.md`. From M126: `lane/result.md` Sec. 1 (QS germs, (S1)-(S3)), Sec. 4.1 (Lemmas 4.1, 4.2, the
hierarchy), Thm 3 and Cor. 3.1, Lemma 6.1, and `REVIEW.md` verdicts 3-9. From X73: `constant_curvature.md` (what
"Killing" means at level 5). From M139: `REVIEW.md`, open questions. The R16 record row "A, vacuum area condition".

I wrote no scripts. Every link is by hand, and the algebraic identities I used are one-line consequences of formulas
that are already ACCEPTED (cited at each link).

## The chain, link by link

Let `(M, g, B, u, Γ)` be a flat QS vacuum tube and `Γ_0 ⊂ Γ` a compact arc.

**Link 0. Near an arc, a flat tube is a Euclidean QS germ in M126's sense. ACCEPTED.**
- *M126's definition.* M126 `result.md` Sec. 1 defines a QS germ as analytic `(B, u)` near a compact arc `Γ_0` of a
  field line, with:
  - `curl B = 0`, `div B = 0`, `div u = 0`, `[u, B] = 0`, `u·B = 1`;
  - `B ≠ 0`, `u ∥ B` and `W ≠ 0` on `Γ_0`;
  - "Ellipticity and closedness are *not* part of the definition."
- *Developing the arc into R^3.* A tubular neighbourhood `U` of `Γ_0` is simply connected, and `g` is flat and
  analytic. So the developing map is an analytic, orientation-preserving local isometry `U → R^3`. After shrinking
  `Γ_0` and `U`, it is injective.
- *The equations carry over.* The developing map sends `dB♭ = 0` to `curl B = 0`. It keeps `div`, `[·,·]`, `g(u, B)`
  and `μ`, and it sends `W = μ(grad F, grad G, B)` to `det(∇F, ∇G, B)`.
- *Hypotheses 1-4 are the germ conditions.* `B` and `u` are tangent to `Γ` with `g(u, B) = 1`, which gives
  `u = B/|B|^2` on `Γ`.
- *Holonomy plays no role.* It is invisible on `U`. Everything below happens on `U` (or its image), plus one analytic
  continuation at the end (Link 4).

**Link 1. The germ's axis data are a real solution of levels ≤ 5 with `w_0 ≠ 0` and `h_F < 0`. ACCEPTED.**
Re-derived from M126 (S1)-(S3), Thm 3(a) and Lemmas 4.1-4.2 (M126 REVIEW v3 (a,b) and v4, ACCEPTED), and from the
local part of M142 steps 1-3.
- *Invariants and normalisation.*
  - `L_u B♭ = d g(u,B) + ι_u dB♭ = 0` and `[u,B] = 0` give `u(F) = u(G) = u(H) = 0`.
  - `Γ` is a `u`-orbit, so `F = b^2` is constant on `Γ` and `G = H = 0` there.
  - The real change `(B, u) → (B/b, b u)` sets `b = 1`. It sends `h_F → h_F/b^2`, so the sign is kept.
- *Curvature.* On `Γ`, `grad F = 2∇_B B = 2κN`, so `W ≠ 0` forces `κ > 0` on all of `Γ_0`.
- *The profile functions.* Near `Γ_0`, `(χ, F, G)` are coordinates (their determinant is `W`) and `u = ∂_χ`. So the
  `u`-invariant functions `H` and `W` are analytic functions `h(F, G)` and `w(F, G)` near `(1, 0)`. On a
  neighbourhood of a compact arc this needs no closed fibres.
- *Ellipticity is `h_F < 0`.*
  - `B × (W u) = H∇F − G∇G` gives `dψ = ι_u ι_B μ = (h dF − G dG)/w`.
  - `h(1,0) = 0`, and `h_G(1,0) = 0` by (D).
  - So the Hessian of `ψ` at the axis, in the variables `(F, G)`, is `diag(h_F, −1)/w_0`.
  - `(F, G)` restrict to coordinates on every normal plane, because `W ≠ 0`. So hypothesis 6 is equivalent to
    `h_F < 0`.
  - All of `Γ` maps to `(1, 0)`, so `h_F` is one number for the whole axis: elliptic at one point iff elliptic at
    all.
- *Levels and reality.* Expanding `H − h(F,G)` and `W − w(F,G)` in a real parallel normal frame gives levels ≤ 5 (in
  fact all levels). Reality gives `Kb = conj(K)`, `gb = conj(g)` and `Qb = conj(Q)`. The thirteen constants and
  `w_0` are real Taylor coefficients of `h` and `log|w|`.

So the data meet every hypothesis of [38754102]: real data, `W ≠ 0` on the arc, `h_F ≠ 0` (indeed `< 0`).

**Link 2. [38754102] is a local statement, and its proof uses no closed axis. ACCEPTED.**
I re-read M142 steps 4-8 for global inputs and found none.
- *Step 4 (off the chart).*
  - `K Kb ≠ 0` pointwise, from `4 Im(conj(K) g) = w_0`.
  - One-sided `Q = 0` is impossible for real data.
  - `Q ≡ 0` on the arc gives Killing data by [8af2d63b] (real data, every sign of `h_F`, level 4; X73 v6
    ACCEPTED). For elliptic germs, M126 Thm 6 also gives them; it is stated for "an arc of an elliptic germ" (M126
    REVIEW v5, ACCEPTED).
  - Otherwise there is an open subarc with `Q ≠ 0`.
  - Only local Bishop frames are used.
- *Step 5 (quotient and equilibria).* Uses the flow X and `Ξ_4`; a stationary state has `k`, `g/K` and `c` constant.
  Local.
- *Step 6 (slope guard).* A constant slope gives constant `k`; otherwise both slope derivatives are nonzero on a
  subarc and [d5aef20e] applies. Local.
- *Step 7 (orbit closure).*
  - The kernel of evaluation on analytic germs of the subarc is prime and D-stable.
  - If the closure has dimension one, the orbit is algebraic. Then [c398917b] gives constant curvature, and
    [90f798f4] applies.
  - Local.
- *Step 8 (application of (T)).*
  - (T) is applied at the field's own profile, at every complex `h_F ≠ 0`. So M142's Link 4 costs nothing here: the
    dilation there can turn a physical `h_F < 0` into a positive or non-real normalised `h_F`, but (T) covers all of
    these.
  - The step is purely algebraic.
- *Step 9 is not used.* It is the only closed-axis step in M142 (a helix cannot close in R^3).

Conclusion of Link 2: on a subarc the level-≤5 data are stationary.
- `k = κ^2`, `a = g/K` and `c = Q̃` are constant.
- Hence `τ = Im(K'/K) = Im(a − 2c)` is constant.
- By analyticity, all of these are constant on `Γ_0`.

X73's `constant_curvature.md` confirms that its "Killing" means exactly this: constant `x = Re(g/K)` with constant `k`.

**Link 3. Constant data give `S = ½ L_u g = 0` on the arc. ACCEPTED.**
- *`σ` is `Re(g/K)`.*
  - M126 Thm 3(a) gives `F_1 = 2 Re(K̄ζ)` and `G_1 = 2 Re(ḡζ)`. So on `Γ`, in the Bishop frame, `∇F` and `∇G` have
    complex coordinates `2K` and `2g`.
  - Hence `σ := ⟨∇F,∇G⟩/|∇F|^2 = Re(K̄g)/|K|^2 = Re(g/K)`.
  - This is X80's dictionary. X80's referee checked it numerically (`generic_test.py`); I re-derived it here.
  - So `κ` and `σ` are constant.
- *The strain on the axis.* On `Γ`, `S(B,·) = 0` and `tr S = 0` leave two components:
  - `S_NN = −κ'/κ`;
  - `S_NL = −σ'/(2ν)`, with `ν = W/(4κ^2) ≠ 0`.

  Sources: X80 `result.md` (3) and l. 169-173; X80 REVIEW v3, ACCEPTED by hand.
- *Cross-check with M126 Thm 3(c)* (accepted in outline there; v3 ACCEPTED in X80):
  - M126 gives `S_nm = ½κ^2 a'` with `a = Re(−ḡ/(ω_0 K̄)) = −σ/ω_0`.
  - With `ω_0 = w_0/4 = κ^2 ν`, this gives `S_nm = −σ'/(2ν)`.
  - The two sources agree. Also `S_nn = −κ'/κ` agrees.
- Hence `S = 0` on `Γ_0`.

**Link 4. `S = 0` on an arc implies `u` Killing near `Γ`. ACCEPTED, by two independent routes.**
- *(a) X80's propagation [79ea58dd]* (`result.md` l. 68-123; X80 REVIEW v2; its referee re-derived it with
  coordinate Christoffel symbols).
  - It is stated for flat analytic metrics with `W ≠ 0` on `Γ`, any holonomy, and does not use closed fibres.
  - I re-read it. It uses:
    - flatness on a chart around the arc;
    - `S(B,·) = 0` and `tr S = 0`;
    - `κ > 0` and `ν ≠ 0`, both from `W ≠ 0`;
    - analyticity.
  - It uses no ellipticity and no closedness of `Γ`.
  - It gives `L_u g = 0` near `Γ_0`. By analyticity this extends to the connected tube.
- *(b) M126 Lemma 6.1(ii)* (M126 REVIEW v7, ACCEPTED).
  - Constant `κ`, `τ` and `Q̃` on an arc of a QS germ make `u` the generator of the screw motion along the helix, a
    Euclidean Killing field. The proof is induction with Lemma 4.2.
  - Applied to the developed germ of Link 0, it gives `L_u g = 0` on `U`. Analytic continuation then works as in (a).

**Link 5. Killing implies the area condition. ACCEPTED.** `u(|u|^2) = (L_u g)(u,u) + 2g([u,u],u) = 0`.

## Hypotheses matched

| Hypothesis | What the inputs need | What a flat QS vacuum tube gives |
|---|---|---|
| flat metric versus R^3 | Hierarchy, [38754102], [8af2d63b], [c398917b], [90f798f4], [a282cf5c]: statements on Taylor data along an arc of a Euclidean germ. X80's propagation: flat metrics. | Locally Euclidean, via the developing map on a simply connected neighbourhood of an arc. Holonomy is not used. |
| `h_F ≠ 0` versus `h_F = 0` | [38754102]: real `h_F ≠ 0`, either sign. | Ellipticity (6) is equivalent to `h_F < 0` (Link 1). So `h_F = 0` cannot occur in A, and nothing needs to cover it. |
| real versus complex data | real | real |
| local versus closed axis | All inputs are local on an arc. M142's only closed-axis step (step 9) is not used. | `Γ` is closed, but only one arc is used, plus analytic continuation. |
| regularity | Analytic germs: the orbit closure uses the domain of analytic germs; the propagation uses analyticity. | A is posed real-analytic. (Not needed, but true: for flat metrics analyticity is automatic in developing charts, since `B` is harmonic and `u = (∇F×∇G)/W` where `W ≠ 0`.) |
| `W ≠ 0` | needed (`κ > 0`, `ν ≠ 0`, `w_0 ≠ 0`) | hypothesis 4 |
| ellipticity | Used only as `h_F ≠ 0`. | hypothesis 6 |
| closed fibres | not used | hypothesis 5 (unused) |

## What it proves

**Local form (ACCEPTED, Links 0-4).**
- *Hypotheses.*
  - `g` is a real-analytic flat metric near a compact arc `Γ_0` of a field line of `B`.
  - `B` is a vacuum field: `dB♭ = 0`, `div B = 0`.
  - `u` is a normalised witness: `div u = 0`, `[u, B] = 0`, `g(u, B) = 1`.
  - On `Γ_0`: `B ≠ 0`, `u ∥ B` and `W ≠ 0`.
  - The normal Hessian of `ψ` (`dψ = μ(B, u, ·)`) is nondegenerate on `Γ_0`. This is equivalent to `h_F ≠ 0`, and
    elliptic means `h_F < 0`.
- *Conclusion.* `u` is a Killing field of `g` near `Γ_0`, and the Frenet data `κ > 0`, `τ` and `Q̃` are constant.
- *Hyperbolic axes.* The case `h_F > 0` needs no extra input: [38754102] and [8af2d63b] cover every sign of
  `h_F ≠ 0`, and Link 4 uses no sign.
- *In R^3.* This is the all-level germ form of [38754102]: every real-analytic QS vacuum germ along an arc with
  `W h_F ≠ 0` is Killing.

Consequences:
1. **Question A: yes.** It holds for every flat QS vacuum tube, with any holonomy, and without hypothesis 5. The
   equivalent forms listed in [d1f7594a] all hold: `[u, grad ψ/|grad ψ|^2] = 0`, `κ` and `σ` constant, and the
   single-point test.
2. **Question B: yes,** a third time. X80 verdict 1 and M139 Theorem B already proved it.
3. **Holonomy** (side remark, by hand).
   - In the elliptic case `τ = Ω cosh d ≠ 0` (M126 Cor. 3.1, ACCEPTED in M126 REVIEW v3). So in developing charts
     `u` generates a screw motion, and the developed axis is a non-planar circular helix.
   - If the holonomy around `Γ` were trivial, the developing map would descend to the tube, and `Γ` would map to a
     closed immersed curve with constant `κ` and `τ ≠ 0`.
   - M142 step 9's argument excludes that: `V = τT + κm` is constant, and `∮ V·T ds = τL ≠ 0`.
   - So **every flat QS vacuum tube has non-trivial holonomy**, as in the example of item 7 of the statement. In R^3
     there are none. This is (N) with `W ≠ 0`, re-derived, but not independently.

## What stays open

Inside Question A: nothing. Outside A:
1. **`h_F = 0`** (degenerate normal Hessian, `W ≠ 0`).
   - Local rigidity of real germs there is the real part of (R5) at `h_F = 0`, which is open ([4033d044], Missing
     (a); [30ee138c]).
   - Such an axis is not elliptic, so it is neither a flat QS vacuum tube nor an (N)-axis. Degenerate closed axes in
     R^3 belong to A0 [881d8f5d].
2. **`W = 0` on the axis.**
   - With a definite Hessian this means `κ ≡ 0`, since `dF` is `u`-invariant (X80 `result.md` l. 84-89). The axis is
     then a geodesic, which can close only with holonomy.
   - Hypothesis 4 excludes this case, and every input needs `w_0 ≠ 0`.
3. **Pressure.** [5c4e1065] (the area condition with pressure) is untouched.
   - X82 [256043c4] already reduces it, on flat analytic full-profile tubes, to `S = 0` on an arc. Its obstruction
     coefficient is `mν`.
   - So the same template would settle it for those tubes if real germs of some finite level with pressure were
     locally rigid. (R6_p) [c94dfb8a] asks this, and level 5 is not enough there ([1c5c866f]).
   - This paragraph is my reading, not a graded claim.
4. **Curved metrics.** Not touched; A fails there in general ([3ce08a68]).
5. **Strength.** The result is as strong as its inputs, chiefly (T) at `h_F ≠ 0` [a282cf5c]. That input is ACCEPTED
   on the reviews of 3-5 December, and I did not re-referee it.

## Proposed graph change (for the round's merge)

1. **New fact (preferred): split out the local form.**
   - *Proposed fields.*
     - title: "Real flat QS vacuum germs with W h_F != 0 are Killing (Q1)"
     - kind: side result
     - group: "Area condition"
     - status: proved
     - evidence: `[proved | ACCEPTED]`, verdict "Composition ACCEPTED, Links 0-5 (swarm/M143/result.md,
       Verdict, The chain)"
     - files: `swarm/M143/result.md`
     - depends_on: [38754102], [79ea58dd]
     - tool: [64f35a61]
   - *Statement.* Let g be a real-analytic flat metric near a compact arc Gamma_0 of a field line of a vacuum field B
     (dB^flat = 0, div B = 0). Let u be a normalised witness (div u = 0, [u, B] = 0, g(u, B) = 1), with B != 0 and
     u || B on Gamma_0, and W != 0 on Gamma_0. Assume the normal Hessian of psi (d psi = mu(B, u, .)) is
     nondegenerate on Gamma_0, equivalently h_F != 0. Then u is a Killing field of g near Gamma_0, and kappa > 0, tau
     and the Frenet quadrupole are constant on Gamma_0. In R^3 this is the germ form of [38754102].
   - *Notes.*
     - The proof is local: a developing chart, [38754102] for constant level-5 data, sigma = Re(g/K), and X80's
       propagation (or M126 Lemma 6.1(ii)).
     - Both signs of h_F are covered. h_F = 0 stays open with [30ee138c].
     - Not independent of (N): it uses the same (T) at h_F != 0.
   - *Minimal alternative.* No new fact; put the local form into [d1f7594a]'s statement and depend directly on
     [38754102] and [79ea58dd].
2. **[d1f7594a]: status open → proved.**
   - *Kind.* Change from open question to result.
   - *Title.* For example: "The area condition in vacuum on flat tubes holds: every flat QS vacuum tube is Killing
     (Question A; M139, X80, Q1)".
   - *Statement.* "Every flat QS vacuum tube (statements/area_condition_vacuum.md, any holonomy; closed fibres not
     used) has u Killing near Gamma, hence u(|u|^2) = 0. The equivalent forms (M139's [u, grad psi/|grad psi|^2] = 0;
     kappa and sigma = Re(g/K) constant on the axis; the single-point test [065f135c]) therefore all hold. Every such
     tube has non-trivial holonomy around Gamma."
   - *Evidence.* `[exact | ACCEPTED]` (level exact through [38754102]). depends_on: the new fact, or [38754102] and
     [79ea58dd].
   - *Notes.*
     - Replace "Probably settled ... Left open here until a referee confirms ..." by: "Confirmed (Q1, R17): a flat
       tube's data on any arc are real with w_0 != 0 and h_F < 0. Only the real, local, h_F != 0 part of (R5) is used.
       Not an independent proof of (N)."
     - Drop the counterexample profile ("A counterexample has alpha and beta' nonzero ...") and the Codazzi note: no
       counterexample exists. Optionally keep one line saying that these criteria predate the answer.
     - Replace "The flat formulation with holonomy is stronger than the project needs ..." by the holonomy
       consequence.
     - Keep the note on the vacuum analogue of [5c4e1065] and on the equivalence with `[u, N] = 0`.
3. **Notes on other facts. No status changes.**
   - [79ea58dd]: its chain note "(R5) ⇒ A (flat) ⇒ (N)" is now realised: [38754102] gives A ([d1f7594a], proved).
   - [4033d044] and [38754102]: the real `h_F ≠ 0` part holds in germ form for every flat metric (the new fact).
   - [5c4e1065]: its vacuum analogue is proved ([d1f7594a]).
   - [065f135c], [2b5e496e], [958cc407], [f1cc4d3d]: they stay proved, but they no longer serve as necessary
     conditions on a counterexample to A. [065f135c]'s level-≤4 clause keeps its content.
   - [46fd0f2d]:
     - Item (a), as M139 open question 3 reads (non-Killing occurrence on a flat tube with an elliptic axis), is void
       for tubes with `W ≠ 0`: none is non-Killing. The merge should confirm this reading.
     - Items (b) and (c) (shells, and local germs without an axis) stay open.
4. **Outside the graph, for the orchestrator.**
   - `statements/area_condition_vacuum.md` could carry an "Answer: A yes" pointer.
   - X80 REVIEW open question 1 and M139 REVIEW open question 1 are answered.
   - The R16 record's row "A, vacuum area condition" is now refereed.

## Errors and overstatements found

No mathematical error in the inputs I read. Points of precision:
- **[d1f7594a]'s note and the R16 row.** Their reading is right, and slightly too narrow. The composition needs no
  closed `Γ`, no closed fibres and no trivial holonomy, and it covers hyperbolic germs as well (these are not part of
  A).
- **X80 REVIEW, "Relation to the graph".** "(R5) ⇒ A (flat)" is correct as stated. Only the real, local `h_F ≠ 0`
  part of (R5) is used: real `h_F < 0` for A, either sign for the germ form.
- **The dictionary's "Closed fibres kept as a hypothesis".** Harmless, but unused by the answer.
- **M126 Thm 3(c).** The strain formula is accepted only in outline in M126 REVIEW v3. The composition uses it only
  as a cross-check; the load-bearing formula is X80's, which X80 REVIEW v3 ACCEPTED.
