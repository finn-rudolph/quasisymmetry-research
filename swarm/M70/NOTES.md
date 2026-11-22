Last updated 2026-11-22 12:58 by lane M70 (Claude Opus 5.5)

# M70 notes

**Status (2026-11-22 12:58):** item 1 (a) done (exact odd core over Z on the Q-model); next: kernel vectors, even core, K45.

## Plan
- Item 1 (required): exact odd core over Q (symbolic (h,g,s)), 22 monomial pivots as guards, 4 zero columns,
  6x6 core N; rank C <= 26 identity; K45 (N independent of the free coordinates); second engine at points.
- Item 2 (gate): E_T on a line through (23,26,11) mod 43 in 3 GB; then a plane.

## Log

- 2026-11-22 12:52 Setup. Temp files (msolve inputs, pickles > 2 MB) go to M70_TMP = the session scratchpad subdir `m70lane`
  (outside the repo; regenerable). Cores 4-7 via `swarm/sw run M70`.
- 2026-11-22 12:52 Plan for item 1 (exactness): base = M56's Q-model of M40's engine (CRT over 15 primes of 26 bits + check prime,
  `swarm/M56/m56_qmodel.py`; the model on which M65's exact results rest). Over Q (fmpq_mpoly): (a) forward elimination
  of C with the 22 monomial pivots, pivots and every removed content logged (K58); (b) four explicit kernel vectors of
  C, verified C k = 0 exactly (rank C <= 26 everywhere); (c) monomial-pivot reduction of the 28 even conditions to the
  5 unknowns (e3_1, e3_2, e3_3, e4_2, e4_4) and N composed with it (K45); (d) second engine: M16's full Jacobian at
  F_p-rational jets (t16 type), CORE10 through nr2 = -e3_3 - 2s, ni2 = -e3_1.
  Structure seen in the prior check's pattern (`prior/odd_structure_p65521.txt`): level-8 odd columns occur only in the
  stage-9 rows 19, 20, 23 with constant/parameter entries; o8_0 is a zero column; so three kernel vectors of C are
  level-8 vectors with parameter coefficients, the fourth starts at o7_4.
- 2026-11-22 12:58 Q-model rebuilt (`qmodel.py`, 66 s, 16 primes of 26 bits, check prime 67108661): equal entry by entry to M56's
  stored pickle; canonical sha256 88ab5152...eafc1 (`runs/qmodel.txt`). Denominators only 2, 3, 5: every prime >= 7 is
  a prime of good reduction for the model's coefficients. 28 even conditions (14443 terms), odd matrix 34306 terms.
- 2026-11-22 12:58 **Item 1 (a), exact (on the Q-model):** `oddcore_q.py` (24 s, fmpz_mpoly, fraction free, rows scaled to Z),
  log `runs/oddcore_q.txt`, summary `runs/oddcore_q.json`, N in $M70_TMP/oddcore_q.pkl. 22 pivots, each an integer
  times h^a s^b (g never occurs; a <= 6, b <= 4); every removed content is an integer or a monomial in h, s. The C
  columns o7_4, o8_0, o8_4, o8_5 are identically zero on the 6 rows without pivot (12, 16, 18, 21, 22, 27). Hence on
  h s != 0: rank C = 22 + rank C' and rank M = 22 + rank N, Pi = (dP, du11)(ker N); and rank C <= 26 EVERYWHERE (the
  27-minors vanish on the dense set h s != 0, so identically: a polynomial identity in the jet and (h, g, s)).
  Sizes of N over Z equal the prior check's mod-p sizes (up to one cancellation mod p); coefficients <= 45 bits.
  N before any even substitution contains e7_4 (rows 21, 22, columns Pp, q11): K45 needs the even reduction.
