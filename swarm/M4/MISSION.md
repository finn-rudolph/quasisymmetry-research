# M4: an integral identity on a flux torus

Lead 4 of `reports/quasisymmetry.tex`, Section `sec:leads2` ("An integral identity on a flux torus"), not taken
up so far. Speculative. Aim: an identity, integrated over both angles of a flux torus, that forces the
symmetry field u to be Killing (or a proof that no identity in a stated class exists). Protocol:
`swarm/README.md` (sections "Round 2", "Round 3").

## What is known
- Normal form: coordinates adapted to u and B with the metric as unknown (`swarm/C6/normal_form.md`,
  `check_normal_form.py`; P1's version in `swarm/P1/theoremA.md`, checked to 50 digits). P1's form: data
  (b, w, C, p') etc.; the orchestrator checked d beta = C' dpsi^ds - p' dpsi^dt, J = p'u + C'B.
- The two flat-metric lemmas (C6, accepted by P1; report Section "Ten-agent search", item "One strain component
  is not enough"; `swarm/C6/lemma2_branchA.md`, `lemma3_branchB.md`): if u.grad|grad p| = 0, or if the shift
  between surfaces is independent of s, then u is Killing (up to a flux function; two sub-cases for C != 0
  open). These are the special cases an integral identity should contain.
- The local obstruction appears only at order 8 (P1: rank deficiency of spurious jets until the 8-jet), so a
  pointwise identity is unlikely; one integrated over both angles may exist, the way A09 (codex branch, `git show
  codex:results/agent_reports/A09.tex`) gets a linearised statement on the whole torus per toroidal mode.
- Theorem A (local rigidity) and its exceptional set Z (class (b)): an integral identity is one way to reach
  class (b), which local rank arguments cannot.

## Plan
1. Re-derive the mechanism of the two lemmas: where do they use periodicity in both angles (integration,
   maximum principle, monodromy)? Write each as an integral identity if it is one.
2. Linear level first: at a symmetric background (Solov'ev / helical seeds of P1), the linearised equations for a
   deformation periodic in both angles. Look for multipliers M (differential operators in the angles with
   coefficients from the background) such that the integral over the torus of (M v) . (L v) equals an integral of
   a non-negative quadratic form whose vanishing means v is Killing, up to the equations. Search systematically:
   Fourier modes in the symmetry angle, polynomial / low-order multipliers, Gram-matrix (sum-of-squares)
   conditions. No SDP solver is installed (no cvxpy; do not install): use eigenvalue tests, scipy's linprog,
   or a small hand-written projection method.
3. If a linear identity exists, try to lift it to the nonlinear equations (the nonlinear terms as a remainder
   with a sign, or exactly). If none exists in a class, say exactly which class was searched, then stop.
4. Write what is proved in `swarm/M4/identity.md`.

## Output
`swarm/M4/NOTES.md` (summary at the top), `identity.md`, scripts. Decide early (within a few rounds) whether the
linear search gives anything; record a DEAD with the searched class rather than drifting.
