Last updated 2026-11-23 09:42 by M76 (Claude Opus 5.5)

# M76 notes

Status (09:42): Part A answered for all five lines, EXACT relative to X41's line reductions (internally checked, not
refereed). Running: footing (K77 directly on qexp's raw J restricted to the lines). Next: second engine (Singular
quotient over Q[tau]), theorem.md, then Part B if time.

## Route taken (and why)

Brief's option (a) (exact pairwise resultants of bivariate content factors) is avoided. A2 is linearised too: the
Macaulay rows A2^k * row_i (k = 0..K) of N(tau, A2) are vectors over Q[tau] indexed by (A2-power, Y-key). K77's
Lemma then works over Q[tau] (one parameter): a fraction-free elimination over Z[tau] ending in e_(0,u_m) gives
c(tau) e_um in the Q[tau, A2]-row module of N, c = product of univariate content factors. Two irreducible
polynomials over Q with a common root are associates, so the common exceptional tau of several eliminations are the
roots of the factors common to all of them (exact set intersection of FLINT-normalised factors; no resultants).
Several K may be combined (each elimination is a valid certificate).
- `m76lib.py` (loaders: X41's line reduction; qexp's raw J on a line), `mac_test.py` (mod p: smallest K),
  `minors_p.py` (mod p: gcd of maximal minors' dets), `uelim.py` (exact univariate elimination, one target),
  `uelim2.py` (several targets, staged zero normals; for the raw J), `rootcheck.py` (exact: Macaulay membership over
  Q(tau0) via the regular representation of Q[tau]/(f), flint fmpq_mat ranks).

## Done (exact, relative to X41's line reductions `swarm/X41/runs/guard11_<line>.json.gz`)

K needed (mod p, random tau0): 2 on g/h = -16, -8, 2, 8; 1 on h0 = 0. Eliminations: seeds 0-3 (and 101, 102 on
g_m16), each 1-3 s (random-among-all pivots: 30-60 s, more factors). Logs: `scratch/uelim_lines.log` and the
g_m16 run (regenerable; see `runs/` once copied).
| line | K | common factors over all eliminations (all u) | root check (rootcheck.py, exact) |
| g=-16h | 2 | 19 tau^2 + 3 | rank 95 = generic, all e_u in row space |
| g=-8h | 2 | 80 tau^2 - 1, 1408 tau^2 - 1, 11 tau^2 + 3 | all pass (rank 96) |
| g=2h | 2 | 28t^2-1, 2t^2+3, 18t^2+1, t^2+3, 2t^2+1, 10t^2-1 (s2v: five of them) | all pass (rank 108) |
| g=8h | 2 | 928 tau^2 - 1 | pass (rank 95) |
| h=0 | 1, 2 | K=1: one factor of degree 60; K=2: 3t-1, 3t+1, 5t^2-3; none common to both K | K=2 roots pass (rank 91) |
So on each of the five punctured lines, at every tau0 != 0 and every A2, every u_m is in the row space of N:
Prop. 1 (M75) gives no kernel with v_s0 = 0 at any background (on h0 = 0: kernel = span of the tail).
mod p cross-check (internal, different method): g_m16, gcd of three 95x95 minors' dets trivial off tau = 0.

## Dead ends

(none)

## Next steps

Footing: raw J (K = 5 needed mod p; 15 of 21 normals in the row space at K = 5, the other six s6v, s7v, nr7, nr8,
ni7, ni8 need a second stage with the 15 deleted). Second engine: Singular quotient(M, e_u) over Q[tau] on g_m16.
