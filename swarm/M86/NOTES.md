Last updated 2026-11-25 10:24 by M86 (Claude Fable 5.2)

# M86 notes (memory of the lane; read with MISSION.md)

**Status (2026-11-25 07:41): started. Reading done (rules, M85 result/theorem/REVIEW/NOTES/cluster README, M83 theorem Sec. 0-3 and
9, facts, K84, IDEAS I65-I68). 2 of the 9 cluster answers are in (FRECON3 utT, FRECON2 a2vwt: HOLDS); 7 pending.**

## Plan

1. Cluster-result checks of the answers as they come (input hash, checkout, dropped primes): table in Sec. "Answers".
2. Lemma R with lengths (I66) in general form: `theorem.md`. Then its first test at the corner points over t0 = 3
   for cut and cvt.
3. Decide item 3.

## Answers (the nine that decide item 3; rows `grep -n 'M85/' rounds/R11/JOBS.md`)

| answer | job | state | check |
|---|---|---|---|
| FRECON3 utT | 30380457 | HOLDS at 65521 and 65519 (OUT row 11-24 22:26) | checked 2026-11-25 08:12: input 1ac4ce6cdf43872d, exact rows 248c1ead32914174, checkout 7e66195a, 75 primes, dropped [], hold-outs 65521, 65519, 1000003, failures 0, G0 1, G2 0 of 25, G1 1/1, (G'3) clean at both primes, no denominator divisible by either prime |
| FRECON2 a2vwt | 30372107 | HOLDS at both (OUT row 11-25 07:27) | checked 2026-11-25 08:12: same hashes, checkout 1d479b1f, 31 primes, dropped [], hold-outs as above, failures 0, G0 1, G2 0 of 25, G1 1/1, (G'3) clean at both primes |
| FRECON2 nr3wt | 30370912 or 30370917 | pending | |
| FRECON2 Z2 | 30370912 or 30370917 | pending | |
| FRECON nr2wt | 30367048 | pending | |
| CERTP utP 65521 | 30458359 (380G rerun) | pending | |
| CERTP vtP 65521 | 30458358 (380G rerun) | pending | |
| RADP utP 65521 | 30376050 | pending | |
| RADP vtP 65521 | 30376053 | pending | |

65519 twins: CERTP utP 30458360, vtP 30416216; RADP utP 30376059, vtP 30376063.

## From the orchestrator

- 2026-11-25 08:38: M61's referee finished (`swarm/M61/REVIEW.md`). (1) Stratum (u) on g0 = 6 now rests on checked runs at both
  primes (fact 3bf648c8, new CLAIM entry; M61 REVIEW verdict 7); not part of item 3. (2) On g0 = 2h0 (t = 3 here) the
  stage-9 count of (ii-a)'s jets with nr2 != 0 drops from 338 to 332 (pcross, exact vdim at points, CLAIM;
  `swarm/M61/review/ref_runs.txt` Sec. 3-4; IDEAS U31): another sign that t = 3 is a genuine special value. No new
  cluster answers for M85's requests yet.

- 2026-11-25 09:06: the workstation ran out of memory at 08:55 (an msolve of another agent outside `swarm/sw run`); the session of
  every agent stopped and was resumed. New rule (`rules/COMMON.md`): EVERY computation runs through `swarm/sw run`;
  all agents' runs share one memory cap; keep local runs small, send anything heavier to the cluster. My background run
  `work/sheet.py 65521 utT 3 3300` survived (it ends by 09:37; output `runs/sheet_utT_65521.txt`).
- qslib.msolve changed during the session: its default executable is now a master build with a suite pass; my scripts
  name the 0.11.0 release explicitly (`lib86.MSOLVE = /usr/bin/msolve`), as all runs before the change used it.

## What was done

- 2026-11-25 08:12 Checked the two answers that are in (table above; logs `rounds/R11/cluster_out/M85_FRECON3/`, `M85_FRECON2/`).
- `theorem.md` Sec. 0-2: Lemma L1 (p-torsion of M is seen at Ass(M/pM)), Lemma L2 (length count at a minimal prime:
  l(M_P/pM_P) = e_P + l(M_P[p])), Theorem L (I66: no embedded primes + lengths = characteristic-0 multiplicities gives
  p regular), Corollaries R (M85's Lemma R), T (transfer), S (smooth points), examples, how to check. Unrefereed.
- **The exact bad set of theta = T** (`work/badpts.py`, `runs/badpts.txt`; msolve basis of M83's certificate ideal
  J2 = Ibar + (T^2, U T) with t a variable, then Singular (J2 : T)): (T1f) with theta = T fails at a corner point q
  iff q lies in V(J2 : T), which is zero-dimensional: degree 16 (cut) and 32 (cvt) over the whole line, at both primes.
  Over t0 = 3: 4 points for cut (R = 0, V = -2/9, Q a root of a quartic: Q^2 = -4278 or -20080 at 65521), 8 for cvt
  (R = 0, Up^2 = -9/2, two values of Q^2 each). They lie on the corner curve over t = 3 (in the fibre over 3 the corner
  locus of utT is the line {R = 0, V = -2/9} and three isolated points, `work/fib3.py`). At every other corner point
  over t0 = 3, cut and cvt are closed with theta = T ((T2f) of I + T: FRECON3 utT, M85's vtT). CLAIM (exact mod p,
  two primes, msolve + Singular).
- **The route at the bad points** (`theorem.md` Sec. 3; 2026-11-25 08:49): Lemma B (exact bad set BB = V(J2 : T)), Lemma D (at a
  reduced point q of BB: (Jbar : T) = c + (T^n), O/c a DVR with uniformiser T; n = infinity iff a component of the
  boundary mod p through q is not in T = 0; then Jbar = (Ibar + T) ∩ c), Proposition K ((B1) BB reduced at q, (B2)
  n = infinity, (K2) (T2f) of I + T, (K3) the B_s family p-regular at the generic point of the sheet => (T2f) for
  theta = T U at q; with (K1) T U in Ibar_q => closed at q), Lemma M ((K1) at the bad points is ONE global membership
  T U in Ibar + T U pZ), Lemma S ((B2) from the minimal polynomials over F_p(t) of T^2, V, R, Q^2 on the B_s boundary
  family: integral at t0, and the bad values of Q^2 are roots at t0 that do not occur on the fibre of B_s).
  Neither RADP nor (R1) is needed on this route; CERTP would give (K1) (a second way).
- Lemma M' / Corollary M'' (theorem.md Sec. 3): under (B1), (B2), T U in Ibar_q <=> T U in (Ibar + T^2)_q: (K1) needs
  only the rows modulo T^2, and at the finite set Z of bad points it is the ONE membership T U in
  K'' = Ibar + (T^2) + T U pZ (K'' = J2). A minute per case (`work/k1c.py`). This replaces CERTP.
- Scripts: `work/badpts.py` (BB, (B1)), `work/sheet2.py` (Lemma S by characteristic polynomials: Singular gives the
  multiplication matrices over F_p(t) (5-6 min), python-flint the characteristic polynomials; `work/sheet.py` is the
  same by Singular's eliminate, more than 30 min for V and Q^2), `work/k1c.py` (Corollary M''), `work/k1b.py` (its
  second form: ((Ibar + T^2) : T U) + pZ = (1); 6 min, 1.6 GB), `work/k1.py` (Lemma M with the full rows: not run,
  superseded), `work/thickn.py` (sanity check on thickenings), `work/fib3.py` (the fibre over t0).
- `work/locpi.py` (the chart ideal in the semi-local ring along {t = 3, T = U = R = 0}, mixed order): unfinished
  after 10 min (no answer); not needed if k1.py or CERTP answers.

## State of the computations (update this table; 2026-11-25 09:26)

| step | cut (utT) 65521 | cut 65519 | cvt (vtT) 65521 | cvt 65519 |
|---|---|---|---|---|
| BB over t0 = 3 (`runs/badpts.txt`) | 4 points | 4 | 8 | 8 |
| (B1) (`runs/badpts.txt`) | holds | holds | holds | holds |
| (B2) Lemma S | **holds**: `runs/sheet2_utT_65521.txt` (T^2, V, R, Q^2 integral over t0 = 3; chi_{Q^2}(3) has the roots -4278, -20080, which are not values on the fibre of B_s); w, V, R agree with `runs/sheet_utT_65521.txt` (elimination) | **holds** (`runs/sheet2_utT_65519.txt`: the factor X^2 + 24730 X + 42938 of chi_{Q^2}(3) is the quartic of the bad points in Q^2) | running (`runs/sheet2_vtT_65521.txt`) | running (`runs/sheet2_vtT_65519.txt`) |
| (K1) Corollary M'' (`runs/k1c.txt`) | holds (also in the form of k1b.py: `runs/k1b.txt`) | holds | holds | holds |
| (K2) | FRECON3 utT (checked) | same job | M85 `runs/frecon_vtT_k1.txt` (referee: ACCEPTED, verdict 2) | same |
| (K3) | M85 REVIEW verdict 5 ((G1), (G2) of B_s at both primes; fibre over 3 finite: 18 points) | | | |

Sanity check (evidence only): `runs/thickn.txt`: on the thickenings s^m = 0 the local length of
O/((Jbar + s^m) : T) at the four bad points of cut is 4 (m - 1) for m = 1..7: linear growth, as a sheet through each
point gives (n >= 6).

Running at 2026-11-25 10:24 (all through `swarm/sw run`, in the background, each a single Singular process under 1 GB):
`sheet2.py 65521 vtT 3` and `sheet2.py 65519 vtT 3` (the multiplication matrices of the five functions of v~ take
more than 20 min each); `sheet2.py 65521 utT 3,6,27/5,19300` (-> `runs/sheet2b_utT_65521.txt`: the restructured script,
several t0, matrices cached in scratch); `alpha.py` for vtT 65521, utT 65519, vtT 65519 (-> `runs/alpha.txt`).
The machine seems to have been suspended between 09:40 and 10:24 (process ages jumped by 45 min).

`runs/alpha.txt` (utT, 65521): U is a nonzerodivisor on Sbar_q/(Ibar + T)_q at every corner point over t0 = 3 except
the isolated corner point (Q, R, V) = (0, 5, 14554), which is not a bad point. So at the bad points no associated
prime of the boundary scheme mod p contains both T and U (the (L1)-type information; not needed for Proposition K).

What remains for item 3 after these: the three cluster answers FRECON nr2wt, FRECON2 nr3wt, Z2 (`cluster/README.md`).
Then `result.md`.

## Dead ends / unfinished

- locpi.py utT 65521 with the full rows: no answer in 600 s (unfinished).
- msolve degrevlex basis of Ibar + (U) for utT with t a variable (to saturate by T): no answer in 12 min, 2.6 GB
  (unfinished); with T inverted (z T - 1, rows at U = 0): no answer in 100 s (unfinished). Replaced by Lemma S in the
  chart B_s, where the family is small.

## Next steps

Items 1-3 of the plan.
