Last updated 2026-11-23 09:05 by M76 (Claude Opus 5.5)

# M76 notes

Status (09:05): Part A, line g_m16 in progress with a NEW route (below), better than the brief's resultant route.

## Route taken (and why)

Brief's option (a) (exact pairwise resultants of bivariate content factors) is avoided. Instead A2 is linearised
too: the Macaulay rows A2^k * row_i (k = 0..K) of N(tau, A2) are vectors over Q[tau] indexed by (A2-power, Y-key).
Then K77's Lemma works over Q[tau] (one parameter): a fraction-free elimination over Z[tau] that ends in e_(0,u_m)
gives c(tau) e_um in the Q[tau, A2]-row module of N, with c = product of univariate content factors. Common
exceptional tau = irreducible factors common to all eliminations: exact univariate gcds/equality, no resultants.
- `m76lib.py` (loader), `mac_test.py` (mod p: smallest K), `minors_p.py` (mod p: gcd of maximal minors' dets),
  `uelim.py` (the exact univariate elimination).
- g_m16: at a random tau0 mod 65521, K = 2 suffices for all three u (147 x 261, rank 95); mod p the gcd of three
  95 x 95 minors' dets is trivial off tau = 0 (`minors_p.py g_m16 2 3`, 12 s). Exact elimination (seed 0): 2 s,
  last row e_u, 49 content factors (tau-degrees 2..106).

## Done

(in progress)

## Dead ends

(none yet)

## Next steps

uelim.py on g_m16 with several seeds: common factors; then the other four lines; then footing (raw J replay).
