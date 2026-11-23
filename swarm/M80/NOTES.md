Last updated 2026-11-23 12:24 by M80 (Claude Opus 5.5)

# M80 notes

Status (12:24): result.md written; cross-check with the referee's orders running (restarted 12:21). Theorem C (`theorem.md`): every point of M76's F off the decided curves has
rank A_2 = 96 = generic rank, so every chart point passes; 5dcb6653 follows with eae5508f. Certified at
l = 2^61 - 1 and 2^62 - 57 for U1, U2, U3 (`runs/certify_<l>.txt`, verdicts `runs/check_certify_<l>.txt`: True).
Not refereed.

## Route (and why it differs from the map)

The map's exact resultants of factor pairs are too slow (timed: degree (23,41)x(21,37) pair 41 s, bigger ones
minutes; ~1000 big pairs). Instead (all exact statements; the computations mod a prime are exact over F_l):
1. Rank criterion: rho := rank of A_2(r, z) over Q(r, z) = 96, exact (`rho.py`, two pivot orders, `runs/rho_K2.txt`).
   e_U is in the Q(r, z)-row space (Theorem B), so rank A(p) >= 96 implies e_U in the row space of A(p), for all
   three U, every A2.
2. Reduction: rank over Q(p) >= rank of the reduction at a prime P above l (p P-integral).
3. `floc.py`: for each factor phi of the base order: G = gcd_s prod_psi Res_z(phi, psi) mod l; all orbits over
   F_l-bar (fq_default), z by gcds, rank A_2 over the residue field (regular representation; `test_rank.py`).
4. `tropint.py` (global): a non-integral point of F' has its valuation vector on a common ray of factors of all eight
   orders with a common edge root (Lemma V; all coefficients l-units, asserted). Left for U1-U3: w = (-1,-2) at
   T = r^2/z in {1/2, 3/8} (exact Phi = (2T-1)(8T-3)^5, `infpar.py`) and w = (0,-1) at r = 2 (U3: also 6/5).
5. Local tests (`tropint.py --infpar 1/2, 3/8`, `--infz 2, 6/5`, `--at` the five low-rank non-chart points
   (-8,40), (0,-1), (0,16), (0,24), (2,0); `--blowup 0,-1,-501/160` for the common tangent at (0,-1)); axis cases by
   the unit-coefficient argument (flag if every order has an axis factor).
6. `certify.sh <l>` runs everything; `check_certify.py` checks that the fixed lists of local tests cover what the
   global steps found.

## Done (all logs in runs/)

- rho = 96 (seeds 0 and 1).
- certify at 2^61 - 1 and 2^62 - 57: complete for U1, U2, U3 (44/42/44 resp. 42/40/42 orbit incidences; the same
  five low-rank non-chart points; the same obstructions).
- Internal checks: test_rank (regular representation = plain elimination; low-rank points = nmod_mat), tropcheck
  (qhull = monotone chain for all 254 undecided factors), brute force at 1009 (17 = 17 F_p-points, U1),
  fmeasure comparison at 65521 (M76's seven points among floc's orbits).

- autocert.py (automatic obstruction finding, general toric charts, recursive local tests): same verdict for
  U1-U3 at 2^61 - 1 (`runs/autocert_m76_2305843009213693951.txt`).
- The referee's chart elimination rerun with JSON output (`runs/indep_chart_s0-10-11.txt`: the referee's recorded
  common factors r - 3, r + 4, 5r - 4 again), converted by `conv_indep.py`.

## Dead ends

- Sylvester-assignment degree bounds as integrality certificate: not attained for the big factors (structural
  branches at infinity). Replaced by the tropical test.
- Exact resultants of big factor pairs (the map): too slow (see above).

- Lines r = -36/13, -4/3, 10/7, 18/7 decided exactly (copies of M76's uelim/rootcheck; runs/uelim_reflines.txt,
  runs/rootcheck_reflines.txt) -> decided_ref.txt (decided_M76 + these four), used for the referee-order cross-check.

## Running (12:22)

- autocert.py ... decided_ref.txt U1,U2,U3 indep_chart_conv.json --minor (restarted 12:21 after deciding the four
  lines; the run with decided_M76 was stopped at 12:21 after 17 min in U1: most time on the many points of the
  rational lines; `scratch/autocert_indep_stopped_1221.txt`).

## Earlier running state (11:55)

- `autocert.py ... scratch/indep_chart_conv.json --minor` (the referee's three orders through the certification;
  log `runs/autocert_indep_2305843009213693951.txt`). First attempt without --minor stopped at the 4 GB limit
  (regular representation at an orbit with [E:F_l] >= 42; `scratch/autocert_indep_failed_memory.txt`).
  floc.py --minor: a fixed 96 x 96 minor (nonzero at a random point) is tested first; full matrix only if it is
  singular there. Cross-check only; Theorem C does not depend on it.

## Next

Referee; independent second engine; reuse (result.md Sec. 4).
