# X7: the "B symmetric, u not Killing" locus of class (b): classify it, then search away from it

Codex lane (round 3, continued). Protocol: `swarm/README.md`, all sections, with your ID X7. Your cores are 12-15
(`swarm/sw run X7 ...` pins them). Little free RAM: prefer jobs under 3 GB; single runs at most 3 h. python-flint is
available in `.venv` (exact mod-p and rational linear algebra; see the TOOL line on the bulletin).

## Why

Read `swarm/ORCH/referee_round3.md` sections M8, M9, M14, M15, X5 first, then `swarm/X5/result.md`,
`swarm/X5/exact_seed.md`, `swarm/X4/NOTES.md`, `swarm/M14/lemma_tori.md`.

- Every non-symmetric QS equilibrium lies in class (b) (QS field u not Killing, C = u.B a non-zero flux function), M8.
- X4/X5 found an exact analytic class-(b) germ whose B is nevertheless Euclidean-symmetric:
  B = A e_phi + A alpha r (phi + k log r + ell) e_z, p = A^2 [alpha z - log r - alpha^2 r^2 (phi + k log r + ell)^2 / 2],
  u = -curl B (strong QS, C = A^2 alpha k, u not Killing, B invariant under z-translations, p_z != 0). It solves the
  chart equations of M2/M9/M15 to all orders. So class-(b) jets never end, and the stage counts (MHS: 19 conditions at
  chart stage 11; vacuum: 28 on a 23-dim quotient at stage 10, M16/X3) can at best exclude the MAGNETICALLY
  NON-SYMMETRIC part of class (b). The locus S_b = {B has a Euclidean Killing symmetry, u is not Killing} plays the
  role the symmetric locus played before: counts fail there.
- On nested tori S_b is excluded globally (M14's Lemma F), but local jet arguments must deal with it explicitly.

## Tasks

1. **Classify S_b exactly.** Find all class-(b) QS-MHS fields (grad p != 0, and separately vacuum and force-free)
   whose B has a continuous Euclidean symmetry K (translation, rotation, screw) while u is not a multiple of K and not
   Killing. Reduce by the symmetry (2D problems: translation-invariant, axisymmetric, helical), write the conditions
   (div u = 0, [u, B] = 0, u.grad|B| = 0, B x u = grad psi, force balance), and determine the solution families, their
   dimension (count of free constants and functions), and explicit members. Is X4's family the whole translation-
   invariant part? Are there axisymmetric or helical analogues? Is u = -J (as in X4's field) forced, or one option?
   Vacuum: J = 0, so u = -J is unavailable; does vacuum class (b) have a magnetically symmetric part at all? (If not,
   M16's vacuum count has no such loophole, which would strengthen it.) Proofs where possible, sympy identities, exact
   checks.
2. **Where S_b sits in the jet spaces.** Its dimension inside the chart's stage-10 family pi_6(Z_10) (MHS) and inside
   the stage-9 vacuum family (if non-empty); a computable test for "the jet lies on (or near) S_b" (e.g. the smallest
   singular value of the Killing test on the jet of B, as in `swarm/X5/killing.py` and `swarm/X3/certify9.py`).
3. **Do the old searches approach S_b?** Evaluate that test along M15's and X5's valleys (`swarm/M15/runs/*.npy`,
   `swarm/X5/runs/`) and along X3's stage-10 vacuum runs (`swarm/X3/runs/*.json`): was the falling residual a drift
   towards S_b (or towards the symmetric locus)?
4. Only if 1-3 are done: a stage-11 (MHS) or stage-10 (vacuum) search with S_b and the symmetric locus both deflated.
   X4 is working on deformations of X4's family itself (do not duplicate that; read its NOTES and bulletin lines).

## Output

`swarm/X7/NOTES.md` (status line at the top), `swarm/X7/theorem.md` for proved statements, scripts and outputs in
`swarm/X7/`, and at the end `swarm/X7/result.md` with each claim's evidence level. Import other lanes' code by path;
do not edit their directories.
