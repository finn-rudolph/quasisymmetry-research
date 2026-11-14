# M1: vacuum fields near a regular closed axis (class (b))

Open item 1 of `reports/quasisymmetry.tex`, Section "What is open after round 2". Aim: prove that no weakly
quasisymmetric vacuum field has nested tori around a regular closed magnetic axis (or find exactly what survives).
Protocol: `swarm/README.md` (sections "Round 2" and "Round 3").

## What is known (refereed, `swarm/ORCH/referee_round2.md`)
- Theorem A (P1, `swarm/P1/theoremA.md`): at an adapted 8-jet J of a weakly QS equilibrium with C = u.B != 0, if
  rank M_6(J) = 163 (the generic value, set R) the jet is that of a Killing-symmetric solution near the point
  (nonlinear local rigidity). Z = {rank M_6 <= 162}.
- L4 (`swarm/L4/vacuum_theorem.md`): V2 = Theorem A transfers to vacuum (P1's normal form with p' = 0, C' = 0 is the
  vacuum normal form); Lemma 2 (`lemma2_class_a_axis.md`): C == 0 is impossible near a regular closed axis
  (hypothesis: u C^2 up to the axis, B x u = grad psi, psi with non-degenerate transverse Hessian), and C != 0
  forces |B| constant along the axis; Lemma 3: no Euclidean-symmetric vacuum field has nested tori around a closed
  axis. Hence V3: a weakly QS vacuum field with a regular closed axis has every adapted 8-jet in Z on every shell
  with c(psi) != 0 (class (b)). Analyticity of vacuum fields makes "in Z on an open set" global.
- L4's supporting check (`swarm/L4/near_axis_rank.py/.txt`): helical vacuum jets at points approaching a helical
  O-point stay in R (rank 163 at d_r psi = 1e-1 .. 1e-5): nearness to an axis does not by itself put jets in Z.
- The blow-up limit at the axis is isodynamic, i.e. in Z (P1 NOTES, next steps item 5), so the question is the
  first order in the distance r at which some 163-minor is non-zero.

## Plan (L4's next step 2, `swarm/L4/NOTES.md`)
1. Adapted jets near the axis: from a near-axis expansion of a weakly QS vacuum field about a closed axis with
   |B| = B0 constant on it (Garren-Boozer / Mercier form; P2's code `swarm/P2/nae.py`, `near_axis2.md`), write
   the adapted 8-jet J(r, theta, phi) at distance r as a series in r whose coefficients are polynomials in the
   near-axis data (axis curvature, torsion and their derivatives, B0, eta-bar / sigma, the second-order data).
   Care: the expansion is generally overdetermined from third order (Garren-Boozer), so only orders <= 2 are
   free data; higher-order coefficients are unknowns of the problem, not data. State what enters the leading
   r-order of the minors.
2. Rank of M_6(J(r)) over F_p[[r]] (truncated) or F_p(r): find the leading r-power of a suitable 163-minor (or
   the rank over the field of Laurent series) and its leading coefficient as a polynomial in the low-order data.
   Machinery: `swarm/P1/rigid_rank.py`, `swarm/L3/gs_seed.py`, `swarm/L4/vac_*.py` (import by path).
3. If the leading coefficient is a non-zero polynomial in data that every axis has: jets in R near the axis, so
   by V2 the field is symmetric there, contradicting Lemma 3: a theorem (state the genericity condition exactly,
   and what happens on its zero set). If it vanishes identically at every r-order you can reach: report the
   orders, and whether the zero is structural (e.g. a symmetry of the expansion) or an accident.
4. Write the result with exact hypotheses in `swarm/M1/theorem.md`; ask the orchestrator (bulletin, tag ASK) for a
   referee when a proof is complete.

## Output
`swarm/M1/NOTES.md` (summary at the top for a successor), `theorem.md`, scripts, exact outputs (mod p, two primes
for every certificate).
