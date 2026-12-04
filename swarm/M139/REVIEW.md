Last updated 2026-12-04 by the referee of M139 (Claude Opus 5.5)

# M139 review: the off-diagonal strain criterion on flat QS vacuum tubes (B proved; A open)

Refereed: `BRIEF.md`, `BRIEF_NOTES.md`, the statement `statements/area_condition_vacuum.md` and its dictionary,
`lane/result.md` (all of it, last written 11:37), `lane/NOTES.md`, and the scripts named in `result.md` Section 5
(read: `frameB.py`, `torusB.py`, `run_checks.sh`; the others rerun). As decided, files written after the resume at
12:44 (`poleF.py`, the NOTES entry of 12:51) are not part of the result and are not graded.

My scripts and logs are in `review/` (run with `swarm/sw run M139`, cores 0-3):
- `rerun_checks.txt`: the lane's `run_checks.sh`, unchanged, on a copy of the files in git. `angleD_sym_2.pkl` is not
  in git (over 2 MB); I regenerated it first with `python3 angleD_sym.py 2` (5 min 5 s). Then `run_checks.sh` ran in
  2 min 40 s and ended `ALL CHECKS PASSED`, including the Theorem D, D′, E checks. The regenerated pickle has another
  sha256 than `NOT_COPIED.txt` (f1db8356… against a7eef076…, 14905176 against 14874036 bytes): pickle bytes are not
  reproducible here, the checks that read it pass.
- `indep_B.py`, `indep_B.txt` (8 s; with `pz0`, 2.5 s): an independent derivation of Lemma 4, Lemma 5 and the
  Newton data of Theorem B and of Theorem B′ (branch `N(F)=0`). Another engine (sympy; the lane used its own
  `lp.py`), another route: Ricci from Christoffel symbols in coordinates, contracted with `B`, `X=B−Fu`, `N` (no
  orthonormal frame, no hand forms); second-order jets in the basis `(Dv, Dw, Dk, r_yy, r_yz, r_zz)`; the two
  relations as 4×4 determinants of the linear system for `(Dv, Dw, Dk)`, before solving for `(w,k)`.
- `indep_C_num.py`, `indep_C_num.txt` (10 s per point; 4-6 min per point for the cubic): the same route for the shell
  chart with `c = c_0 + t e^{−p}/m` (Theorem C) and with `c_0 = −p_z/p_y` (its branch `P≡0`), and for the cubic strain
  curve `c = c_0 + t e^{−p}/m + c_2/m^2 + c_3/m^3` (Theorem D (i)). The first-order relations are found as the left
  kernel of the coefficient matrix (dimension 2, not prescribed). After all total derivatives are taken, the jets of
  `p, c_0, t, c_2, c_3` are set to random rationals; `v, w, k, m` stay symbolic; the top-degree data are compared with
  the lane's closed forms (Step 3 of Theorem C). Theorem C: 3 points, branch `P≡0`: 3 points, cubic: 2 points, cubic on
  `P≡0`: 1 point; all agree.

## Summary

The decisive result, **Theorem B, is correct and new: on a flat QS vacuum tube (analytic, any holonomy, `W≠0`,
elliptic axis) `(L_u g)(u, grad ψ) = 0` forces `u` Killing.** I re-derived its inputs independently (the five Ricci
components of Lemma 4 and the Newton-polygon data of Lemma 5) and read every hand step. The mechanism is new for the
project: under the hypothesis only `m = |grad ψ|^2` depends on `χ`, two Ricci components become first-order
relations, and along a closed `u`-orbit the jet `(v, m)` lies on a plane algebraic curve. Newton polygons at
`m → ∞` give a common factor of degree 1 in `v`. That factor gives an autonomous scalar ODE `∂_χ m = g(m)` on a
circle, so `m` is constant. No integral and no sign condition is needed. The extensions (Theorem C: strain angle
constant along `u`-orbits; Theorem D: strain curve on a graph analytic at `1/m=0`) are correct; I re-derived their
Newton data at random rational jets. The pole results (D′ (b)-(d), Proposition E, the Fourier corollary) reproduce
and read soundly, but I did not re-derive them (in outline). **Question A, the brief's main target, is open**; the
lane reduces it to `[u, N] = 0` with `N = grad ψ/|grad ψ|^2`. It records where the sign fails (Section 4.3), as the
brief's early test of failure asked.

In `ℝ^3` the corollary of B (no (N)-pair with `W≠0` has `β'≡0`) also follows from the lane's elementary
Proposition 7 together with the accepted fact [9a2c8571]. The new content of Theorem B is therefore the flat
case with holonomy, plus the technique.

## Verdicts

Notation as in `result.md`: `α`, `β'` the two components of `L_u g` in the frame `(B/|B|, e_2, grad ψ/|grad ψ|)`;
`m=|grad ψ|^2`; `p=½log|B|^2`, `s=log f`; `σ` by `[N, B/|B|^2] = σ(u − B/|B|^2)`.

1. **Lemmas 1, 2, 3 and the quotient disk (Sections 1-2).** Lemma 1 (`β'=0` iff `[u,N]=0`), Lemma 2 (`G≢0`,
   `N(F)≢0` on `U*`), Lemma 3 (zero-shift chart, `g = dx^2/F + (m/F)(dx − f dy)^2 + dz^2/m`, `L_u g = (∂_x m/m)(e^2e^2 −
   e^3e^3)`, `σ = ∂_z log f`). **ACCEPTED.** I re-derived each by hand: the inverse metric with its determinant from
   `dψ = μ(B,u,·)`, the inversion, the bracket. Also the quotient-disk construction (`(F,G)` a submersion with compact
   fibre `Γ`; the fibres are single `u`-orbits, all with `χ`-period `T`).
2. **Lemma 4 (five components of `Ric=0` in the zero-shift chart).** **ACCEPTED.** `indep_B.py`: each hand form
   equals a Ricci component times a nonzero factor: (E11) `= (f^2/E^4) Ric(B,B)`, (E23) `= −(f/E^2) Ric(X,N)`,
   (E13) `= −(f/E^2) Ric(B,N)`, (E12) `= (f^2/E^4) Ric(B,X)`, (E32) `= (f^2/2E^2)(m Ric(N,N) − Ric(X,X)/(Fm))`,
   `E=e^p`. `Ric(B,B)`, `Ric(X,N)` contain no second derivative of `m`.
3. **Lemma 5 and the Newton data of Theorem B (Step 2).** **ACCEPTED.** `indep_B.py` gives `Δ ∝ f^2m^2p_z^2 − E^2p_y^2`
   (`E = e^p` in verdicts 2, 3, 7; the lane's `E` is `e^{−p}`).
   Both relations are cubic in `v`. Up to a common shift of the `m`-degrees (`+5` for `Z_a`, `+7` for `Z_b`) and a
   common factor (`−8E^{12}f^4p_z^4`, resp. `8E^{14}f^6p_z^6`), every vertex coefficient is the lane's. Root orders
   at `m→∞`: `{2,2,≤0}` for `Z_a` and `{2,1,1}` for `Z_b`. Only one common root is possible, so the common factor has
   degree `≤1` in `v`.
4. **Theorem B.** **ACCEPTED.** I read Steps 1-3 of 3.1 line by line. The common irreducible factor comes from zeros
   accumulating on the closed orbit and Bézout over `ℝ` (coprimality survives the extension to `ℂ`). Step 2 bounds the
   degree from the root multisets. Step 3: `v=V(m)` except at finitely many `m`, then `∂_x m = g(m)` with `g` rational.
   Every interior value of `m` is reached once with `∂_x m ≥ 0` and once with `∂_x m ≤ 0`, so `g≡0`. The case `σ≡0`
   (3.2) I re-derived by hand from the verified Lemma 4: (E23) and (E12) become linear in `n=1/m`; the mean mode,
   `p_Y = θ(Y)μ(z)`, the zero `Y_*` of `θ` in `{G=0}` (where `F` is a regular parameter, so `p_z≠0`), `n_k = a(p)n̄`, and
   `a'=0` from the order of `θ` at `Y_*`. Scope as stated: analytic, flat (only five components used), any holonomy,
   `W≠0`, elliptic axis, closed `u`-orbits (automatic here).
5. **Proposition 6 (`σ≡0` never occurs under B).** **ACCEPTED** (by hand from Lemma 4; the reductions are also
   `torusB.py`'s second assertion, rerun).
6. **Proposition 7 (a constant strain angle forces `L_u g = 0` on `Γ`; no flatness).** **ACCEPTED** (by hand). Its
   ingredients: continuity of `S = L_u g` at `Γ`, `e_3 → Hξ/|Hξ|` onto the unit circle of the normal plane, the
   linear system for `(a,b)` with determinant 1, and `u(g(grad φ_1, grad φ_2)) = −S(grad φ_1, grad φ_2)` for
   `u`-invariant `φ_i`. With `G=0` on `Γ`, `κ = |grad F|/2F`. It uses only `div u = 0`, `S(B,·)=0` and the definite
   Hessian of `ψ`. Scope: any metric, any constant `θ_0`, hypothesis on a punctured neighbourhood of `Γ`.
7. **Theorem B′ (shells).** **ACCEPTED.** (a) branch `N(F)≢0`: as 3.1. Branch `N(F)≡0`: `indep_B.py pz0` reproduces
   the lane's data (`Z_a` points `(2,1),(1,1),(0,3)`, both roots of order 1; `Z_b` points `(2,1),(1,3),(0,≤3)`, roots of
   order 2 and `≤0`; factor `8E^{10}/p_y` resp. `−8E^{12}`). No common root, so this branch needs no closed orbits.
   (b) as 3.2 and Proposition 6, with `dF∧dG≠0` used exactly where stated.
8. **Remark 3 of 3.5 (B holds without closed orbits where `7σ − N(p) + N(log|p_y|) ≢ 0`).** **ACCEPTED.** From my
   vertex coefficients, the order-2 root of `Z_b`, `λ = −p_z q s_z/(2p_y)`, satisfies the order-2 edge equation of
   `Z_a` iff `p_z^3q^2s_z(7s_z − p_z + p_yz/p_y) = 0`. Then Step 4 of Theorem C applies.
9. **Lemma 8 and Theorem C (generic branch `σ_t≢0`, both cases `P≢0`, `P≡0`).** **ACCEPTED.** By hand: Lemma 8,
   `σ_t = S` (from `[N_t,B] = 2PB − SX`), the Newton-Puiseux argument, the identities
   `t q_b − (2Ttμ+5t^2+3) q_a = 12Tμ`, `t q_a' + q_b' = −6q_a(ν)`, `t q_a' + (4tν−5)q_a(ν) = 20ν`, and Step 4.
   Independently (`indep_C_num.py`, another engine and route; the dimension 2 of the first-order relations comes out
   of the computation): `Δ = 4T(F m^2P^2 − Tp_y^2)` and the degrees and upper-edge coefficients of both relations equal
   the lane's up to one common shift and factor per relation, at 3 random rational points (case `P≢0`) and 3 points
   (case `P≡0`). Scope: local, flat, `t≢0` `u`-invariant, `G≢0`, `σ_t≢0`.
10. **Addendum to Theorem C (`σ_t≡0`, closed orbits, outside three sub-branches).** **Accepted in outline.** The
    Newton argument is sound given its data: `Z_a` roots of order `{1,1,≤0}`, `Z_b` of order `{½,½,≤0}`, so at most
    one common root, and then Step 3 of 3.1. The data come from `poleS.py` (exact, rerun), not re-derived. Missing for
    ACCEPTED: an independent computation of the layers on `S≡0`.
11. **Theorem D (strain curve `c = Φ(1/m)`, `Φ` analytic at 0).** **ACCEPTED.** I read the reduction (ii) to the
    cubic. The relations use `Φ` only through derivatives of order `≤3`, and the map from the cubic's jets to the
    `φ_b^{(i,j)}` is triangular and invertible for `n≠0`. The replacement `ĉ(n)` changes only terms of lower degree,
    because the `ĉ_a` are analytic at `n=0`. The resultant step (iii) is sound. Independently (`indep_C_num.py cubic`,
    2 points): for the cubic the terms of top total degree in `(v,m)` are those of Theorem C, with no `c_2, c_3`, and
    the `v^3`-point of `Z_a` lies strictly below the edge. Case `P≡0`: `poleP.py` (rerun) plus the hand argument
    `ĉ_0 = c_0 + O(n^4)`, and the cubic on `c_0 = −p_z/p_y` at one random point
    (`indep_C_num.txt`, last run).
12. **Theorem D′ (simple poles of `|grad ψ|^2` on complexified `u`-orbits).** (a) **ACCEPTED** (same data as Theorem
    D; inserting `v = λm + O(1)` gives `q_a(μ) = q_b(μ) = 0`, hence `μ=0`, `t_*=0`, and `q_b(0)=3≠0`; checked).
    (b), (c), (d) **accepted in outline**: their data come from `poleD.py`, `poleP.py`, `poleS.py` (exact, rerun), not
    re-derived. The continuation form is a remark.
13. **Proposition E (poles of order `k≥2`) and the Corollary on finite Fourier series in `χ`.** **Accepted in
    outline.** I read the exponent bookkeeping (`ω ≤ a^* − b^*θ`, equality iff in TOP and `d=0` or `ε=θ`) and the
    Corollary's reduction (`v = O(1)` at `s = e^{−iκχ} = 0`, `γ_0, γ_1`, `t_* = e^p(b_0−γ_0m_0)`). The closed forms
    `L(λ,θ)`, `L_0` are `poleTh.py`'s, rerun, with the exact rational evaluation near the pole and `poleK.py` for
    `k=2,3,4`. Missing for ACCEPTED: an independent computation of the leading coefficients.
14. **Next two orders at poles of order 2, 3 (`poleN.py`).** **CLAIM** (exact computation, rerun, not re-derived).
15. **Section 4.1 (equivalent forms of A).** **ACCEPTED**, given [6628b8e7] and Theorem B. Question A is equivalent
    to `[u,N]=0` on every flat QS vacuum tube.
16. **Section 4.2 (flatness on a whole torus: (G), (E23g), (E13g), (E12g), (E11g), (E13m), (E23m)).** Exact
    computation by the lane (`frameA.py`, `torusA.py`; numerically `numcheck.py`), rerun. My `indep_C_num.py` (same
    chart, own Ricci tensor) reproduces the relations the lane built from them under the hypothesis of Theorem C, an
    indirect check of (E11g)-(E32g). A tool, **CLAIM**-level as a list of formulas. The jet count
    ("free jets 7, 4, 2") is **heuristic**.
17. **Section 4.3, Codazzi contracted with `u`: `∫_T α II(e_1,e_1) dA = 0` on every flux torus.** **ACCEPTED** (by
    hand: `A = II − (tr II)h` is divergence-free by Codazzi; `div_h A(u,·) = ⟨A, ½L_u h⟩`; `L_u h = −α e^2⊗e^2`; so
    `div_h A(u,·) = ½α II_11`). It needs only `Ric(ν,·)|_T = 0`. The `B`-version and the Sturm-Liouville remarks:
    CLAIM. The record of where the sign fails is accurate.
18. **Section 6 sketch (axis excludes sub-branch 2 of the Addendum).** Labelled "not checked"; not graded.

## Errors and overstatements

No mathematical error found. Points to correct or note:
- `result.md` Section 5 (first paragraph) and `run_checks.sh` line 20: the checks for Theorems D, D′, E
  (`checkD`, `flatcheckD`, `pointCD`, `poleP`, `poleS`, `poleD`, `poleTh`, `poleK`, `poleN`) run only if
  `angleD_sym_2.pkl` is present. It is not in git (`NOT_COPIED.txt`). From a checkout, `run_checks.sh` skips them
  silently and still prints `ALL CHECKS PASSED`. Correct statement: first run `python3 angleD_sym.py 2` (5 min); then
  all checks pass (`review/rerun_checks.txt`). The sha256 in `NOT_COPIED.txt` does not reproduce (pickle byte
  order); the content does.
- `result.md` Section 3.2, Remark 3, and the Summary ("in `ℝ^3` the hypothesis can then never hold"): correct. It
  is also a corollary of Proposition 7 and [9a2c8571] without Theorem B (see Relation to the graph). Not an error,
  but the Euclidean statement should not be counted as new evidence from Theorem B.
- Section 5, evidence grades: Theorem D′ (b)-(d), Proposition E and the Corollary are graded "proved" by the lane.
  Their computational inputs are internally checked only (in outline above).
- Section 4.1, item 2: "this quantity is `2F` times `κ_n/|grad ψ|`" holds up to sign (`II_11 = −√m P_1`).
  Incidental.
- `NOTES.md` 12:51 (after the resume, not part of the result) states that simple poles with `c` regular are
  impossible when `dF∧dG≠0`. This is unchecked and must not be quoted as a result.

## Relation to the graph

The graph has no fact for the vacuum form of A or B (dictionary). Nothing in the graph is contradicted.

- **Verdicts 1-5, 7, 8: new fact.** Proposed text:
  **"Off-diagonal strain forces Killing on flat QS vacuum tubes and shells (M139 Theorem B)"**, proved | ACCEPTED.
  Let `(M,g,B,u,Γ)` be a flat QS vacuum tube (`statements/area_condition_vacuum.md`: analytic, `g` flat with any
  holonomy around `Γ`, `B = grad χ` harmonic, `u` with `div u = 0`, `[u,B] = 0`, `g(u,B) = 1`, `Γ` an embedded closed
  orbit with `W ≠ 0`, `dψ = μ(B,u,·)` with definite normal Hessian on `Γ`). If `(L_u g)(u, grad ψ) = 0` near `Γ`, then
  `L_u g = 0` near `Γ`. Only five Ricci components are used: `Ric(e_1,e_1)`, the three mixed ones and
  `Ric(e_3,e_3) − Ric(e_2,e_2)`, with `e_1 = B/|B|`, `e_3 = grad ψ/|grad ψ|`.
  Shell form (Theorem B′): on a flat analytic vacuum shell with items 1-2, closed `u`-orbits (a circle bundle over a
  surface) and `ω = μ(B,u,·)` nowhere zero, the same hypothesis gives `L_u g = 0` when `dF∧dG ≢ 0` and `σ ≢ 0`; `σ ≡ 0`
  is impossible when the leaves of `ker ω` are compact tori and `dF∧dG ≠ 0` everywhere.
  Mechanism: under the hypothesis only `|grad ψ|^2` depends on `χ`. Along a closed `u`-orbit the jet `(D log|grad ψ|,
  |grad ψ|^2)` lies on a plane algebraic curve, and Newton polygons at `|grad ψ| → ∞` reduce it to `∂_χ m = g(m)` on a
  circle.
  Evidence: `swarm/M139/lane/result.md` Sections 1-3 (Lemmas 1-5, Theorem B, Theorem B′, Proposition 6), M139 REVIEW
  verdicts 1-5, 7, 8. Lemma 4 and the Newton data were re-derived independently: `swarm/M139/review/indep_B.py`,
  `swarm/M139/review/indep_B.txt`.
  Notes: for metrics of domains in `ℝ^3` the hypothesis never holds near an elliptic closed axis with `W≠0` (a
  Killing `u` would be a rotation). This also follows from Proposition 7 below and [9a2c8571]. The vacuum analogue of
  [2f603818], which stays open with pressure; add a note there ("vacuum analogue proved on flat tubes and on vacuum
  shells of compact flux tori with `dF∧dG≠0`, M139"). Generically no closed orbits are needed: B holds locally where
  `p_y p_z σ (7σ − N(p) + N(log|p_y|)) ≠ 0` (Remark 3 of 3.5).
- **Verdict 6: new fact.** Proposed text: **"A constant strain angle forces `L_u g = 0` on the axis (M139
  Proposition 7)"**, proved | ACCEPTED. Setting: a QS vacuum tube along a closed elliptic axis `Γ`, any metric, no
  flatness. Suppose `cos 2θ_0 · β' = sin 2θ_0 · α` on a punctured neighbourhood of `Γ` for a constant `θ_0` (`θ_0 = 0`:
  `(L_u g)(u, grad ψ) = 0`; `θ_0 = π/4`: the area condition). Then `L_u g = 0` at every point of `Γ`, so
  `|grad F|^2`, `g(grad F, grad G)`, `|grad G|^2` and the curvature `κ = |grad F|/2F` of `Γ` are constant on `Γ`.
  Corollary with [9a2c8571]: in `ℝ^3` no pair as in (N) with `W|_Γ ≠ 0` has a constant strain angle near `Γ`, in
  particular neither `β' ≡ 0` nor `α ≡ 0` (the latter known from X65). Evidence: `swarm/M139/lane/result.md` Section 3.3,
  M139 REVIEW verdict 6 (by hand). Place it under (N) [2f15dd88] as a note or part, referenced from [9a2c8571].
- **Verdicts 9-13: new fact** (necessary conditions on a non-Killing flat tube). Proposed text: **"The strain curve
  of a non-Killing flat QS vacuum tube is not straight and not an analytic graph over `1/|grad ψ|^2` (M139 Theorems
  C, D, D′)"**. Statements and grades:
  - Theorem C, proved | ACCEPTED: on a flat analytic `V` with items 1-2 and `dψ≠0`, if `β' = tα` with `t≢0`
    `u`-invariant, `G ≢ 0` and `σ_t ≢ 0`, then `L_u g = 0` (local; no closed orbits, axis or tori).
  - Addendum (`σ_t ≡ 0`, closed orbits, outside three sub-branches): accepted in outline.
  - Theorem D, proved | ACCEPTED: the same conclusion if `c = g(grad ψ, grad τ)/|grad ψ|^2 = Φ(1/|grad ψ|^2)` along the
    orbits with `Φ` analytic at `0`, `t = e^p ∂_nΦ(0) ≢ 0` and `S ≢ 0`.
  - Theorem D′ (a), ACCEPTED, and (b)-(d), in outline: at a simple pole of `|grad ψ|^2` on a complexified orbit where
    `c` is regular, `S_* ≡ 0`, or `t_* ≡ ±i` with `c_2 ≡ 0` or `P_* ≡ 0`.
  - Proposition E and the Corollary on finite Fourier series in `χ`, accepted in outline: explicit necessary
    conditions at poles of order `k≥2`, and on the top Fourier coefficients.
  Evidence: `swarm/M139/lane/result.md` Sections 3.5-3.6, M139 REVIEW verdicts 9-13; the Newton data of C and D
  re-derived at random rational jets: `swarm/M139/review/indep_C_num.py`, `swarm/M139/review/indep_C_num.txt`.
  Notes: in the unknowns `(lam, b)` of the shell chart, Theorems B, C and the shell theorem exclude every straight
  segment of the closed curve `χ ↦ (|u|^2, g(grad ψ, grad τ))`, up to the degenerate branches. It could be one
  fact with the next item.
- **Verdict 15 with A: new open fact.** Proposed text: **"The area condition in vacuum on flat tubes (Question A of
  `statements/area_condition_vacuum.md`)"**, open. Equivalent (proved | ACCEPTED, given [6628b8e7] and the B fact):
  on every flat QS vacuum tube the normalised gradient `N = grad ψ/|grad ψ|^2` commutes with `u`. A counterexample has
  `α` and `β'` nonzero on an open dense set, a strain angle that is not constant along the `u`-orbits on any open set
  (Theorem C, outside its degenerate branches), and a strain curve that is not an analytic graph over `1/m` (Theorem
  D). For `ℝ^3` it is (N) with `W ≠ 0` [2f15dd88] (dictionary). For flat metrics it is the analytic all-level form of
  the conclusion of (R5) [4033d044], [90f798f4]. It is the vacuum analogue of [5c4e1065].
- **Verdict 17: evidence line for [6628b8e7]** (Notes) or for the open fact above: "On every flux torus of a metric
  with `Ric(ν,·)|_T = 0`, `∫_T α II(e_1,e_1) dA = 0` (Codazzi contracted with `u`; M139 result.md 4.3, REVIEW verdict
  17). It couples the two strain components but has no sign, because `II(e_1,e_1) ∝ g(grad ψ, grad|B|)` changes sign
  on every torus near the axis."
- Verdicts 14, 16, 18: CLAIM, tools or heuristic; not to enter as facts.

## Open questions

1. (Question A, open.) On every flat QS vacuum tube, does `[u, grad ψ/|grad ψ|^2] = 0` hold?
2. Does the off-diagonal criterion [2f603818] hold with pressure? The zero-shift chart exists on the full-profile
   MHS bundle, and the same Newton-polygon mechanism may apply.
3. The open sub-branches of Theorem C at `σ_t ≡ 0` (`t≢0`): `N_t(|B|^2) ≡ 0`; `N_t^2(|B|^{−1/2}) ≡ 0`;
   `P N_t(t) ≡ t(4N_t(P) − P^2)`. Can they occur on a flat tube with an elliptic axis (the lane's unchecked sketch says
   only on axis data of codimension two)?
4. Theorem B′: `σ ≡ 0` on vacuum shells whose flux surfaces are not compact, or where `dF∧dG` vanishes along a curve.
5. Local germs with `β' = 0` and rank two without closed `u`-orbits on the locus `7σ − N(p) + N(log|p_y|) ≡ 0`: do
   non-Killing ones exist? A finite elimination in the 3-jets of `(p, s)`; a special case of the far-from-symmetry
   question [b4e9106f].
6. Which singularities must `|grad ψ|^2` have on the complexified `u`-orbits of a non-Killing solution? In particular,
   which pole type, if any, do the real non-Killing solutions of levels `≤ 4` ([42a45e8c], P*) realise?

## What it answers

- The statement asked A and B. **B: answered, yes**, for every flat QS vacuum tube (both the `ℝ^3` and the holonomy
  case), and on vacuum shells of compact flux tori with `dF∧dG≠0`. **A: not answered.** The lane proved more than B
  (Theorems C, D: any strain angle constant along the `u`-orbits, any analytic strain graph). These are necessary conditions on a
  counterexample to A, not a proof of A. The lane's own reading is right: the mechanism needs a first-order relation
  between `m` and `c` along the orbit, and A supplies none.
- The early test of failure was met honestly. The whole-torus identities (Codazzi with `u` and `B`, Gauss) have no
  sign (4.3). The lane recorded which components it combined and moved to B, as the brief allowed.
- Premise. The brief's target A is the vacuum form of [5c4e1065]; in `ℝ^3` it is (N) with `W≠0`, a main open question.
  The flat formulation with holonomy is stronger than what the project needs: a flat non-Killing tube with holonomy
  would refute A without touching (N). So a counterexample search should stay Euclidean, and a proof attempt may
  use flatness only. B as posed is the vacuum analogue of [2f603818]. By itself it does not change the status of (N),
  (AX) or (AX_p). It reduces A to one commutation condition, and its `ℝ^3` consequence was already reachable through
  Proposition 7 and [9a2c8571]. The dictionary is accurate; its claim that a proof on the filled tube is weaker than
  one on shells is moot, since the lane proved both.
- Consequences if the results hold as stated (they do): a non-Killing flat QS vacuum tube, Euclidean or not, has both
  strain components nonzero on an open dense set and a strain angle that varies along the `u`-orbits. Its closed
  strain curves `χ ↦ (1/|grad ψ|^2, g(grad ψ,grad τ)/|grad ψ|^2)` lie in no straight line and on no analytic graph over
  `1/m=0` (up to the listed degenerate branches). Where `1/m` continues to complex `χ`, its zeros are of the special
  types of D′ and E. For (N) this adds necessary conditions only.

## Tools and techniques

- **The zero-shift and shell charts.** On a flat QS vacuum tube the whole non-Killing freedom is two functions along
  the `u`-orbits: `m = |grad ψ|^2` and the shift `c = g(grad ψ, grad τ)/|grad ψ|^2`. The metric is
  `dχ^2/F + (m/F)(dχ − F dτ + F c dψ)^2 + dψ^2/m` with planar `F`. This is a compact way to write any vacuum strain
  hypothesis as a relation between `m` and `c`.
- **Closed orbit plus algebraic curve gives an autonomous ODE.** It is the first mechanism in the project that uses
  the closed fibres without an integral sign condition. Wherever a hypothesis makes the orbit's jet move on a plane
  algebraic curve, Bézout and the "every value is passed going up and coming down" argument force constancy. The
  common factor is bounded by Newton-Puiseux at an asymptotic regime of the relations (here `|grad ψ|→∞`), which
  needs only the top-degree coefficients. It should be tried on the pressure version of B and on any other one-scalar
  strain hypothesis (e.g. `u(|grad F|^2)=0`).
- **Complexified fibres.** The poles of `|grad ψ|^2` at complex times of the flow of `u` are a Painlevé-type test
  ground. The data needed are in `angleD_sym.py`'s output (regenerable in 5 min).
- The independent route of `review/indep_B.py`, `review/indep_C_num.py` is general: from any chart with one
  `χ`-dependent unknown, it gives the first-order relations as a left kernel and the second relations as 4×4
  determinants.

## Important

- Nothing in the graph is shown wrong or incomplete.
- New, ACCEPTED: the vacuum analogue of [2f603818] holds (Theorem B on flat tubes, Theorem B′ on vacuum shells with
  `dF∧dG≠0`). The graph merge should record it (proposed text above) and add a note to [2f603818], which stays open
  with pressure.
- New, ACCEPTED and elementary: Proposition 7. A constant strain angle forces `L_u g = 0` on the axis in any metric,
  so with [9a2c8571] no (N)-pair with `W≠0` has a constant strain angle near `Γ`.
- Reproducibility: from git, `run_checks.sh` skips the Theorem D, D′, E checks silently because `angleD_sym_2.pkl` is
  not committed. Regenerate it first with `python3 angleD_sym.py 2` (5 min).

## Next steps

1. **Lane: the off-diagonal criterion with pressure [2f603818].** The zero-shift chart on the full-profile MHS
   bundle, the analogue of Lemmas 4-5, and the Newton step. Cheap: sympy or the lane's `lp.py`, 2 GB, no cluster,
   4 h. My `indep_B.py` is a ready second route. If it works it closes [2f603818] on filled tubes. Proposition 7
   probably carries over to pressure as well: `κ = |grad F|/2F` still holds on the axis because `grad p = 0` there.
   Together with a constant-curvature exclusion for closed axes with pressure, if one exists in the graph, this
   would give a direct Euclidean corollary.
2. **Short task (lane or referee): the direct pole expansion of the unfinished `NOTES.md` 12:51 entry.** At a pole
   `m = s^{−k}`, expand (E23g), (E32g), (E11g) themselves rather than `Z_a, Z_b`. The lane noted that the relations
   lose information there, and claims, unchecked, that simple poles with `c` regular are impossible when
   `dF∧dG ≠ 0`. If true, the three exceptional types of D′ and the class `K=1` of the Fourier corollary are empty.
   One to two hours with `angleD_sym_2.pkl`.
3. **For A (my idea).** By finite type, the transverse jet of `(m, c)` over a point of the quotient evolves along the
   `u`-orbit by a polynomial vector field on the compatibility variety. A non-Killing tube is a family of nonconstant
   periodic orbits, and B is the case where this variety is a curve. The lane estimates the closed system at jet order
   4-5, dimension about 13. Rather than eliminating, compute only the leading behaviour as `m → ∞` and `m → 0` (the
   lane's 6(a)). The quantity to look for is a first integral or a Lyapunov function along these orbits. The
   Codazzi identity of verdict 17 is a weighted mean-zero statement of this kind; its family with weights `φ(F, ψ)`
   (the lane's 6(c)) may determine the mean shift.
4. **A Painlevé-type test on the known non-Killing data** (the lane's Section 6): which pole type of D′/E do the real
   non-Killing solutions of levels `≤4` (P*, [42a45e8c]) realise on their complexified orbits, and does that type
   survive at level 5? It is a finite computation at each level, with M126's near-axis engine and the relations in
   `angleD_sym.py`. It is speculative: nothing forces poles to exist.
