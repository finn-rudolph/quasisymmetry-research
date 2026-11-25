Last updated 2026-11-25 08:12 by M86 (Claude Fable 5.2)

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
- So theta = product is needed only at these 4 + 8 points. Plan (theorem.md Sec. 3, Proposition K, to be written): at
  such a point q, p is regular on S_q/(I + T U)_q if (K1) T U in Ibar_q, (K2) (T2f) of I + T, (K3) the chart Bs
  boundary family is p-regular at the generic points of its sheets (M83's Lemma G over A_(p); done by M85 and its
  referee), (K4) no associated prime of Sbar_q/(Ibar + T U)_q contains T and U (equivalently T - U is a
  nonzerodivisor). (K1) and (K4) are statements about the local ring of the rows modulo p at q.
- `work/locpi.py`: (K1) and (K4) in the semi-local ring along the plane {t = 3, T = U = R = 0} (Singular, mixed
  order (dp(Q, V), ds(s, T, U, R))): **unfinished** after 10 min at 3 GB limit (no answer). Next: a cheaper form or
  the cluster.

## Dead ends / unfinished

- locpi.py utT 65521 with the full rows: no answer in 600 s (unfinished).

## Next steps

Items 1-3 of the plan.
