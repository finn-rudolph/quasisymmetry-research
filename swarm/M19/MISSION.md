# M19: MHS class (b): the genuine integrability conditions in closed form, and stage 11 on the rank-two stratum

Claude lane. Protocol: `swarm/README.md` (all sections), ID M19, cores 12-13 (`swarm/sw run M19 ...`).

## Why

- M18 (Claude, running) found for the VACUUM witness system that the genuine level-L integrability conditions on
  Z_{L-1} are exactly the Taylor coefficients of Delta(u.grad F) (F = |B|^2), via the identity
  u(F) = B(u.B - 1) + B.[u, B] (which uses that grad B is symmetric in vacuum). So vacuum stage 10 is the single
  scalar condition [Delta(u.grad F)]_6 = 0 on Z_9: cubic and free of moving projectors. Read `swarm/M18/theorem.md`,
  `swarm/M18/NOTES.md` and its bulletin lines.
- For MHS, grad B is not symmetric: B.grad_u B - u.grad_B B = u.((curl B) x B) = u(p). The class-(b) problem with
  pressure has been studied in the chart (p, b = |B|^2, s) (M2, M9, M15, X5): exact counts give 19 new conditions at
  stage 11 on the 6-dim (8 free) family pi_6(Z_10); searches stalled. X11 (Codex, running) does the numerical stage-11
  search on the rank-two stratum U = {dF ^ dG != 0, G != 0}; do not duplicate it (read its NOTES and bulletin lines).
- By X7 Lemma 2 and X10 (refereed, `reports/quasisymmetry.tex` Sec. `sec:round3`), the stage counts on U are exactly
  the relevant local questions.

## Task

1. Find the MHS analogue of M18's lemma: an explicit scalar (or small set of scalars) built from (B, u, p) whose
   Taylor coefficients are exactly the genuine integrability conditions of the class-(b) MHS system at each level
   (prove it, as M18 did; check it exactly against the chart's exact counts of M15, `swarm/M15/pcount.py`, and against
   M2's identified third-order hidden condition with principal part (u.grad)(B.grad) rho). Work in whichever
   formulation makes it cleanest (Cartesian witness system for MHS: div B = 0, (curl B) x B = grad p, div u = 0,
   [u, B] = 0, u(|B|) = 0, B x u = grad psi, C = u.B a flux function; or the chart).
2. Use it to restate stage 11 on U as explicit low-degree conditions, and decide what you can exactly (exact elimination
   on a gauge normal form with Singular / msolve / python-flint, structure such as triangularity or a factorisation
   forcing symmetry), or give X11 a cheaper, projector-free objective (post it as a TOOL line).
3. Write `swarm/M19/theorem.md` (proved statements), `swarm/M19/NOTES.md`, `swarm/M19/result.md`.
