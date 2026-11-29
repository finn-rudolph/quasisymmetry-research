STATUS 13:00 | now: PART (a) IS EXACT: kappa^11 s^5 r2 lies in the ideal of the 29 stage-15 equations on h0 = 0 (explicit cofactor identity over Z, 25388 terms, 27480-bit denominator; found on the workstation in 9 min by lane/dixon_abcd.c, checked by maccert.py and by the independent certcheck.py); so nr2 = 0 on J_15(0, g0, 0) for every g0 != 0 | since last: lean solver (triangular block out, own LU, Dixon lifting); the cluster job H0CERT is now only a second computation of the same certificate (orchestrator: it may be cancelled) | next: part (b): universal and line degrees (UNIVPURE, LINEPURE running; universal slice at degree 18 here)

# M120 notes

(started 2026-11-29 07:20; limit 17:20; the first agent was stopped at 10:05, this one continued at 10:08)

## RESUME HERE

Part (a) is done (13:00): see "Exact results", item 0. Nothing depends on H0CERT any more (it would only repeat the
certificate with FLINT's solver). Pending probes for part (b): UNIVPURE (universal, degrees 18-19), LINEPURE (lines
b = g and b = -g/4, degrees 19-21); what their answers mean: `cluster/README.md` and "Part (b)" below.

## Where things stand (12:15)

### Exact results
0. **Part (a): h0 = 0, every g0 != 0: nr2 = 0 on J_15(0, g0, 0).** kappa^11 s^5 r2 lies in I^h on the line b = 0
   (weighted degree 18): DEN * kappa^11 s^5 r2 = sum of 25388 terms NUM_i m_i F_{j_i} over Z, DEN of 27480 bits.
   At kappa = 1: g^5 r2 lies in the ideal of the 29 equations at b = 0, in Q[g, 19 unknowns]; no exceptional set.
   - Certificate: `scratch/lane/h0/h0_k11s5r2.cert` (176 MB, not in git), sha256
     aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399. Log: `lane/h0cert_local.txt`.
   - Regenerate (17 min, SW_MEM_GB=6, 8 cores):
     `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^11*s^5*r2" OUT --lm LMFILE --threads 8 --solver abcd`
     (the first 8 min are Singular's Groebner basis mod p for the pivot columns; `--lm` caches them).
   - Checks: (i) `maccert.py`, exact integer arithmetic on all 60217 columns; (ii)
     `python3 swarm/M120/lane/certcheck.py OUT` (4 s; standard library only, polynomials rebuilt from raw29.json by its
     own code): `CERTIFICATE OK`.
   - Evidence level: exact (a certificate checked by two programs; internally checked; one exporter).
1. **h0 = 0, jets with t_{2,1} = t_{3,1} = 0: nr2 = 0 for every g0 != 0.** kappa^10 s^3 r2 lies in I^h + (t2, t3)
   (weighted degree 15). Two proofs: (i) truncated Groebner basis over Q, 874 elements, 2563-bit coefficients,
   Buchberger check in Singular (`lane/exact_chain.py ... --extra t2j1,t3j1 --targets ..`, 31 min; summary in
   `scratch/lane/leafA/summary.txt`); (ii) an explicit identity DEN * T = sum of 2277 terms NUM * m * F_j
   (`lane/cert_leafA_15.txt`, 1.5 MB, in git; `python3 swarm/M120/lane/certcheck.py swarm/M120/lane/cert_leafA_15.txt`
   takes 0.3 s). Exact, relative to the exporter.
2. **h0 = 0: no jet has nr2 = 3 (any g0, also g0 = 0).** kappa^15 lies in I^h + (r2 - 3 kappa^2), degree 15, explicit
   certificate (9919 x 9919 system, 6200-bit numerators; 10 MB, `scratch/lane/cert/slice3_15.txt`, sha256 cf8cecad..;
   regenerate: `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 15 "k^15" OUT --extra "r2-3*k^2"`, 5 min, 5 GB).
   An instance only; shows the method.

### The statement behind item 0 (first seen mod two primes; now exact)
**kappa^11 s^5 r2 lies in the degree-18 piece of I^h on the line b = 0** (also (a, c) = (3,13), (5,11), (7,9),
(9,7); not (10,6), (13,3)): `scratch/lane/pd_b0_I_17_18.txt` (p = 2^31 - 1), `pure18_b0_p2.txt` (p = 2147483629).
Nothing at degree <= 17. Degree 18, odd parity: 60217 monomials, dim I^h_18 = 34184, 40233 rows m * F_j.
This is a PURE statement (no saturation): one linear system over Q with integer entries < 2^34.

### Structure found (mod p unless marked)
- I^h (line b = 0) is contained in the ideal a of S = {r = i = t = 0} (exact, trivial). The chain results say that
  the saturation by kappa s is a itself: r2 * kappa^a s^c lies in I^h (not only a power of r2).
- The hyperplane kappa = 0 carries a large part of V(I^h) (the truncated basis of I^h + (kappa) has 26 elements up
  to degree 13): this is why truncated computations need saturation steps, and why no "full rank" statement (which
  would transfer from one prime to Q) is available.
- Slices: for a FIXED number c != 0, kappa^15 lies in I^h + (r2 - c kappa^2) at pure degree 15 (c = 3, -1/8, -1/32;
  nothing at degree 14). On the line b = g the same needs degree 17. As a family in c the certificate has high
  degree in c (bigraded probe `lane/slice_probe.py`: nothing with c-degree <= 5).
- Degree schedule: saturating by (kappa, s) at degree bound 11 (4 rounds) and then one pure step at degree 15 gives
  kappa^8 s^5 r2 (`lane/sched_modp.py`, `scratch/lane/sched_11.txt`); bound 9 or 10 is not enough up to 15.
- Not found: raw targets up to degree 17; homogeneous Rabinowitsch (z r2 = kappa^3) up to 17; the bihomogeneous
  blow-up chart (`lane/blowbi.py`) up to 18; the (sigma, beta) chart (`lane/chart_pure.py`): unfinished.

### Why the exact saturation chain was dropped
Coefficients of the reduced truncated bases over Q grow about five-fold per round: D = 12: 1375, 7414 bits;
D = 11: 672, 3534 bits, round 2 exceeded 3 GB in the lift. Four rounds at D = 13 would need bases of 2000 elements
with coefficients of 10^5 bits and an exact Buchberger check on them. The pure statement at degree 18 avoids all of
this: Dixon lifting finds the cofactors (heights 2600 bits at degree 15, 6200 on the slice), and the proof is one
exact multiplication.

### Tools written in this continuation (`lane/`)
- `dixon_abcd.c` (used by `maccert.py --solver abcd`): the rows whose leading monomials are multiples of the
  generators' leading monomials are triangular (17065 of the 34184 pivots at degree 18); only the Schur complement
  (23168 x 17119) is dense: in-place LU mod p with lazy 64-bit arithmetic (65 s on 8 cores), Dixon lifting in
  batches (0.19 s per step, 1800 steps), no library. Polynomial targets and the universal ring are supported.
- `maccert.py`: explicit cofactor certificate for a monomial in a graded piece (pivot columns from a Groebner basis
  mod p, independent rows by FLINT rref, Dixon solve, exact check in Python integers). `certcheck.py`: independent
  checker (standard library, own polynomial code).
- `exact_chain.py`: leaf mode (`--extra`, `--targets`, `--newvars`, `--system blow:..`), generators above the degree
  bound are carried along.
- Probes mod p: `pure_deg.py` (pure degrees of targets; extra generators; new variables), `pure18.py` (dimensions),
  `mono_probe.py`, `sched_modp.py`, `slice_probe.py`, `blowbi.py`, `chart_pure.py`, `univ_probe.py`.

## Part (b): what is known and what to try
- Line b = g: the degree-18 probe is in `scratch/lane/pure18_b1.txt` (see below when finished).
- A certificate for the universal ideal (kappa, b, g free) would settle the whole plane with no exceptional set; the
  request UNIVPURE measures its degree and size mod p.
- Otherwise: lines b = beta g one by one (each a job like H0CERT if its pure degree is 18), and the family in beta
  needs an explicit exceptional set (the brief's one-parameter template).

## Findings of the first agent (07:20-10:05; CLAIM unless marked exact)

1. **Weighted homogeneity (exact, `lane/hom.py`).** With kappa = d_x d_y chi(0) restored (normalised to 1 by (N2)),
   the 29 selected stage-15 equations at a = 0 are weighted-homogeneous: kappa, b, g of weight 1; r_k, i_k, b_k, t_k1
   of weight k. Degrees 4..12 (the step k of Delta P_k). Reason: chi_lambda(p) = chi(lambda p)/lambda keeps (N1) and
   multiplies degree-k data by lambda^k. Each equation also has a z-parity (b, g, i_k, b_k, t_k odd).
   So the (h0, g0)-plane at kappa = 1 is the chart kappa != 0 of P^2 = {(kappa : b : g)}; lines through the origin
   of the (b, g)-plane are the cheap direction (the line coordinate is a grading variable). Write I^h for the
   homogeneous ideal in Q[kappa, b, g, 19 unknowns].
2. **No guard is needed (CLAIM, msolve mod 65521 and 65519, `lane/ms_raw.py`, `scratch/lane/pt_test*.py`).** On the
   raw 29 equations, Rabinowitsch target r2 gives `[1]` at (kappa, b, g) = (1,1,0), (1,0,0), (1,0,1), (1,1,1), (1,1,8),
   (1,-1,4), (0,1,1), (0,1,0), (0,0,1), (0,1,-3), (0,2,7), (0,1,8), (0,1,-1), (0,0,0): also at g = 0 and at infinity
   (kappa = 0). t2j1 is `[1]` at all of these except (0,0,1). At (1,1,1) all 15 deviations r_k, i_k, t_k are in the
   radical. Conjecture: r2 lies in the radical of I^h outright.
3. **Weights make lines trivial for F4.** Raw line b = 0 (kappa = 1, g an unknown, no guard), target r2: unweighted
   msolve is killed at 3 GB; with the Kummer substitution v -> v^weight it is `[1]` in 0.7 s and 0.05 GB (F4 matrices
   at most 4318 x 5635). Lines b = g and b = -g/3: `[1]` in 2.9 s and 1.6 s. The whole plane (b and g unknowns)
   with weights: killed at 3.5 GB after 150 s: not a result.
4. Linearisation along the symmetric family S = {r = i = t = 0}: the 29 x 15 Jacobian has rank 15 at generic points
   of S (rank 12 = full for levels <= 5 from groups <= 5) (`scratch/lane/lin_rank.py`).
5. At infinity (kappa = 0, b and g free): r2^4 is in the ideal already in weighted degree 8 (Singular mod 32003,
   `lane/radprobe.py --fix k=0`).
6. **M = 5 (stage 13) is not enough everywhere:** with the 16 equations of groups <= 5, r2 is `[1]` at (1,1,1),
   (1,0,1), (0,1,1) and on the line b = 0, but NOT on the line g = 0, and generic lines are much slower than with
   M = 6. M = 4: not `[1]` at finite points.
7. **Blow-up chart (`lane/blowup.py`).** Every f_j lies in the ideal of S, so F_j = f_j(r2, r2 v')/r2 are polynomials
   (v' = the other deviations divided by r2). Zeros of the f_j with r2 != 0 = zeros of the F_j with r2 != 0; at r2 = 0
   the F_j are the linearisation applied to (1, v'). The ideal (F_j) is `[1]` mod p WITHOUT a Rabinowitsch variable at
   (1,1,1), (1,0,1), (1,1,0), (1,0,0), (1,2,0), (0,1,1), (0,1,0) and on the lines b = 0 and b = g; not `[1]` at
   (0,0,1) and (0,0,0) (there: r2 = 0 and b2 = .. = 0, all v' free: the linearisation degenerates) and on the line
   g = 0 at isolated b.
8. **The saturation chain reaches 1 (mod p).** Homogeneous line b = 0 (variables k, s = g, 19 unknowns), rounds of
   [reduced Groebner basis up to degree D; divide every element by the powers of k, (s,) r2 dividing it]
   (`lane/chain_modp.py`): D = 13, sat (k, s, r2): 1 after 4 rounds (bases 470, 1540, 1998, 1317 elements);
   D = 13, sat (k, r2): 1 after 6 rounds; D = 14, sat (k, s, r2): 3 rounds; D = 12: stops without 1.
   Dehomogenised (kappa = 1) Singular run with r2-divisions only: 1 at degBound 14 (`lane/r2sat.py`), the quotients
   are monomials: g t2, g t3, t2^2, i2 t2, ... then t2, t3, g^3, t4, t5, r2, then 1: so r2^3 in I on that line.

## The exact method that works (`lane/exact_chain.py`)

Per round: reduced truncated Groebner bases mod many 31-bit primes (Singular), CRT and rational reconstruction in
Python, then exact checks in characteristic 0: (a) generators reduce to 0 mod G, (b) Buchberger criterion up to
degree D (std(G) under degBound, every element reduces to 0), (c) leading monomials = those mod p. For a
weighted-homogeneous ideal with integer generators this proves <G>_d = J_d for d <= D (dimension count:
dim_Q J_d >= rank mod p = dim <G>_d >= dim J_d). Then divide by k, s, r2 and repeat. If 1 appears, (k s r2)^N is in
I^h(line): r2 = 0 on every jet over every point of the line with g != 0.
Tested: line b = 0, D = 12, round 0: 100 primes, 255 elements, coefficients up to 1368 bits, mod p and lift 48 s,
verification 47 s, VERIFIED (`scratch/lane/ec4_0_1_D12/`). D = 12 does not reach 1; D = 13 does (mod p).
Why not Singular over Q directly: std over Q with degBound 11 on the dehomogenised line did not finish in 5 min
(mod p: 1 s); the reduced basis has coefficients of 1400 bits already at D = 12.

## Dead ends (with scope)
- Homogeneous truncated std (raw system, saturation by kappa and g only): nothing divisible up to degree 14.
- Singular `lift` mod p (cofactor supports), in the brief's chart (dp) and in the weighted ring with a Rabinowitsch
  row: more than 1.4 GB / 2 GB, killed. So no pure Macaulay certificate (M112's shape) for a line was built.
- Filtered Macaulay matrix at degree 14 on the line b = 0 (`lane/mac.py`, `lane/chain.py`): 3844 x 9276 per parity,
  rank 3620; r2 g t2 etc. are NOT in its row space: Singular's inhomogeneous degBound uses degree drops (mutants),
  the pure degree is higher (not found up to 17: `scratch/lane/pure_deg_b0.log`).
- Transfer from one prime by properness ("a projective scheme empty mod p is empty over Q", equivalently: a
  homogeneous Macaulay matrix of full column rank mod p has full column rank over Q): needs a projective
  formulation. The blow-up chart removes S, but the weighted compactification has solutions at "deep infinity"
  kappa = b = g = 0 (b4, b5 and the v' free), so emptiness mod p fails there. Not pursued further.
- Rank-drop / minors by interpolation mod p for one-parameter families of line certificates: needs a single explicit
  matrix (pure certificate), which is too large here (see above).
