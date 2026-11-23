Last updated 2026-11-23 11:45 by M80 (Claude Opus 5.5)

# M80 notes

Status (11:45): Theorem C (`theorem.md`) written; certification running at two primes (`certify.sh`, logs
`runs/certify_<l>.txt`, verdict by `check_certify.py`); U1 certified at l = 2^61 - 1 and 2^62 - 57. result.md drafted.

## Route (and why it differs from the map)

The map's exact resultants of factor pairs are too slow (timed: degree (23,41)x(21,37) pair 41 s, bigger ones
minutes; ~1000 big pairs). Instead (all exact statements; the computations mod a prime are exact over F_l):
1. Rank criterion: rho := rank of A_2(r, z) over Q(r, z) = 96, exact (`rho.py`, `runs/rho_K2.txt`). e_U is in the
   Q(r, z)-row space (Theorem B), so rank A(p) >= 96 implies e_U in the row space of A(p), for all three U, every A2.
2. Reduction: rank over Q(p) >= rank of the reduction at a prime P above l (p P-integral).
3. `floc.py`: for each factor phi of the base order: G = gcd_s prod_psi Res_z(phi, psi) mod l; all orbits over
   F_l-bar (fq_default), z by gcds, rank A_2 over the residue field (regular representation; `test_rank.py` checks it
   against plain elimination, `runs/test_rank.txt`).
4. `tropint.py` (global): a non-integral point of F' has its valuation vector on a common ray of factors of all eight
   orders with a common edge root (Lemma V; all coefficients l-units, asserted). Left for U1-U3: w = (-1,-2) at
   T = r^2/z in {1/2, 3/8} (exact Phi = (2T-1)(8T-3)^5, `infpar.py`) and w = (0,-1) at r = 2 (U3: also 6/5).
5. Local tests (`tropint.py --infpar 1/2, 3/8`, `--infz 2, 6/5`, `--at` the five low-rank non-chart points
   (-8,40), (0,-1), (0,16), (0,24), (2,0); `--blowup 0,-1,-501/160` for the common tangent at (0,-1)); axis cases by
   the unit-coefficient argument (flag if every order has an axis factor).

## Done

- rho = 96 exact (rho.py, 174 s).
- U1 at both primes: certify OK (44 / 42 orbit incidences; low-rank orbits only the five non-chart points).
- Internal checks: rank_at vs plain elimination (random points of degrees 1-6, and the low-rank points);
  F_p-rational orbits at 65521 contain M76's seven fmeasure points; brute force at p = 1009 (`brute.py`) running
  against floc at 1009.

## Dead ends

- Sylvester-assignment degree bounds as integrality certificate: not attained for the big factors (structural
  branches at infinity). Replaced by the tropical test.
- Exact resultants of big factor pairs (the map): too slow (see above).

## Next

- finish certify U2, U3 (both primes), brute-force comparison; sync LEMMA; result.md final.
