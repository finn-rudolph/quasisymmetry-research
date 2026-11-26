Last updated 2026-11-26 13:45 by M100 (Claude Opus 5.5)

# M100 notes (target lane: expected-dimension count of (AX_p))

**Status.** Tool written and checked; generic counts done (pressure and vacuum, stages 4-12); strata and second prime
running (`run_counts.sh A`, `B`; outputs `runs/*.txt`). Next: tables, records check, odd-sector estimate, result.md.

## Done

- `pcounts.py p LTOP stratum [seed] [--vac] [--s0zero] [--n2zero] [--zero=u] [--idle] [--check]`: qslib's pcross
  engine run unchanged over a dual-number base (value + gradient mod p at a random point), so the Jacobian of the
  stage-L conditions at a random point of the coordinate space. Stage 12 in about 18 s, 0.1 GB. `--check` compares with
  the exact polynomial engine (all five parameters symbolic): OK at stage 7 (seed 1) and stage 8 (seed 2). Ranks split by
  the parameter directions: core (hh, g0, s0) and profile (c0, p0).
- Vacuum control: the line system's R - r_c at stages 10, 11, 12 is 5, 17, 29 = -eps_e of PRIOR_ART (M40's model, an
  independent engine). Vacuum records: (i) stage 9 finite per slice (535 pts), stage 10 margin 2; (ii-a) first target
  stage 9 finite per slice (338 pts, M52), chart B stage 9 a curve (E_q, C_B), stage 10 margins 3, 4; (ii-b) stage 9
  finite set (on 16 h0 + g0 = 0): the plain count reproduces all of these.
- Pressure, generic (65521, seed 1): (i): R - r_c = 0, 0, 11, 22 at stages 9-12 (fiber S - r_c = 5, 2, 1, 2); failure
  locus expected dim 5 at stages <= 10, empty at 11 (margin 6), 12 (margin 17). (ii-a) s0 = 0: R - r_c = 0, 1, 12, 23
  (first target), chart B (nr2 = 0): 0, 2, 13, 24; (ii-b) (n2 = 0): 0, 3, 14, 25. Profile params add rank 2 at
  stage 11 (not absorbed).
- The plain count FAILS for (ii-b) at stage 9 with pressure: it predicts failure everywhere (S - R = 2 after the
  elimination: 9 polys in 11 vars), but on the slice (3/7, -11/5, 2/9, 5/13) msolve gives the base ideal = (s1, nr3,
  ni3) (3-element basis, targets UNIT; scratch/iib9_*.ms). The zero set is the Killing family (8-dim) only. Cause: the
  conditions are triangular in the deviations (lowest rows: s1 alone, then n3 with coefficients in a2 only), so the
  generic rank at a random point says nothing about non-Killing components. Same direction for chart B at stage 10
  (count: a surface meeting every (c0,p0)-plane; M47: seven planes clean).

## Dead ends

- (none)
