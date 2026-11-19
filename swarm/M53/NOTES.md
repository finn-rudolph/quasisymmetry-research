Last updated 2026-11-19 09:47 by M53 (Claude Opus 5.5)

# M53 NOTES: one-parameter exactness pilot over Q

**Status (09:47):** LANE DONE. Theorem 1 (calibration, g0 = 6) and Theorem 2 ((AX0_2)(ii), all h != 0) exact
(theorem.md); result.md final; both reproduction scripts rerun with identical content hashes. No cluster request.

## Setup facts
- Singular STARTS under `swarm/sw run` (ulimit -v 3 GB): tested 08:23 (`runs/t.sing`). I still run it through
  `singrun.py` (wall-clock limit + RSS guard, kill by process group) called from Python under `swarm/sw run`.
- Prior-art scripts copied to `prior/` (from the checker's scratch dir): `build_q.py` (chart B plane over Q -> JSON),
  `mksing.py`, `supp.py` (Singular lift at a point mod p, support), `canon4.py` (fixed support, pivots at random t*,
  N points mod 2^31-1, rational reconstruction, denominator factors), `canon_q.py` (exact solve at rational points).
  Their outputs `o_nat.txt`, `o_rev.txt` (generic line (3,-7)+t(2,5)).

## Plan
1. Calibration: chart B (X37 plane build over Q, specialised to g0 = 6, t = h0). Support from a lift mod p at one
   point; pivot columns at a random t*; two column orders; modular values at many t, many primes; rational
   reconstruction in t, CRT; exact flint check of D(t) = sum C_i F_i; gcd(D_1, D_2) = guard power; second verifier
   (Singular, own text) + fault injection.
2. Measure the one-parameter candidates: (AX0)(ii) stage 10 h symbolic; (AX0_2)(ii) stage 10 h symbolic.
3. Lift the chosen one; write `cert_line.py` as the reusable tool.

## Log (workstation time, `date`)
- 08:25 `runs/planeB_Q.json` (X37 plane build over Q, 21 rows + guard, 0.6 s); `mkline_iia.py` -> `runs/g6.json`
  (line g0 = 6, t = h0; 22 rows incl. 6 t (16 t + 6) s1v tt - 1; sha256 7475868e...).
- 08:27 support at a random t0 mod 2147483629: 295 unknowns in 11 cofactors (same as prior art); struct nat/rev:
  214 equations, rank 210, square 210 x 210, entry t-degree <= 23.
- 08:28 values: 600 points per prime, 5 s per prime (vectorised entry evaluation + flint solve).
- 08:31 recon (nat) per prime: deg D = 227, numerators deg <= 228, 69 non-zero unknowns, 16029 coefficients. With 50
  primes (1550 bits) 462 coefficients still fail; max height so far 1266 bits (num + den).
- 08:33 MEASURED for step 2: (AX0)(ii) stage 10, slice h = 3 mod 65521 (M34 exporter copy `ax0/ax0_par53.py`,
  --elim 1): 61 equations in 13 unknowns + T2 (g1 guard) + T (target), 11519 terms, degree <= 12; Singular std [1]
  in 0.55 s, but lift(I, 1) for target az has 40402 terms in 20 cofactors (61 s, 0.7 GB). A fixed-support certificate
  of that size (40k unknowns) does not fit the method: needs a reduced core first (K59-style) or another candidate.
- 08:38 recon nat with 94 primes (2914 bits): all 16029 coefficients, max height 1277 bits (num + den; the symmetric
  rational reconstruction needs max(bits) < bits(M)/2, so ~1600 bits were not enough at 50 primes). D monic, deg 227;
  cofactor coefficients: 69 non-zero unknowns in 9 cofactors, 15001 non-zero rationals. JSON 4.9 MB, xz 1.6 MB
  (`runs/g6.nat.cert.json.xz`, committed; the .json is regenerable: values + recon, ~10 min).
- 08:39 `cert_line.py verify` (flint fmpq_mpoly): IDENTITY VERIFIED in 0.4 s; control (+1/7 at one coefficient) detected.
- 08:40 `verify2_sing.py` (own parsing, integer scaling, Singular char 0; rows rebuilt via X37 `lift.generators(10,
  imag='plane')` and substituted h0 = t, g0 = 6 in Singular): ROWS_DIFFERING 0, REMAINDER_TERMS 0, all 15001 cofactor
  terms parsed: IDENTITY VERIFIED (0.6 s). Faults at coefficients 0, 7777, 15000: all FAILED (remainders 47-169 terms).
- 08:37 (AX0)(ii) model-J core (M48 `j48.py`, s = 0, g1 promoted; `ax0/probe_j_ii.py`): 24 eqs in 6 unknowns
  (k3v3, k4v0, k4v4, k5v0, k6v0, k7v0), params (h, g1), 22388 terms, deg <= 39, pivots const * h^a g1^b. At h = 3 with
  g1 an unknown (+ g1 T2 - 1, k3v3 T - 1): Singular std [1] in 0.3 s, but lift(I, 1) died at 2.4 GB after 228 s
  (`ax0/probe_j_ii_pt.py`). With g1 a parameter the statement is two-parameter (out of the pilot's scope).
  => (AX0)(ii) does not fit the one-parameter fixed-support method locally (measured reason).
- 08:41 `mkline_x37.py` (generic X37 chart -> line system): first chart (r2 != 0) on h0 = 0, t = g0: 34 rows in 12
  unknowns + guard g0 nr2 tt - 1, t-degree <= 18 (`runs/h0first.json`). Support (lift at a point) running.
- 08:48 h0 = 0 first chart support (Singular lift at a random g0 mod 2147483629): "no more memory" at 2.5 GB after
  8 min. => (ii-a) first target on h0 = 0 does not fit locally (measured).
- 08:50 (AX0_2)(ii) (M = 2, s = 0, stage 10) slice h = 3 mod 65521 (`ax0_par53.py --M 2 --h 3`): 68 eqs, 12 unknowns;
  Singular std [1] 0.2 s; lift(I, 1) for target ay: 2182 terms in 13 cofactors, degree <= 6, 0.2 s. FEASIBLE.
- 08:51 symbolic h mod 65521: ELIM 76 -> 56 eqs in 10 unknowns (k3v1 k3v3 k4v0 k4v2 k4v4 k5v0 k5v1 k6v0 k6v2 k7v0),
  degree <= 23, 11554 terms, GUARD h only (as M34's cluster job AX0M2).
- 08:52 `ax0/which_vanish.py` at h = 3 (symbolic export specialised): exactly k3v1, k3v3, k4v2, k4v4, k5v1, k6v2 vanish
  on V (radical membership [1]); k4v0, k5v0, k6v0, k7v0 do not (free on the symmetric family).
  Plan: certify each of the six over Q(h) (two orders, gcd = power of h), then check exactly that the 11 targets of
  (AX0_2)(ii) (ay az s1 s2 s3 uy3 uy4 uy5 uz3 uz4 uz5) lie in the ideal of the six.
- 08:53 `ax0/ax0_q.py` (M34 exporter path over Q, Q-version of the guard factorisation): `runs/ax0/m2q_L10.json`, same
  shape as mod p (56 eqs, 11554 terms, GUARD h). `mkline_ax0.py` -> `runs/ax0/m2_<c>.json` (58 rows, t-degree <= 22).
- 08:56 SERIES ROUTE added to cert_line.py (`series`): power series of the canonical solution around a random t0 mod P
  (one dense inverse of A(t0), sparse recursion with B_k; Pade by extended Euclid mod s^N in recon). Calibration: 0.1-0.2 s
  per prime instead of 5 s; certificates identical to the point route (D and cofactors equal), nat and rev.
- 08:57 rev (150 primes, 700 points): deg D = 293, numerators <= 299, 41394 coefficients <= 1638 bits, 15.9 MB (not in
  git). flint verify + control OK; Singular verify2 OK (38914 terms), fault at 20000 -> FAILED.
- 08:58 gcd: D_nat = t^4 P215 P8, D_rev = t^4 P287 (10t^2 - 30t - 1); gcd = t^4 => Theorem 1 (theorem.md).
- 09:04 `calib_g6.sh`: full rerun from X37's build, 1 min 48 s, identical content hashes (nat 728da503, rev 4ea7f4dc).
- 09:00 k4v4 system of (AX0_2)(ii): support 1295 unknowns, square 981 x 981, entry t-degree <= 16; point route
  ~0.25 s per point (too slow for N ~ 2 deg points x 100+ primes) -> series route.
- 09:02 k4v4 order nat: deg D = 548, numerators <= 557, 613 non-zero unknowns, 342603 coefficients; with 39 primes
  half reconstruct (<= 797 bits). Too big to verify comfortably -> other orders.
- 09:05 CHAIN: setting proven coordinates to 0 collapses the later links: supports k4v4 1295 -> k3v3 120 -> k4v2 9 ->
  k3v1 3 -> k5v1 3 -> k6v2 3 (`runs/ax0/ch_<c>.json`, `chain_link.sh <c> N nprimes [order2]`).
- 09:07 links k6v2 (D = h^6), k5v1 (gcd h^4), k3v1 (D = 1), k4v2 (gcd h^2): flint + Singular VERIFIED, controls OK.
  verify2_sing.py fixed for rational rows (row i scaled by its denominator d_i, cofactor divided by d_i).
- 09:09 k3v3 link: nat/rev gcd = h^8 (8h^2 - 7) -- a COMMON ARTEFACT of nat, rev and rand1; order degasc: D = h^7 P48,
  gcd(D_nat, D_degasc) = h^7. Both verified (flint + Singular). Lesson: try several column orders; degree-ascending
  orders gave much smaller certificates (k4v4: degasc 214 / degasc_r1 208 / degasc_lex 230 / degasc_rev 234 vs nat 548).
- 09:15 `ax0/targets_check.py`: (1) all 11 targets of (AX0_2)(ii) (ay az s1 s2 s3 uy3 uy4 uy5 uz3 uz4 uz5) vanish when
  the six coordinates are 0 (exact, flint); (2) the exact export reduced mod 65521 equals the mod-p export of M34's
  code path (56 = 56 equations, up to scalars).
- 09:17 k4v4 degasc_r1: 169 primes, deg D = 208, num <= 209, 64889 coefficients <= 1003 bits, 8 MB (not in git;
  content sha256 74f4674a...). flint VERIFIED (+control), Singular VERIFIED (29549 terms).
- 09:24 k4v4 degasc: deg D = 214, 71063 coefficients <= 1034 bits; gcd(D_degasc_r1, D_degasc) = h^10 (h^2 + 1): common
  non-guard factor. The symbolic mod-p runs (h a ring variable, guard h) exclude h = +-i, so it is an artefact.
- 09:26 `order_probe.py` (D mod one prime for several orders, gcd with a reference): degasc_lex 230 and rev 280 avoid
  h^2+1 (gcd with D_degasc_r1 mod p = t^10); degasc_rev 234, degasc_r2 188, degasc_r3 198, degdesc 418 contain h^2+1.
- 09:27 (AX0)(ii) stage 10 over Q (`ax0_q.py --M 1`, 47 eqs, 12 unknowns, guard h; `ax0/vanish_q.py`): vanishing
  coordinates k3v1 k3v3 k4v2 k4v4 k5v1 k6v2 k7v1; point lifts (terms, ms): k5v1 7132 (17.5 s), k6v2 7133, k3v1 14001,
  k4v2 15107, k7v1 71469, k4v4 73899, k3v3 no answer in 90 s. A chain from k5v1 needs a ~7k-unknown first link
  (dense inverse ~6000^2 per prime): cluster-sized; to be measured after Theorem 2.
- 09:31 k4v4 degasc_lex: 169 primes, deg D = 230 (t^10 (2t^2+1) P_4 P_214), 92391 coefficients <= 1053 bits, 11.8 MB
  (content sha256 de6e4c7a...); flint + Singular VERIFIED, fault at 31000 -> FAILED. gcd(D_degasc_r1, D_degasc_lex)
  = t^10 => all six links closed => Theorem 2 (theorem.md). ax0_chain.sh fixed to use degasc_lex.
- 09:33 rerun of ax0_chain.sh started in scratch: export identical, targets check OK, six line files identical.
- 09:36 calib_g6.sh rerun with the current code: identical content hashes (728da503, 4ea7f4dc), gcd t^4.
- 09:40 cleanup: removed regenerable probes (m2_*.json, slice .ms, jii/vanish scripts, verifier .sing files) and the
  ignored value arrays (vals/, vals_ax0/: ~790 MB). Large certificates live in .../scratchpad/m53big (not in git).
- 09:42 (ii-b) line 16 h0 + g0 = 0 MEASURED ONLY (brief: lift only if LDvD2 fails; still running): `mkline_m31.py`
  -> `runs/m31LD.json` (M31's 5 polys + tt s1v - 1): support 907, square 581, degasc: deg D = 323, ~80k coefficients.
  Fits locally (~10 min per order).
- 09:47 ax0_chain.sh full rerun (scratch): export identical, targets OK, line files identical, 12 certificates with
  identical content hashes, 12 x flint + 12 x Singular VERIFIED, 6 gcds = powers of h. Lane done.
