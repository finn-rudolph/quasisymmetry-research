# X11: MHS class (b) at chart stage 11 on the rank-two stratum (continues M15, X5)

Codex lane. Protocol: `swarm/README.md`, all sections, with your ID X11. Your cores are 4-7. Prefer jobs under 3 GB;
single runs at most 3 h. python-flint is available in `.venv`.

## Why this is now the decisive local question

Read `swarm/ORCH/referee_round3.md` sections M8, M9, M15, X5, X7, X10 first, then `swarm/X5/result.md`,
`swarm/X5/reduced_hessian.md`, `swarm/X7/audit.md`, `swarm/X10/result.md`.

- Every non-symmetric QS equilibrium lies in class (b) (M8). X10 (refereed) proved that an analytic toroidal solution
  in the standard setting (regular closed axis; C a flux function, or vacuum, or P' != 0) has jets in the rank-two
  stratum U = {dF ^ dG != 0, G != 0} (F = |B|^2, G = B.grad F) on an open dense set, and X7's Lemma 2 shows that on U a
  magnetic Euclidean symmetry forces u to be Killing. So X4/X5's magnetically symmetric germ (rank one) is no loophole,
  and the question is: **do non-symmetric class-(b) chart jets exist at stage 11 (and beyond) on U?**
- Exact counts (M15): stage 11 adds 19 conditions on the 6-dim (8 free) family pi_6(Z_10), stage 12 adds 27. The only
  known coincidence locus on U is the symmetric one.
- M15's searches: residual fell 1.3-16-fold along curved valleys on six branches, no convergence. X5: exact reduced
  Hessian by AD (validated; 17-30 s per Newton step instead of 4 min), the corrected envelope derivative (re-optimise
  the high fiber after every stage-10 correction), and on b1 the raw stage-11 residual fell 3.9e-5 -> 2.0e-5 while the
  |u0|-normalised residual rose. X7's audit: the M15/X5 endpoints are not near the magnetically symmetric locus.

## Tasks

1. Reuse X5's tools (`swarm/X5/exact_hessian.py`, `continue.py`, `validate.py`) and X7's diagnostics
   (`swarm/X7/audit_mhs.py`: Cartesian Taylor Killing test with physical scaling, the rank-one test). Work with a
   scale-invariant objective (normalise |u0| and the field scale, as X5's `check_scaling.py` validates), and track along
   every run: the normalised stage-11 residual, |dF ^ dG| and |G| at the base point relative to their scales (distance
   to the rank-one boundary), the Killing-test ratio (distance to symmetry), C0/|u0|, e_s/|u0|^4, the stage-10
   constraint conditioning, and a jet-growth (radius) proxy.
2. Run trust-region Newton (with negative-curvature steps) from M15's and X5's branch endpoints and from new branches
   (vary C0/|u0| and e_s(0)/|u0|^4), with guards that keep the run inside U and away from the symmetric locus (record
   the guard values at the end, and say when a guard is active).
3. Decide, with evidence, among: (a) a zero on U (then verify at high precision, mpmath 40+ digits, check every
   non-degeneracy, and push to stage 12); (b) a positive minimum (positive-definite Hessian of the normalised
   objective, robust to rescaling, guards inactive); (c) the residual falls only by approaching a boundary (symmetric
   locus, rank-one stratum, degenerate stage-10 constraints, or a shrinking radius of convergence): say which.
4. Write `swarm/X11/result.md` with each claim's evidence level.

Import other lanes' code by path; do not edit their directories.
