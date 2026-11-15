# X12: vacuum class (b) at stage 10 on the rank-two stratum (continues M16, X3)

Codex lane. Protocol: `swarm/README.md`, all sections, with your ID X12. Your cores are 0-3. Prefer jobs under 3 GB;
single runs at most 3 h. python-flint is available in `.venv`.

## Why this is now the decisive local question for vacuum

Read `swarm/ORCH/referee_round3.md` sections M16, X3, X7, X10 first, then `swarm/X3/result.md`,
`swarm/X3/affine_reduction.md`, `swarm/X3/stage9_certificate.md`, `swarm/X7/audit.md`, `swarm/X7/theorem.md`.

- Vacuum class (b) locally is the witness system Lap chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1 (M16).
  X10 (refereed) proved that a vacuum QS field on a toroidal shell with |B| varying on the surfaces has jets in the
  rank-two stratum U = {dF ^ dG != 0, G != 0} (F = |B|^2, G = B.grad F) on an open dense set (analytic case), and X7's
  Lemma 2 shows that on U a magnetic symmetry forces u Killing. X7's magnetically symmetric vacuum families have rank
  one, so they are no loophole. Question: **do non-symmetric stage-10 jets exist on U?**
- M16's count: 28 stage-10 conditions on a 23-dim quotient (33-dim stage-9 family modulo 5 invisible directions and 5
  gauges): overdetermined by 5. X3 certified a real non-symmetric stage-9 jet on U (computer-assisted proof).
- X3's guarded stage-10 searches stalled (best residual 2.5e-6); X7's audit shows they drifted towards magnetic
  symmetry and the rank-one boundary (d27: Killing ratio .0285 -> .00057, invariant cross .165 -> .041). So the old
  searches were being pulled to degenerate strata that X10 has now shown to be irrelevant.

## Tasks

1. Reuse X3's tools (`swarm/X3/reduced.py`, `search.py`, `check_reduced.py`, the affine variable projection, the
   correct affine cutoff 2h > L + 1) and X7's `audit_vacuum.py` diagnostics. Add exact second derivatives (the system
   is quadratic, so the contracted Hessian is exact and cheap; X5's `reduced_hessian.md` explains the envelope /
   moving-projector terms) and use trust-region Newton with negative-curvature steps.
2. Search for stage-10 zeros on U with the normalisation ||Hess chi(0)|| = 1 (or another scale-free one) and guards
   that keep the run inside U (|dF ^ dG| / scale and |G| / scale bounded below) and away from the symmetric locus
   (Killing-test ratio bounded below); start from X3's certified stage-9 point and its 33-dim family, M16's jets, and new
   random stage-9 points. Record guard activity.
3. Decide, with evidence, among: (a) a zero on U (verify at high precision; a validated certificate in the style of
   X3's `certify9.py` would be a strong result; then try stage 11); (b) a positive minimum (positive-definite Hessian,
   guards inactive, robust to the normalisation); (c) the residual falls only by approaching a boundary of U or the
   symmetric locus: say which.
4. If (b) or (c) on many independent starts: try to turn it into a statement (e.g. an exact lower bound on a compact
   part of the normalised rank-two family, or a structural identity among the 28 conditions there).
5. Write `swarm/X12/result.md` with each claim's evidence level.

Import other lanes' code by path; do not edit their directories.
