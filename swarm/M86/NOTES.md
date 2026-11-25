Last updated 2026-11-25 13:39 by M86 (Claude Fable 5.2)

# M86 notes (memory of the lane; read with MISSION.md)

**Status (2026-11-25 13:39): PAUSED for cluster answers: M86/VERT2 (nr3wt; or M85/FRECON2 nr3wt 30370912 instead) and
M85/FRECON2 Z2 (30370917). Closed at t = 3 mod v so far (CLAIM): a3vwt, crt, Bs, Bn void (M85), a2vwt (FRECON2), cut and
cvt (Proposition K, `theorem.md` Sec. 3), nr2wt (Corollary V0, `theorem.md` Sec. 4). Open: nr3wt, Z2. Lemma R with
lengths is written in general form (`theorem.md` Sec. 1-2). Nothing is refereed. No local run is going.**

## RESUME HERE

1. **nr3wt** (k = 5). VERT answered (2026-11-25 13:39; `rounds/R11/cluster_out/M86_VERT/VERT_30489653.txt`, `VERT_30489655.txt`;
   inputs 1ac4ce6c / 0f09dbe7, msolve 0.11.0; Jbar_5: 120 elements, dim 2, mult 62): at both primes the family HAS
   (t - 3)-torsion; its support over t0 = 3 is one surface W = {t = 3, tau = 0, yn2 = 0, y2^2 = -(9/2) y3} (dim 2,
   mult 2); BB_1 over t0 = 3 is the axis {tau = yn2 = y3 = y2 = 0}, which lies in W. So Corollary V0 does not apply.
   Proposition V does if no associated prime of the torsion Gamma lies in the axis (Lemma V2): then every vertical
   associated prime P has y2, y3 not in P, the order of tau at P is 1 ((V2)) and (V3) holds by Lemma W (transfer
   from a3vwt, k = 1, M85 REVIEW verdict 2). Requested: **M86/VERT2** (`cluster/README.md`).
   - VERT2 "TEST (V2): ... : 1" at 65521 (and 65519): nr3wt is closed at t = 3 mod v (CLAIM) by Proposition V with
     M83's D = 1 (cluster 30349429) and M83's basis over Q(t) (`swarm/M83/runs/trecon_nr3wt_k5.txt`: 23 elements,
     G1 1/1, G2 0 of 24, no denominator divisible by either prime).
   - VERT2 "... : 0": associated primes of the boundary scheme mod p sit in the axis over t0 = 3 (order 5): the
     method stops there; nr3wt then depends on FRECON2 nr3wt 30370912 (line "FRECON nr3wt k=5: (T2) in family form
     HOLDS at 65521 and 65519"; checks as in item 2). If FRECON2 also fails to finish: that is the state to report.
2. **Z2**: M85/FRECON2 Z2 30370917. Check input hash 1ac4ce6cdf43872d (65521), exact rows 248c1ead32914174, the
   checkout, "dropped: []", hold-outs 65521 and 65519, failures 0, G0 1, G2 0 of 25, G1 1/1, the two (G'3) lines
   clean, and the line "FRECON Z2 k=1: (T2) in family form HOLDS at 65521 and 65519". Z2's (T1f): D(3) = 49 != 0
   (cluster 30349452, 65521 only).
   - "RECONSTRUCTION FAILED" or a Singular time-out: unfinished: ask for the rerun (150 primes; longer Singular limit).
     No lighter route is known for Z2: Corollary V0 would need a basis over Q(t) of Ibar + T in the chart Z2 (never
     computed: M83's block-order families ran out of 64 GB) and the torsion test (the Jacobian rank at the triple
     corner drops at t0 = 3, so torsion is likely); the local standard bases at the triple corner did not finish here
     (200 s each, unfinished).
   - 65521 among the dropped primes or a (G'3) failure: p is a bad prime of that basis: that would be the concrete
     obstruction of item 3 (K84, "Reopen if"); report it.
3. When nr3wt and Z2 are decided: item 3 is answered; write `result.md` (contents: the per-unit table below; Lemma L,
   Sec. 3 and Sec. 4 of `theorem.md` as the lemmas for the referee; what failed (list "Dead ends"); the costs; "What
   this says about the structure"; Next steps with the three plane probes of M85 REVIEW Open ends 3 and their cost;
   the observation on t0 = 27/5), sync, stop.
4. Not needed any more for item 3: CERTP utP/vtP, RADP (a check of Proposition K if they answer: CERTP "D(3) != 0" is
   a second method for (K1); RADP "1" is consistent, "0" contradicts nothing); the FRECON nr2wt rerun 30483299 (a
   second method for nr2wt).

## News 2026-11-25 12:09 (orchestrator; resumed)

- FRECON nr2wt 30367048: UNFINISHED: reconstruction over Q done (72 primes, 75 elements, 17493 terms, 546 bits,
  failures 0, validated at the three hold-outs, G sha256 bd0c24c2), the Singular verification over Q hit the 80000 s
  limit. Resubmitted as 30483299 (165000 s, 150 GB for Singular, 48 h, preemptable).
- FRECON2 nr3wt 30370912 and Z2 30370917: still running.
- Cancelled with the user's go: CERTP 65519 x2, RADP 65519 x2, RADP rtP. RADP vtP 65521 (30376053) ended OOM at 256G
  (not resubmitted; not needed). CERTP utP, vtP and RADP utP at 65521 keep running as a check of Proposition K.
- Asked of me: is there a lighter route to (T2f) for nr2wt if the Singular check over Q does not finish?
  Working on it: see "Lighter route for nr2wt" below.

## Lighter route for nr2wt (and nr3wt): Proposition V, Corollary V0 (`theorem.md` Sec. 4; 2026-11-25 12:27)

- Idea: M83's bases over Q(t) (verified, `swarm/M83/runs/trecon_<unit>_k<k>.txt`) give p-regularity of S/(I + theta^k)
  at every DOMINATING prime of the special fibre (Lemma G' over the DVR A_(p); no condition at any t0). By Lemma L1
  only the associated primes of the boundary scheme mod p matter; if t - t0 is a nonzerodivisor on Sbar/Jbar_k
  (one ideal quotient with the mod-p family basis), all of them over t0 are dominating: (T2f) at t0 follows.
- **nr2wt, k = 4: (Jbar_4 : (t - 3)) = Jbar_4 on the whole chart, at 65521 and 65519** (`work/vert.py`,
  `runs/vert_nr2wt_65521.txt`, `runs/vert_nr2wt_65519.txt`; msolve degrevlex basis 189 elements, 132 s, 1.35 GB;
  Singular 29 s). So nr2wt is closed at t = 3 mod v (CLAIM) by M83's D = 1 (T1f, cluster 30349426), M83's basis
  over Q(t) (33 elements, G1/G2 verified, no denominator divisible by either prime) and this test. **The FRECON nr2wt
  rerun (30483299) is no longer needed for item 3** (it stays a second method).
- The point Pb (order 4) is not an isolated boundary point (`work/pbloc.py`: the boundary fibre has dimension 1 at Pb
  at every t0 tested), so a constant-length argument does not apply there; Corollary V0 does not need it. BB_1 over
  t0 = 3 is Pb alone (fibre multiplicity 10).
- nr3wt, k = 5: VERT answered: torsion over t0 = 3, supported on the surface W, which contains the axis (RESUME HERE
  item 1); `work/vert2.py` (Lemma V2: is an associated prime of the torsion inside the axis?) is request VERT2; Lemma W
  (theorem.md Sec. 4) gives (V3) off the axis by transfer from a3vwt. Before that: locally unfinished both ways (degrevlex: msolve passed 3.5 GB after 10 min, stopped by me; block
  order: basis in 21 s, Singular's quotient not done in 900 s): cluster request M86/VERT (driver `cluster/job.sh`).

## Answers (the nine of M85 REVIEW Open ends 2)

| answer | job | state | check |
|---|---|---|---|
| FRECON3 utT | 30380457 | HOLDS at 65521 and 65519 | checked 11-25: input 1ac4ce6cdf43872d, exact rows 248c1ead32914174, checkout 7e66195a, 75 primes, dropped [], hold-outs 65521, 65519, 1000003, failures 0, G0 1, G2 0 of 25, G1 1/1, (G'3) clean at both primes, no denominator divisible by either prime |
| FRECON2 a2vwt | 30372107 | HOLDS at both | checked 11-25: same hashes, checkout 1d479b1f, 31 primes, dropped [], failures 0, G0 1, G2 0 of 25, G1 1/1, (G'3) clean at both primes |
| FRECON2 nr3wt | 30370912 | pending | |
| FRECON2 Z2 | 30370917 | pending | |
| FRECON nr2wt | 30367048 | pending | |
| CERTP utP, vtP 65521 | 30458359, 30458358 | pending; **not needed any more** | |
| RADP utP, vtP 65521 | 30376050, 30376053 | pending; **not needed any more** | |

## Item 3 per unit (class t = 3 mod v, p = 65521)

| unit | state | on what |
|---|---|---|
| a3vwt, crt, Bs; Bn void | closed | M85 REVIEW verdicts 3, 5, 6 (ACCEPTED) |
| a2vwt | closed (CLAIM) | (T1f) D = 1 localised (M83); (T2f) FRECON2 30372107 |
| nr2wt | **closed (CLAIM)** | (T1f) D = 1 (M83, cluster 30349426); (T2f) by Corollary V0: no (t - 3)-torsion mod 65521 and 65519 (`runs/vert_nr2wt_*.txt`) + M83's basis over Q(t) (`swarm/M83/runs/trecon_nr2wt_k4.txt`) |
| nr3wt | (T1f) D = 1; (T2f) pending | M86/VERT (Corollary V0) or FRECON2 30370912 |
| Z2 | (T1f) D(3) != 0 (one prime); (T2f) pending | FRECON2 30370917 |
| cut | **closed (CLAIM)** | corner points over 3 outside BB: theta = T (Lemma B; (T2f) FRECON3). The 4 points of BB: Proposition K: (B1) `runs/badpts.txt`, (B2) `runs/sheet_summary.txt`, (K1) `runs/k1c.txt`, (K2) FRECON3, (K3) M85 REVIEW verdict 5; all mod-p steps also at 65519 |
| cvt | **closed (CLAIM)** | the same with 8 points of BB; (K2) M85's vtT basis (M85 REVIEW verdict 2) |

## What was done

- **Lemma L** (`theorem.md` Sec. 1-2; I66): L1: the p-power torsion of M is seen at Ass(M/pM); L2: at a minimal prime
  P of M/pM, l(M_P/pM_P) = e_P + l(M_P[p]) with e_P the characteristic-0 multiplicity; Theorem L: no embedded primes
  + lengths <= multiplicities => p regular; Corollaries R (M85's Lemma R), T (transfer), S (smooth points); examples;
  how to check. General form (any noetherian R, any element pi, any finitely generated module).
- **Corner units at t0 = 3** (`theorem.md` Sec. 3). Lemma B: the set BB where (T1f) fails for theta = T is
  V(J2 : T), J2 = Ibar + (T^2, T U): exact, zero-dimensional (degree 16 for cut, 32 for cvt over the whole line; over
  t0 = 3: 4 and 8 points, R = 0, V = -2/9 resp. Up^2 = -9/2). Lemma D: at a reduced point q of BB, (Jbar : T) =
  c + (T^n) with O/c a DVR; n = infinity iff a sheet of the e-divisor passes through q; then
  Jbar = (Ibar + T) ∩ c. Proposition K: (B1), (B2), (K2), (K3) => (T2f) for theta = T U at q (through Lemma N; no
  reducedness). Lemma M', Corollary M'': (K1) T U in Ibar_q <=> T U in Ibar + (T^2) + T U pZ (rows modulo T^2 only;
  one basis that costs a minute). Lemma S: (B2) from the characteristic polynomials over F_p(t) of the corner chart's
  invariant coordinates on the 20-point boundary family of B_s.
- **Computations** (all at 65521 and 65519; msolve 0.11.0 + Singular 4.4.1 + python-flint; scripts `work/`):
  `badpts.py` -> `runs/badpts.txt` (BB, (B1) holds); `k1c.py` -> `runs/k1c.txt` ((K1) holds in all four cases;
  second form `k1b.py` -> `runs/k1b.txt` for utT at 65521); `sheet2.py` -> `runs/sheet2c_*.txt`, summary
  `runs/sheet_summary.txt` ((B2) holds in all four cases; cross-checks: `runs/sheet_utT_65521.txt` by elimination
  for three of the four functions, and two earlier forms of the script); `alpha.py` -> `runs/alpha.txt` (U is a
  nonzerodivisor modulo Ibar + T at every corner point over 3 except isolated corner points with Q = 0, R != 0,
  which are not bad points: no associated prime of the boundary mod p at a bad point contains T and U);
  `thickn.py` -> `runs/thickn.txt` (sanity check: the local length at the bad points on thickenings grows like
  4 (m - 1)); `fib3.py` (the fibre: the corner locus of utT over 3 is the line {R = 0, V = -2/9} and three points).
- **Beyond item 3 (cut at 65521, the other F_p-rational roots of D)**: t0 = 6 and 19300: (B1) holds
  (`runs/badpts_other.txt`), Lemma S holds (`runs/sheet2b_utT_65521.txt`: one sheet lands at Q^2 = 0 resp. -3752, the
  bad points), (K1) holds (`runs/k1c_other.txt`): cut is closed there too. t0 = 27/5: the fibre of (J2 : T) is a
  double point, (B1) FAILS: Lemma D does not apply as written (D has a double root there; probably the sheet is
  tangent to T = 0, T of order 2 on it). Not pursued.
- Costs per corner unit and prime: J2 basis 35 s / 0.35 GB; K'' basis 60-90 s / 0.4 GB; Lemma S: Singular 1 min for
  the coordinate matrices over F_p(t), python-flint 2-4 min; alpha 5 min. The basis of Ibar + (T^2) (k1b) 6 min,
  1.6 GB. Against CERTP: out of memory at 128 GB after 4-5 h.

## From the orchestrator

- 11-25 08:55: the workstation ran out of memory (another agent's msolve outside `swarm/sw run`); every session was
  resumed. Rule: EVERY computation through `swarm/sw run`; shared memory cap; heavy work to the cluster.
- qslib.msolve's default executable became a master build during the session; my scripts name the 0.11.0 release
  (`lib86.MSOLVE`), which all runs here used.
- M61's referee finished: stratum (u) on g0 = 6 rests on checked runs at both primes (3bf648c8); on g0 = 2h0 the
  stage-9 count of (ii-a)'s jets with nr2 != 0 is 332, not 338 (U31): t = 3 is genuinely special.

## Dead ends / unfinished (none is a result)

- `work/locpi.py` (the chart ideal in the semi-local ring along {t = 3, T = U = R = 0}, mixed order, full rows):
  no answer in 600 s (unfinished). Not needed.
- msolve basis of Ibar + (U) for utT with t a variable: no answer in 12 min, 2.6 GB (unfinished); with T inverted:
  no answer in 100 s; elimination in B_s coordinates with t a variable: no answer in 170 s, 2 GB (unfinished).
  Replaced by Lemma S over F_p(t).
- `work/sheet.py` (minimal polynomials by Singular's eliminate over F_p(t)): 2-40 min per function; Q^2 unfinished
  after 3300 s. Replaced by `work/sheet2.py`. The first form of sheet2.py (matrix of each function from Singular)
  took more than 25 min of CPU for vtT (stopped by me); the final form takes the five coordinate matrices (1 min).
- `work/k1.py` (Lemma M with the full rows): never run; superseded by Corollary M''.

## Mistakes of mine, corrected

- A wait loop used `pgrep -f` on a string of its own command line (ran into its timeout, no harm).
- `badpts.py` printed "reduced" without comparing the degree sum with the multiplicity (wrong line for t0 = 27/5 in
  a first log); fixed, logs regenerated.
- `thickn.py`: `sat(...)[1]` inside `std(...)` took a generator, not the ideal; fixed.
- I printed long factorisations into my context several times; logs are now read through grep/cut only.

## Next steps

See RESUME HERE. After item 3: the list for `result.md` (t0 = 27/5 and the non-rational roots of D for cut, cvt;
crt at the roots of its D with theta = T Z by the same route, chart rtT is already in `sheet2.py`; the plane probes).
