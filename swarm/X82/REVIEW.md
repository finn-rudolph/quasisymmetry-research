Last updated 2026-12-04 by the referee of X82 (Claude Opus 5.5)

# X82 review: pressure by X80's local method (off-diagonal criterion proved on filled tubes; area condition reduced to two axis functions, open)

Refereed: `BRIEF.md` (no brief writer, by the user's decision; the brief points to the X80 and M139 reviews),
`result.md`, `proof.md` (all of it), `NOTES.md`, `check.py`, `check.txt`, as committed at a66c3ff. For comparison:
`swarm/X80/REVIEW.md`, `swarm/X80/lane/result.md` (the proof of B and the propagation), `swarm/M139/REVIEW.md`, graph
facts [2f603818], [5c4e1065], [cd3e43ce], [6628b8e7], [6bac4c5a], [d062b43e], [190c9e49], [5120c321], [4b61b244],
`statements/AXp.md`, and `swarm/M141/result.md` (running lane, for placement only).

My scripts and logs are in `review/` (all run with `swarm/sw run X82`, cores 0-3, 2 GB):
- `rerun_check.txt`: the lane's `check.py`, unchanged, run as a copy from git (`check_copy.py`): the output equals
  `check.txt` line for line; `real 0m53s`.
- `propagation_p.py`, `.txt` (76 s): a second route to the propagation coefficient. X80's referee's Christoffel
  script (`swarm/X80/review/propagation/propagation_check.py`: Euclidean metric in Frenet tube coordinates,
  coordinate Christoffel symbols, full Saint-Venant tensor) with the transverse gradient of `B` made asymmetric:
  `B_1 = A11 x + A12 y`, `B_2 = A21 x + A22 y`, four independent functions of `s`.
- `axis_identities.py`, `.txt` (5 s per jet): a check of the axis identities (1), (2), (3), (5) and of the AX_p
  crossing dictionary from the equations on. It solves the Cartesian residuals of `statements/AXp.md` Sec. 3.2
  (`curl B = -P(psi) u - l(psi) B`, `div B = 0`, `B.grad psi = 0`, `G.grad F = 0`) exactly over Q, degree by degree,
  at a generic axis-type point with no stellarator symmetry (normal form only `B(0) = e_y`, `psi(0) = 0`,
  `grad psi(0) = 0`), the free coefficients drawn at random. Then it computes the axis as the field line of `B`
  through 0, its Frenet data, and every quantity of the identities, exactly (with square roots). Mode `sym`: a
  stellarator-symmetric crossing in the normal form of `AXp.md` 4.1.

## Summary

All three parts of the brief are answered, and I found no mathematical error.

- **(a) The off-diagonal criterion with pressure holds on analytic flat full-profile filled tubes** around a
  nondegenerate elliptic axis (ACCEPTED). X80's local proof transfers as X80's referee predicted (X80 REVIEW,
  Important 3). The lane replaces X80's weighted maximum argument by a positive Fischer inner product, a shorter
  proof of the same polynomial lemma, and I checked it by hand.
- **(b) The propagation from the axis survives the current** (ACCEPTED). The obstruction coefficient is
  `m nu`, with `nu = tau + <nabla_L B, N>/b`: the off-diagonal entry `<nabla_L B, N>`, not the vacuum
  `<nabla_N B, L>`, which differs from it by the tangential current. The lane's identity `nu = -Hess Psi(L,L)/F_0`
  shows it never vanishes on an elliptic axis. I confirmed the coefficient by a second route (Christoffel symbols,
  asymmetric gradient). I confirmed the identity exactly on random jets of the pressure equations, generic and
  stellarator-symmetric.
- **(c) The area condition with pressure [5c4e1065] reduces, on analytic Euclidean filled tubes with a closed
  elliptic axis, to the constancy of two axis functions:** the curvature `kappa` and the mixed normal Hessian
  `Hess Psi(N,L)` (or `Hess p(L,L)` and `Hess p(N,L)` when `P'_0 != 0`) (ACCEPTED). The question itself stays open, as
  the lane says. There is no single-point test with pressure.

The results are the exact pressure analogues of X80's ACCEPTED vacuum results (B, the reduction, the axis
identities), plus the crossing dictionary to (AX_p). In the AX_p normalisation, `s_0 = S(N,L) = -sigma'(0)/g_0`. So
(AX_p)(i) ("`s_0 = 0`") says exactly that the axial derivative of the mixed normal Hessian vanishes at every crossing.

## Verdicts

Notation as in `proof.md`. `S = ½ L_K g`, `H = |B|^2`, `G = B(H)`, `F = g(B,K) = F(Psi)`, `B×K = n = grad Psi`,
`J = curl B = -P'(Psi) K - F'(Psi) B`. On the axis `B = bT`, `K = aT`, `F_0 = ab`, `(N, L = T×N)` the Frenet frame,
`A_ij = <nabla_{e_j} B, e_i>/b` with `(e_1, e_2) = (N, L)`, `nu = tau + A12`, `sigma = kappa'/kappa + A11`,
`W = mu(grad H, grad G, B)`.

1. **Off-diagonal theorem** (`result.md` item 1; `proof.md`, "The off-diagonal equation on a transverse plane").
   Statement: a flat, oriented, analytic metric on a connected tube about a curve `Γ`. On the tube, analytic `B` and
   `K` with `[K,B] = 0`, `div K = 0`, `L_K B^flat = 0` and `B×K = grad Psi`. Also `B != 0` on `Γ`, and `Psi` critical on
   `Γ` with definite normal Hessian. If `(L_K g)(K, grad Psi) = 0` near an arc of `Γ`, then `K` is Killing on the
   tube. No current equation, closed fibres, `W != 0` or curvature is needed. Any holonomy is allowed, and `K` may
   vanish on `Γ`. **ACCEPTED.**
   - Checked by hand, line by line: `S(B,·) = 0` and `tr S = 0`. Next, `v = K - FB/H = n×B/H` from
     `(B×K)×B = HK - FB`, so `S(n,K) = S(n,v)`. `B` is tangent to `Γ`, because `Hess Psi(B,·) = 0` there. The
     leading terms `n = (d1 x, d2 y, 0)` and `v = (d2 y, -d1 x, 0)/b`, and the degree-`(m+2)` coefficient
     `2 d1 d2 xy U = (d1^2 x^2 - d2^2 y^2) V`; the neglected terms (`n_3, v_3 = O(r^2)`, `S_3i = O(r^{m+1})`) do not
     reach that degree.
   - The coprime factorisation and the plane Saint-Venant identity `D1 U + D2 V = 0`. The Fischer adjoints
     `∂_x* = |d1| x`, `∂_y* = |d2| y` (by pairing `x^{i+1}y^j` with `x^i y^j`), so `D1* = d1^2x^2 - d2^2y^2`, and
     `D2* = 2 d1 d2 xy` when `d1 d2 > 0`. Hence `0 = ||D1* q||^2 + ||D2* q||^2`, so `q = 0`.
   - The lane's `check.py` confirms the adjoint relations on all monomial pairs of degree ≤ 6 (rerun). The equation
     on `q` is X80's equation (2). X80's weighted maximum argument (X80 REVIEW verdict 1, ACCEPTED) is a second,
     independent proof of the same lemma.
   - The inputs `[K,B] = 0`, `div K = 0`, `L_K B^flat = 0` hold for `K = tau(p) u` by [cd3e43ce]
     (`div(tau(p)u) = tau' u(p) = 0`, `[tau(p)u, B] = -tau' B(p) u = 0`).
2. **Axis data with current** (`proof.md`, "What the current contributes on the axis"; `result.md` item 2).
   **ACCEPTED.**
   - `a, b` are constant on the core (`H` constant since `K(H) = 2S(B,B) = 0`), and
     `grad H = 2b^2 kappa N` (from `nabla_B B = grad(p + H/2)` and `grad p = 0` on `Γ`).
   - `kappa > 0` everywhere or `≡ 0` on the core (the zero set of `dH` is invariant under the flow of `K`).
   - If `K = 0` on the core, the core is a geodesic. This is X76's case (ii) under the two-term condition
     [d062b43e], here with a self-contained proof: `dF = 0` puts `im ∇K` in `B^⊥`, `B×∇K = Hess Psi` makes it all of
     `B^⊥`, and `d(K(H)) = 0` kills `dH` on `B^⊥`.
   - (2): `b(A21 - A12) = J_T = -P'_0 a - F'_0 b`.
   - (1): `grad G = bt(sigma N + nu L)` and `W = 4 b^6 kappa^2 nu`.
   - (3): from `F G = <n, grad H × B> + H K(H)` (`B×n = FB - HK`), with `q_H = -btL`:
     `sigma = -Hess Psi(N,L)/F_0` and `nu = -Hess Psi(L,L)/F_0 != 0`.
   - `kappa^2 nu` is constant on the core, because `W` is `K`-invariant.

   I re-derived every step by hand. Exactly, on solutions of the equations (`axis_identities.txt`), all identities
   vanish at 4 random generic jets and 2 random stellarator-symmetric crossing jets of stage 4 (all conditions of
   degree ≤ 2): (2), `grad H(0) = 2b^2 kappa N`, (3a), (3b), (1), (5a), (5b), and `S(T,·) = 0`, `tr S = 0`. The
   jets have `kappa' != 0`, `tau != 0`, `A12 != A21`, and different values of `nu` and `sigma`. Control: the vacuum
   form `tau + A21` misses `-Hess Psi(L,L)` by exactly `J_T/b != 0` on every jet. The lane's exact Solov'ev check
   (zero torsion) reproduces.
3. **Propagation of zero strain** (`proof.md`, "Propagation of zero strain"; `result.md` item 2). If `S = 0` on a
   core arc with `kappa > 0` and `K != 0`, then `K` is Killing. The obstruction at the first transverse degree `m ≥ 1`
   is `-m nu c x^{m-1}` with `nu = tau + A12`. **ACCEPTED.**
   - By hand: equations (5) for `ij = 11, 12, 22` are unchanged from vacuum (they see only `S_3i = O_{m+1}`,
     `S_33 = O_{m+2}`), and give `U = 0`, `V = c x^m`. In the mixed equation, `S_23 = -(A11 x + A12 y) c x^m` comes
     from `S(B,·) = 0`, so `D12 S23 = -m A12 c x^{m-1}`. The `tau`-terms come from `(nabla_{e_3}S)_12` and
     `(nabla_{e_3}S)_22`.
   - Second route (`propagation_p.txt`, `m = 1, 2, 3`): the three equations are the lane's (5) times `kappa`. After
     them, `Inc_{1322} = +m (tau + A12) c x^{m-1}`, independent of `A21, A11, A22`.
   - The lane's own Cartesian-graph check (`check.py`, `m = 1..4`, `D` and `E` independent) agrees and reproduces.
4. **Two-function criterion** (`proof.md`, "Axial propagation and the area test", equivalences 1-6, and
   "Reading the axial strain"; `result.md` item 3). Statement: on an analytic flat full-profile tube with
   `K != 0` on the axis and a positive-curvature arc, the following are equivalent:
   - `K` Killing;
   - `S = 0` on the arc;
   - the transverse quadratic term of `K(|K|^2)` vanishes along the arc;
   - the same for `(L_K g)(K, grad Psi)`;
   - `kappa` and `Hess Psi(N,L)` are constant on the arc (equivalently `Hess p(L,L)`, `Hess p(N,L)` when
     `P'_0 != 0`);
   - `K` preserves the area of every near regular flux torus.

   Every closed embedded Euclidean axis of such a tube has `F_0 != 0` and `kappa > 0` everywhere. **ACCEPTED**, by
   hand.
   - The axial strain (5): `S(N,N) = -a kappa'/kappa` and `S(N,L) = -a sigma'/(2 nu)`. I checked it exactly on the
     jets of verdict 2.
   - The two scalar tests: `v`'s linear part is `w×T/b`, with `w` ranging over the normal plane.
   - Area ⟺ `K(|K|^2) = 0`, from the squared area `H|K|^2 - F^2` and `K(H) = K(F) = 0`.
   - Only flatness enters through propagation. Area ⟹ Killing needs neither `|B|` nonconstant on dense tori (as
     [6628b8e7] does) nor X77's meridional bookkeeping ([6bac4c5a], in outline).
5. **Fixed strain angle** (`proof.md`, end of "Reading the axial strain"; M139 Proposition 7 with pressure). Suppose
   `u_0 S(e,e) + v_0 S(e,j) = 0` on the punctured tube, with `(u_0, v_0) != 0` constant. Then `S = 0` on the axis,
   and `K` is Killing on the curved-core branch. **ACCEPTED** (by hand). The angular coefficients give the system
   `u_0 U - v_0 V = 0` and `u_0 V + v_0 U = 0`, with determinant `u_0^2 + v_0^2`. As `e → Hess Psi w/|Hess Psi w|`,
   `e` covers the unit normal circle.
6. **Crossing dictionary** (`proof.md`, "Normalized crossing and scope of the coefficient"; `result.md` item 2).
   Statement: in the (AX_p) normal form, `a = b = F_0 = kappa = 1`, `N = e_x`, `L = -e_z`; the coefficient is
   `m g_0/2`; `tau = g_0/2 - h_0 - p_0 - l_0`; `S(N,L) = s_0`; `sigma' = -g_0 s_0`. **ACCEPTED.**
   - By hand: `grad |B|^2(0) = 2 e_x` by (N2) and parity, `Hess Psi = Hess psi` at `psi = 0`, `b A21 = h_0`,
     `J_T = -(p_0 + l_0)`, `S_K = S_u` where `d psi = 0`.
   - Exactly on the symmetric crossing jets (`axis_identities.py 4 7 sym` and `4 8 sym`): all five equalities.
   - The lane says these "concern actual tube germs". My check adds that they already hold on stage-4 jets
     (exact at random points of the stage-4 solution set, which the degree-by-degree solution parametrises
     rationally): CLAIM, not needed for the lane's results.
7. **Scope example** (flat quotient `R^2 × S^1`, `K = ∂_z`, `Psi = (dx^2 + ey^2)/2`, `B = (-ey, dx, b)`,
   `p = -(d+e) Psi`). **ACCEPTED** (by hand: `B×K = grad Psi`, `J = (d+e)K`, `J×B = grad p`, `F = b`, `H` varies on
   each torus for `d != e`, `grad H = 0` on the core). It is Killing. It only shows why (1) and the Frenet tests need
   a curved arc; it is not a counterexample to anything.
8. **Structural consequence** (`result.md`, Scope, first item): a non-Killing analytic Euclidean full-profile tube
   with a closed elliptic axis violates both scalar tests at quadratic order on some normal plane. **ACCEPTED** (a
   corollary of verdict 4).
9. **Exact computations** (`check.py`, `check.txt`). They reproduce (`rerun_check.txt`). They are exact checks of
   the adjoints, of the propagation coefficient for `m ≤ 4`, and of (3) on one Solov'ev equilibrium. The lane rightly
   says the all-degree results rest on the written arguments.

## Errors and overstatements

No mathematical error found. Points to note:
- `result.md` l. 3, headline: "On a closed embedded Euclidean axis with nondegenerate pressure Hessian, torus-area
  preservation is equivalent to ...". Its scope is that of the paragraph's first sentence and of `proof.md`: an
  analytic full-profile filled tube, with `K`, `B`, `Psi` analytic up to and including the axis. The graph text
  should carry that hypothesis (proposed texts below). For analytic `B, p, C(p)`, `K = tau(p) u` with `|M| = 1` is
  plausibly analytic up to a nondegenerate elliptic axis. The return time is analytic, and a function constant on
  the level sets of an elliptic Morse-Bott function is an analytic function of it. But neither the lane nor I wrote
  this out; [d062b43e] gives a smooth extension only.
- `result.md` items 1-3 are graded "CLAIM ... awaiting referee review"; after this review they are ACCEPTED
  (verdicts 1-4).
- `proof.md`, the `K = 0` paragraph: "For completeness, consider the Euclidean possibility". The argument works in
  every flat metric (and is X76's case (ii) under the two-term condition, [d062b43e]); only the final "a closed
  embedded curve cannot be straight" is Euclidean. Incidental.

## Relation to the graph

Nothing in the graph is contradicted. All results are consistent with X80's vacuum facts (they reduce to them at
`J_T = 0`) and with M134 verdict 11 in [190c9e49]. At a crossing, X82's `W = 4 b^6 kappa^2 nu` with
`nu = g_0/2` is M134's `W = -16 K^2 q b^6` (`g_0 = -8q`, `swarm/M134/line_formulas.md` Sec. 6), and `W != 0` iff
`Hess p(L,L) != 0`. X82's (1) and (3) are its form at every axis point, without symmetry.

- **Verdict 1: new partial result for [2f603818].** Proposed text: **"Off-diagonal strain criterion with pressure on
  analytic filled tubes (X82)"**, proved | ACCEPTED.
  - Setting: a flat analytic metric (any holonomy) on a connected tube about a curve `Γ`. On the tube, analytic `B`
    and `K` with `[K,B] = 0`, `div K = 0`, `L_K B^flat = 0` and `B×K = grad Psi`. `B != 0` on `Γ`, and `Psi` critical
    on `Γ` with definite normal Hessian.
  - Statement: if `(L_K g)(K, grad Psi) = 0` near an arc of `Γ`, then `K` is Killing on the tube.
  - Not needed: the current equation, closed fibres, `W != 0`, curvature, `K != 0` on `Γ`.
  - Applies to the full-profile tube of [cd3e43ce] / [bfb4fc4c] at a nondegenerate elliptic pressure axis
    (`Hess Psi = tau Hess p`).
  - Proof: X80's normal-plane Saint-Venant argument; the polynomial lemma by a positive Fischer inner product
    (`D1 D1* + D2 D2*`).
  - Evidence: `swarm/X82/proof.md` ("The off-diagonal equation on a transverse plane"), X82 REVIEW verdict 1,
    `swarm/X82/check.txt`. The polynomial lemma is also X80's (X80 REVIEW verdict 1).
  - [2f603818] stays open for standalone shells, which have no analytic extension to an elliptic core. Note to
    add there: "proved on analytic filled tubes about a nondegenerate elliptic axis (X82); vacuum analogue on shells
    with `dF∧dG != 0`: M139 Theorem B′".
- **Verdicts 2-4, 6, 8: new fact.** Proposed text: **"Killing from the axis with pressure: the area condition is two
  axis functions (X82)"**, proved | ACCEPTED.
  - Setting: an analytic flat full-profile tube (inputs as above, with `J = -P'(Psi) K - F'(Psi) B`) about a
    nondegenerate elliptic axis `Γ`. `K != 0` on `Γ` (equivalently `F_0 != 0`), and an arc with curvature
    `kappa > 0`.
  - Then `H`, `a`, `b` are constant on `Γ`, and `grad H = 2b^2 kappa N`.
  - With `T = B/b`, `L = T×N`, `A12 = <nabla_L B, N>/b`, `nu = tau + A12` and `sigma = kappa'/kappa + <nabla_N B, N>/b`:
    `nu = -Hess Psi(L,L)/F_0 != 0`, `sigma = -Hess Psi(N,L)/F_0`, `W = 4b^6 kappa^2 nu`, and
    `<nabla_N B, L> - <nabla_L B, N> = J_T = <curl B, T>`.
  - The axial strain is `S(N,N) = -a kappa'/kappa` and `S(N,L) = -a sigma'/(2 nu)`.
  - If `S = 0` on the arc, `K` is Killing (propagation; coefficient `m nu`).
  - Hence the following are equivalent:
    - `K` Killing;
    - `kappa` and `Hess Psi(N,L)` constant on the arc (equivalently `Hess p(L,L)`, `Hess p(N,L)` when `P'_0 != 0`);
    - the transverse quadratic term of `K(|K|^2)`, or of `(L_K g)(K, grad Psi)`, vanishes along the arc;
    - `K` preserves the area of every near flux torus.
  - A closed embedded Euclidean axis always has `F_0 != 0` and `kappa > 0`: `K = 0` on the core forces a geodesic
    core.
  - AX_p normal form at a crossing: the coefficient is `m g_0/2`, `tau = g_0/2 - h_0 - p_0 - l_0`, `S(N,L) = s_0`, and
    `sigma' = -g_0 s_0`.
  - Evidence: `swarm/X82/proof.md`, X82 REVIEW verdicts 2-4, 6, 8; second routes
    `swarm/X82/review/propagation_p.txt` and `swarm/X82/review/axis_identities.txt`; `swarm/X82/check.txt`.
  - Notes: the pressure analogue of X80's "Killing from the axis on flat QS vacuum tubes" (X80 REVIEW, proposed
    fact). The current enters only through `A12 = A21 - J_T/b`. It does not decide [5c4e1065]: whether the two
    functions are constant is open.
- **[5c4e1065] (open): proposed note.** "Reduced on analytic Euclidean filled tubes with a closed nondegenerate
  elliptic axis to an axis statement (X82): `K(|K|^2) = 0` iff `kappa` and `Hess Psi(N,L)` are constant along the
  axis, iff the transverse quadratic term of `K(|K|^2)` vanishes along the axis. There `|B|` nonconstant on dense tori
  is not needed. At a stellarator-symmetric crossing, `s_0 = -sigma'(0)/g_0`, so (AX_p)(i) is the vanishing of
  `sigma'` at crossings."
- **[6628b8e7] (proved): proposed note.** "On analytic Euclidean filled tubes with a closed nondegenerate elliptic
  axis, K Killing iff K(|K|^2) = 0 holds without the hypothesis that |B| is nonconstant on a dense set of tori, and
  F_0 != 0 is automatic (X82 REVIEW verdict 4)."
- **[6bac4c5a] (accepted in outline): proposed note.** "Its conclusion for flat metrics (area preservation forces
  `K` Killing on an analytic filled tube with `F != 0` on a non-geodesic core) also follows from X82's propagation
  (ACCEPTED). X82 uses full flatness, X77 one Ricci component, so the general statement stays in outline."
- **Verdict 5:** an evidence line for the fact proposed in M139 REVIEW, "A constant strain angle forces `L_u g = 0`
  on the axis (M139 Proposition 7)": "with pressure, on analytic flat full-profile filled tubes with a curved core,
  a constant strain angle forces `K` Killing (X82 REVIEW verdict 5)."

## Open questions

1. [2f603818] on standalone pressure shells, with no analytic extension to an elliptic core. This is M139's
   Newton-polygon route with pressure (M139 REVIEW, Next steps 1).
2. Are `kappa` and `Hess Psi(N,L)` constant along the axis of every analytic Euclidean full-profile tube with a
   closed elliptic axis? This is [5c4e1065] in X82's form.
3. Single-point test with pressure. Is there an order `k` such that a full-profile tube whose axial strain
   `(kappa'/kappa, sigma'/(2nu))` vanishes to order `k` at one axis point is Killing? This would be X80's vacuum test
   (order 4), with the pressure near-axis equations (M23's `engine_p`, X28 Theorem B). At a stellarator-symmetric
   crossing `kappa` is even and `sigma` odd, so the test would be a finite list of axial targets
   (`sigma'(0) = -g_0 s_0`, `sigma'''(0)`, `kappa''(0)`, ...). It is an alternative to (AX_p)'s transverse targets
   `n_2, s_1, n_3`.
4. Does constant curvature alone force Killing with pressure? In vacuum it does at levels ≤ 5 ([90f798f4]). With
   pressure, M141 reports (CLAIM, internally checked, not refereed) a 3-dimensional family of non-Killing level-4
   germs with constant curvature and helical axes, killed at level 5. So at level 4 the second function is needed.
5. With X82, a pressure analogue of (R5) would be sufficient for [5c4e1065] on analytic filled tubes: "every real
   solution of the pressure near-axis hierarchy at levels ≤ n, on an arc with `kappa > 0`, has constant `kappa` and
   `sigma`". This would mirror X80's chain (R5) ⇒ A ⇒ (N), and it would cover the non-symmetric case. Does
   X28/M23's hierarchy (Theorem B, on its "phi-independent particular beta branch") describe every analytic
   full-profile tube, so that the chain holds as stated?

## What it answers

- The brief (X80 REVIEW, Next steps 1) asked for (a), (b), (c), and all three are done:
  - (a) is the off-diagonal criterion [2f603818] on analytic filled tubes;
  - (b) the obstruction coefficient is `m nu = -m Hess Psi(L,L)/F_0 != 0`;
  - (c) [5c4e1065] becomes a statement about two functions on the axis.

  Neither open fact is closed. [2f603818] is answered on filled tubes, not on shells, which is how the graph poses it.
  [5c4e1065] is reduced, not answered.
- Premise check. The brief asked what X80's referee proposed. That was the right cheap next step: a lane of
  half an hour turned a whole-torus question with pressure into an axis question, as X80 had done in vacuum.
  - Part (a) alone has little value for the goal. It is a criterion: it helps only if someone can establish the
    off-diagonal hypothesis, and nothing in the project does.
  - Part (c) is the useful part. It says where a proof of [5c4e1065] must act: on the two axis functions, that is, in
    the pressure near-axis hierarchy. It also makes that hierarchy (M141's census, M23's engine) speak to
    [5c4e1065] directly (Open question 5).
- Filled tubes against shells: for Q4 [4b61b244], which assumes an elliptic axis, filled tubes are the relevant
  case. The analytic hypothesis up to the axis is the same as in [6bac4c5a].
- If the results hold as stated (they do), the following facts are new. On analytic Euclidean full-profile
  tubes with a closed elliptic axis:
  - area preservation, the off-diagonal criterion, the two scalar tests at quadratic order, the constancy of
    `(kappa, Hess p(N,L))`, and a constant strain angle are each equivalent to `K` Killing;
  - `W != 0` holds automatically on the whole axis.

  The open cases are standalone shells, degenerate (non-definite) axes, and whether the two functions are in fact
  constant.

## Tools and techniques

- **The Fischer inner product for the normal-plane lemma.** In it the operator is `D1 D1* + D2 D2*`, a sum of
  squares, so its kernel is trivial with no case analysis. It applies to any one-scalar strain hypothesis whose
  leading form on the normal plane factors through the adjoints of constant-coefficient operators.
- **Axis data straight from the flux Hessian:** `F G = <n, grad H × B> + H K(H)` (with `n = B×K`). Differentiated
  once at the axis, it gives both Frenet coordinates of `grad G` as entries of `Hess Psi`, with or without current.
  This is the cleanest way to see why ellipticity alone controls the propagation coefficient, and it gives
  `W = -Hess Psi(q_H, q_H)/F_0` at every axis point.
- **Exact jets of the pressure one-system at a generic point** (`review/axis_identities.py`). Degree by degree, the
  Cartesian residuals of `AXp.md` are linear in `(B_{k+1}, psi_{k+1}, P_j, l_j)`, with no compatibility conditions up
  to degree 2. So stage-4 jets are rational and exact in seconds, and any axis identity of the near-axis theory can
  be tested on them, with or without stellarator symmetry. (A bug to avoid: `F` must be kept to degree `L-1` for
  `grad F`.)

## Important

1. New, ACCEPTED, to be entered by the graph merge (proposed texts above):
   - the off-diagonal criterion with pressure on analytic filled tubes (a partial result for [2f603818], which stays
     open on shells);
   - Killing from the axis with pressure, with the two-function form of [5c4e1065] and the AX_p crossing dictionary;
   - notes for [5c4e1065], [6628b8e7], [6bac4c5a], and M139's Proposition 7.
2. Nothing in the graph is shown wrong or incomplete. [5c4e1065] stays open.
3. With X82, the pressure near-axis hierarchy decides [5c4e1065] on analytic filled tubes: a level-`n` theorem
   "real solutions have constant `kappa` and `sigma`" would imply it (Open question 5). M141's census is evidence
   toward such a theorem in the stellarator-symmetric case. Its level-4 helical family (CLAIM) shows the curvature
   alone does not decide at level 4.

## Next steps

1. **Lane: single-point test with pressure** (Open question 3). Port X80's "finite test at one point" to M23's
   pressure engine: the order of contact of `(kappa', sigma')` at a point, first at a symmetric crossing. There it
   would give axial (AX_p)-type targets (`sigma'(0)`, i.e. `s_0`; then `kappa''(0)`, `sigma'''(0)`) that might be
   cheaper than `n_2, s_1, n_3`. Sympy and Singular, 2 GB, one workstation day (the lane's estimate). Worth it only
   if the order is small (X80: 4 in vacuum).
2. **Short referee-type task: the pressure chain** (Open question 5). Check that every analytic full-profile tube
   with a closed elliptic axis lies on X28 Theorem B's branch of the pressure near-axis hierarchy, in M23's variables.
   Then state precisely what M141's census, once decisive, would prove about [5c4e1065]. One to two hours, reading
   only.
3. **Lane (lower priority): [2f603818] on shells** by M139's zero-shift chart and Newton polygons with pressure
   (M139 REVIEW, Next steps 1; 4 h, 2 GB). Equilibria with an axis are already covered by X82, so this matters only
   for shells without an elliptic core.
4. **Graph merge** of the texts above.
