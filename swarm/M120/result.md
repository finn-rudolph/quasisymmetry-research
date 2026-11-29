Last updated 2026-11-29 13:20 by M120 (Claude Fable 5.2)

# M120 result (interim: part (a) is exact; probes for part (b) are pending on the cluster)

Notation: the 29 selected stage-15 equations of `swarm/M112/astra/PROOF.md` Sec. 2 at a = 0 (s0 = 0), in b = -h0,
g = g0/2 and the 19 unknowns r_k, i_k (k = 2..6), b_k (k = 2..5), t_k = t_{k,1} (k = 2..6); file
`lane/raw29.json` (the exporter's output, sha256 48762baa..). I^h = the ideal of their homogenisations with an
extra variable kappa (weights: kappa, b, g: 1; x_k: k), on the line b = 0 with s = g. Every statement "T lies in
I^h" is, at kappa = 1, a polynomial identity in the original ring; the grading is only the way the identity was
found. All results are relative to the exporter (one exporter; brief, part (c), not done).

## Results

1. **Part (a), h0 = 0: exact.** For every g0 != 0 (complex too) every chi in J_15(0, g0, 0) has nr2 = 0; no
   exceptional set. Proof and how to check it: `PROOF_A.md`.
   - The identity: DEN * kappa^11 s^5 r2 = sum of 25388 terms NUM_i m_i F_{j_i} over Z (weighted degree 18, DEN of
     27480 bits); at kappa = 1: g^5 r2 lies in the ideal of the 29 equations at b = 0.
   - Certificate: `scratch/lane/h0/h0_k11s5r2.cert` (176 MB, not in git), sha256
     aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399; log `lane/h0cert_local.txt`; rebuilt in 17 min by
     `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^11*s^5*r2" OUT --lm LMFILE --threads 8 --solver abcd`.
   - Checked in exact integer arithmetic by `lane/maccert.py` and by the independent `lane/certcheck.py` (standard
     library, own polynomial code; tampered files fail).
   - Evidence level: exact (a certificate checked by two programs of this lane; no referee yet); one exporter.
   - Degree 18 is minimal mod p (`scratch/lane/univ_probe_line0_17.txt`); the degree-18 forms phi(kappa, s) with
     phi r2 in the ideal are spanned by kappa^a s^c, (a, c) = (3,13), (5,11), (7,9), (9,7), (11,5).
2. **Exact: h0 = 0, jets with t_{2,1} = t_{3,1} = 0 have nr2 = 0 (every g0 != 0).** kappa^10 s^3 r2 lies in
   I^h + (t2, t3), degree 15.
   - Certificate in git: `lane/cert_leafA_15.txt` (2277 terms, 2559-bit denominator); check:
     `python3 swarm/M120/lane/certcheck.py swarm/M120/lane/cert_leafA_15.txt` (0.3 s, standard library).
   - Second engine: truncated Groebner basis over Q with an exact Buchberger check in Singular
     (`lane/exact_chain.py 0:1 15 DIR --sat k,s,r2 --extra t2j1,t3j1 --targets "k^10*s^3*r2,k^9*s^4*r2"`, 35 min;
     `scratch/lane/leafA/summary.txt`).
   - Evidence level: exact (certificate checked by two programs; internally checked, no referee yet).
3. **Exact (an instance): on h0 = 0 no jet has nr2 = 3, for any g0 (also g0 = 0).** kappa^15 lies in
   I^h + (r2 - 3 kappa^2), degree 15; certificate of 6212 terms (10 MB, `scratch/lane/cert/slice3_15.txt`, sha256
   cf8cecad73f7629bd68a27849065be9ab99ed4189e42c8746e36591fdd40bbfd; regenerate:
   `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 15 "k^15" OUT --extra "r2-3*k^2"`, 5 min, SW_MEM_GB=5).
4. **Part (b): open.** Mod p (CLAIM, one prime each):
   - line b = g: no form phi(kappa, s) with phi r2 in the degree-18 piece (`scratch/lane/univ_probe_line1_18.txt`);
     so lines other than b = 0 need degree >= 19 and so does the universal ideal;
   - fixed slices r2 = c kappa^2 on b = g: kappa^17 in the slice ideal (degree 15 on b = 0);
   - universal ideal: nothing for r2 kappa^a g^c up to degree 17 even with t2 = t3 = 0 added.
   Requests UNIVPURE (universal, degrees 18-19) and LINEPURE (lines b = g, b = -g/4, degrees 19-21) measure the
   degree and the size of the linear system.
5. **Part (c): not done.**

## What this says about the structure (heuristic unless marked)

- I^h lies in the ideal a of the symmetric family S = {r = i = t = 0} (exact: every monomial of every equation
  contains a deviation). On b = 0 the saturation of I^h by kappa s is a itself (mod p): r2 times a monomial in
  kappa, s lies in I^h, not only a power of r2. So over h0 = 0 the scheme of the 29 equations is the reduced
  family S, for every g0 != 0.
- The hyperplane kappa = 0 carries a large part of V(I^h) (the truncated basis of I^h + (kappa) has 26 elements up
  to degree 13). Consequences: truncated Groebner computations need saturation steps (degree drops); no
  "full column rank" statement, which would transfer from one prime to Q, is available; Hilbert-function arguments
  with the free bound I^h in a never close.
- The statement is nevertheless a PURE one at a moderate degree (18): one linear system with small integer entries.
  Its solution is short (2600 bits at degree 15, 6200 bits on a slice), far below the Hadamard bound, so Dixon
  lifting with early termination finds it quickly, and the proof is one exact multiplication.
- b = 0 is special: slices collapse at degree 15 there and at 17 on b = g.

## What failed, with scope

- **Exact saturation chain (the first agent's method; `lane/exact_chain.py`).** Shown: every round can be verified
  over Q (round 0 at D = 12: 255 elements, 1375 bits; rounds 0-1 at D = 11: 159 and 399 elements, 672 and 3534
  bits). Failed: the coefficients of the reduced bases grow about five-fold per round (D = 12, round 1: 7414 bits,
  killed at 5 GB in the lift; D = 11, round 2: killed at 3 GB). Four rounds at D = 13 are out of reach on the
  workstation and probably on the cluster. Might still work: nothing I would spend time on, since the pure
  statement replaces it on b = 0.
- **Universal chain mod p at D = 13** (saturation by kappa, g, r2): stops without 1 (`scratch/lane/cm_univ_D13_kgr2.txt`).
- **Low pure degree for the raw ideal**: nothing up to 17 for r2^n (n <= 6), r2 t2, r2 t3 and others
  (`scratch/lane/pd_b0_I*.txt`); homogeneous Rabinowitsch z r2 = kappa^3: nothing up to 17; bihomogeneous blow-up
  chart of S (`lane/blowbi.py`): no monomial up to 18; saturation at bound 9 or 10 followed by a pure step up to 15:
  nothing (bound 11 then 15 works).
- **Slices as a family.** For fixed c the slice r2 = c kappa^2 is a small exact problem, but as a family in c the
  certificate has high degree in c (nothing with c-degree <= 5 at weighted degree 15, `lane/slice_probe.py`); an
  explicit exceptional set in c would need the rank-drop locus of a 10^4 x 10^4 polynomial matrix. Not pursued.
- **(sigma, beta) chart with i2..i6 eliminated** (`lane/chart_pure.py`): on beta = 0 the target appears at chart
  degree 20, where the chart ring has 336218 monomials: larger than the raw problem (60217 per parity).

## Unfinished runs and pending requests

- Cluster, all probes mod p for part (b): UNIVPURE (job 30964529: universal ideal, degrees 18-19), LINEPURE
  (30965684: lines b = g and b = -g/4, degrees 19-21), UNIVPURE2 (requested 13:00: universal, degrees 20-21, keeps
  the leading monomials). What each answer means: `cluster/README.md`.
- H0CERT (job 30963876) is superseded by item 1; if it ran, it is a second computation of the same statement with
  FLINT's solver.

## Lessons that would change a future decision

- Before building an exact Groebner chain, test whether the target is a pure-degree statement at a slightly higher
  degree: here degree 18 pure replaces four saturation rounds at degree 13, and its certificate is short.
- For a monomial target in a graded piece, an explicit cofactor certificate by Dixon lifting (`lane/maccert.py`) is
  far cheaper than a verified Groebner basis over Q: 4 s against 35 min at degree 15, and the proof is checkable
  with the standard library. The pivot columns come free from a Groebner basis mod p.
- In a Macaulay matrix half of the pivots are free: the products m F_j with distinct leading monomials form a sparse
  triangular block. Taking it out (`lane/dixon_abcd.c`) made the degree-18 system (34184 unknowns) a 9-minute job in
  4 GB on the workstation; FLINT's dense route needed about 50 GB. FLINT's `nmod_mat_lu` allocates temporaries of
  the size of the matrix; a plain in-place LU with lazy 64-bit reduction was faster here.
- The rational solutions are short: 27480 bits at 34184 unknowns, 40 times below the Hadamard bound. Lift in
  batches and stop when the reconstruction passes the exact check; never lift to the a priori bound.
- Homogenising with an extra variable is free for any weights; what matters is how thin the hyperplane at infinity
  is. Here it is fat, which explains the degree drops.
- Singular's `deg` and `degBound` ignore zero weights in `a(..)` and matrix orderings (they return the total
  degree): a weight-zero parameter cannot be truncated that way.
- `argparse` reads `--line -1:4` as an option; write `--line=-1:4`.

## Ideas not pursued, and what I would try next

1. **Universal certificate (part (b) with no exceptional set).** If UNIVPURE or UNIVPURE2 finds forms
   phi(kappa, b, g) with phi r2 in the universal ideal whose common zeros avoid kappa g != 0, the proof is again one
   linear system, and `maccert.py univ D "<phi>*r2" OUT --lm LMFILE --solver abcd` is the job (tested on a small
   universal case). Its dense block costs 8 bytes times (rows - triangular) x (pivots - triangular): about 150 GB
   at degree 20 and 450 GB at degree 21, with an LU of about 5 h and 25 h on 8 cores (cubic extrapolation from 65 s
   at 17119). Beyond degree 21 the Groebner basis mod p for the pivot columns does not fit 48 h in Singular; then
   the pivot columns must come from the LU itself (column skipping; 2-3 times the memory) or the triangular block
   must be enlarged with certified low-degree basis elements.
2. **Lines one by one** (job like H0CERT each, if LINEPURE gives degree 19-20): exact but only countably many lines;
   the family in beta = b/g then needs an explicit exceptional set, which I do not know how to get at this size.
3. **Fixed-slice family**: the exceptional values of c = r2/kappa^2 are the non-zero roots of the last invariant
   factor of a polynomial matrix; mod p for all c at once this is a gcd of two minors, and enough primes together
   with a Hadamard bound would transfer it to Q. Heavy; not started.
4. **Part (c)**: untouched. The certificates here only need the 29 polynomials, so a second exporter that
   reproduces `lane/raw29.json` (or shows that its polynomials follow from the stage-15 conditions) upgrades every
   result above at once.
