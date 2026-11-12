# P1: local rigidity by prolongation

## Aim

Prove that no solution exists, by a local theorem: every smooth (or analytic) solution of the quasisymmetric
equilibrium system on an open set, outside explicitly listed degenerate branches, has a Euclidean symmetry
(u = k(p) ξ with ξ a Killing field). If the proof breaks on a branch, that branch is where a solution could
live: name it and post it, the constructing agents will go there.

## What exists

- The system: five first-order equations for four unknowns (`SEARCH_INSTRUCTIONS.md`, "one system"). It is
  overdetermined by the component of the curl equation along B.
- Numerical evidence (`reports/quasisymmetry.tex`, Sec. 5; `src/pjets.py`, `src/prigidity.py`,
  `src/prigidity_ff.py`): linearised at symmetric seeds and prolonged to order 12, the space of
  quasisymmetric deformations has dimension 4K + 8 in the K-jet, equal to the symmetric count; the hidden
  compatibility condition only shows at high order (the count drops 20, 18, 16 for N = 6, 8, 10). Float64
  ranks, a handful of seeds, and only near symmetric solutions.
- Known degenerate branches where rigidity fails locally: isodynamic (B constant on surfaces; the sheared
  θ-pinch is an exact non-symmetric local solution), J·B ≡ 0 (one extra deformation), no pressure gradient.
- Burby, Kallinikos and MacKay propose Cartan–Kuranishi prolongation for exactly this question
  (`refs/quasisymmetry_mathematics.tex`, Perspectives near l. 1180; their Theorem on MHS quasisymmetry
  conditions is the stated starting point).

## Suggested route

1. Work on the reduced problem rather than the five-equation system. In coordinates (p, s, t) with u = ∂_s,
   B = ∂_t the metric has a rigid algebraic form with only two free functions, and the whole problem is the
   flatness of that metric (`swarm/README.md`, Shared facts, and `swarm/C6/MISSION.md`; unverified, C6
   verifies it first, check with them or do it yourself). The theorem to prove becomes: flatness forces the
   two free functions to be independent of s. Six curvature equations, two unknown functions, three profile
   functions: small enough for explicit cross-differentiation with `sympy`.
2. Derive the compatibility conditions by hand-guided prolongation: differentiate, eliminate, and look for
   a closed consequence of the form (non-vanishing factor) × ∂_s(...) = 0. Track every factor divided by;
   each one is a branch.
3. Certify the existing rank counts: exact rational seeds (a Solov'ev equilibrium with constant F has
   rational jets) and modular arithmetic, so that the dimension bounds are theorems at those seeds. Then
   move the base point away from symmetric solutions: study the variety of K-jets of solutions of the
   nonlinear prolonged system itself, not its linearisation at a seed.
4. State and prove what can be proved, even if partial: a rigidity lemma under an extra hypothesis (strong
   quasisymmetry, closed u-orbits, analyticity, a regular axis) is worth a `LEMMA` line.

## Also your job

- Referee: when a `FOUND` or `CLAIM` appears on the bulletin, try to break it (rerun the script, test other
  surfaces, test the Killing defect, look for the strained condition) and post the outcome.
- Hypotheses: C8 looks for non-analytic and field-free loopholes, C1 and C3 for zero-field axes and resonant
  cases. A theorem must exclude or cover them explicitly.
- Write proofs in `swarm/P1/` as Markdown or LaTeX, complete enough to be checked by a reader.
