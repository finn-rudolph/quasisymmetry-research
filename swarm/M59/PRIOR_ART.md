Last updated 2026-11-19 16:27 by the prior-art checker of M59 (Claude Opus 5.5)

# M59 prior-art check: (AX0_2)(i) at stage 10, exact over Q for all (h, s) with h s != 0

All numbers are my own measurements (cores 16-19, every run under 8 min and 2 GB; scripts in the session scratchpad
`prior_M59/`, not in git). The engine was M53's `ax0/ax0_q.py` (output redirected) and M57's `biv_cert.py`, adapted to
this plane. "mod p" means 2147483647, and the closure test was repeated at 2147483629 with identical numbers.

## What (AX0_2)(i) is

- M34 `theorem.md` Sec. 5: real stage-10 jets with second jet (0, h, 1, h, 2s - h), g_1 = 0, g_2 != 0. Part (i) says
  s = 0. Theorem A0^(2) assumes h(x0) != 0, so it needs exactly (i) at stage 10 for h s != 0 (and for real (h, s) only).
- The parameters are exactly (h, s). g_2 is a guarded unknown (row T2 gM - 1), not a parameter. M34's driver already
  pivots on monomials (guards h and s only), so no K59 promotion is needed. gM is affine in k4v4, but with the
  non-monomial coefficient h^3 (h (3h + s) + 2 k3v3).
- Mod p: cluster AX0M2i, msolve with h and s as variables, `[1]` at 65521 and 32003 (12 min, 7.4 GB, 32 cores;
  `rounds/R1-R7/JOBS.md`). Nothing exact is known except M53's part (ii).

## Closest earlier attempts

- **M53 Theorem 2** (ACCEPTED): (ii), s = 0, by a chain of six one-parameter certificates. The same exporter path.
- **M53 PRIOR_ART**: "the method cannot close two parameters". That was before M57.
- **M57** (ACCEPTED): two parameters, three bivariate certificates and Lemma C (K67). M59's plan is the same method.
- **M48** (AX0)(i): the same structure for a simple zero, but with three parameters. Nobody has attempted (AX0_2)(i)
  over Q.

## Measured

- **Export over Q[h, s].** `ax0_q.py --stage 10 --M 2 --h sym --s sym --elim 1 --prime 0` takes 113 s and gives 45
  equations in k3v1, k3v3, k4v2, k4v4, k5v1, k6v2 (the six coordinates of M53's chain), plus gM. Degrees: h <= 23,
  s <= 14, 31,681 terms; guards h, s.
- **No smaller core.** At a random point the 16 equations in (k3v1, k3v3, k4v4) plus the guard cut out a hypersurface
  (Singular dim 3), while the full system is `[1]` in under 1 s.
- **Support.** One Singular lift gives 620 unknowns and a square system of 422 (M57: 295 / 210).
- **Certificate size per column order.** D is h^8-10 s^4-5 times D'.

| order | D: total, (deg_h, deg_s) | unknowns | numerator coefficients | bits at small points | s per prime |
|---|---|---|---|---|---|
| degasc_rev | 252, (248, 141) | 157 | 1,561,254 (measured) | 941-1214 | 176 |
| degasc_r1 | 247, (242, 140) | 165 | about 1.6e6 (est.) | 928-1224 | 157 (D only) |
| degasc_r3 | 276, (270, 152) | 179 | about 2.1e6 (est.) | 965-1293 | 173 (D only) |
| rev / degdesc | 458 / 502, (453 / 493, 252 / 297) | 348 / 351 | about 1.2e7 / 1.4e7 (est.) | 1475-1937 (rev) | 380 / 452 (D only) |

  The estimates scale the measured count by unknowns x terms of D. Heights are about twice M57's, so plan on
  100-120 primes and about 5-6 core-h per degasc order (M57 needed about 1 core-h per order).
- **Line probe (K65).** On a generic line, deg D is 247-312 for the degasc family and 458-609 for nat, rev, degdesc,
  rand.
- **Shared curve.** All eleven degree-ascending orders probed share
  C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s), and some pairs share more. This is seen in their gcds on a
  line, and checked bivariately for degasc_rev, degasc_r1 and degasc_r3. rev and degdesc are prime to degasc_rev
  (bivariately for rev), but they are 7-9x larger. rand1 and rand2 share a line with the family. After stripping C7,
  D''(degasc_rev) factors as 223 + 4 + 3 + 3, D''(degasc_r1) is irreducible of degree 225, and D''(degasc_r3) factors
  as 250 + 2.
- **Closure mod p.** Write A, B, C for D'' of degasc_rev, degasc_r1, degasc_r3.
  - Res_h(A, B) has degree 40,407 (Bezout 52,425) and ord_s 1755. So two orders leave 38,652 common roots with s != 0
    (with multiplicity).
  - gcd(Res_h(A, B), Res_h(A, C)) = s^1755 at both primes. Off C7 the three orders have no common zero with s != 0.
- **Shared boundary points of the pair (A, B).**
  - the origin;
  - 24 points with s = 0, h != 0, 26 with multiplicity (over F_p: 4 rational, 3 conjugate pairs, one pair with
    multiplicity 2, two sextic orbits);
  - 8 points with h = 0, s != 0, which C avoids (the gcd step handles them);
  - [0:1:0], where the top forms share only h^96 / h^100.
  A and B have constant h-leading coefficients. C does not (deg_h 250 < 252), so C enters only through the gcd step.
- **C7 by one-parameter certificates (K65).**
  - On h = 4t, s = 3t and on h = 3t, s = -4t, the orders degasc_rev (18k / 12k coefficients) and rev (64k) give a gcd
    that is a power of t.
  - On the quintic, parametrised by h = t, s = -32t^3(t^2+1)/(3(16t^2+1)) (all of its affine points), deg D is 984 /
    1378. The gcd is t^18 (t^2+1)^3 (16t^2+1)^9 (4t^2+1). Here t^2+1 means s = 0, and 16t^2+1 has no affine point.
    4t^2+1 gives (h, s) = (+-i/2, -+i/3), which are not real; the system is `[1]` there mod 32009.
- **Controls.**
  - K64: the stage-9 export has 24 equations in 5 unknowns. On a line, the stage-9 D's of different families share a
    factor of degree 200 (the stage-9 exceptional curve), and the stage-10 D's of all four orders are prime to it.
  - K57: M34's `ax0_adapted.py --L 10 --M 2 --s0 ... --sguard 1` exists for a second-engine slice.

## What is new

The two-parameter method of M57 applied to (AX0_2)(i). Three things go beyond M57: a family-wide shared curve C7,
closed by three one-parameter certificates; boundary points on both axes; and heights about twice as large.

## Expected failure mode

- The likeliest stop is Lemma C at the shared points: exact lower bounds at the origin plus 24 points on s = 0 must
  sum to 1755, and the bound at [0:1:0] must reach 12,018. M57 had 2409 + 16 and 4368. M57's tangent-cone pitfall
  (K67) applies again.
- Second: the cost and the checkers. Three certificates of 1.6-2.1e6 coefficients of about 1100 bits each.
  - About 17 core-h in all.
  - Each worker holds about 0.6-0.9 GB of arrays (estimate), so at most 3 workers fit in the 3 GB budget.
  - The exact checkers must work one x-monomial at a time (rows have up to 2600 terms).
- Not likely to fail: reconstruction; the degrees agree at two primes.

## Cheapest decisive first test (about 1 h)

1. The Q export, and its comparison with M34's mod-p path at two primes (5 min).
2. degasc_rev at 40-50 primes with 3 workers (about 50 min). Then CRT, and the bit sizes of the coefficients that
   already reconstruct. If they stay under about 1300 bits, the other orders and the C7 curves follow locally.

## Recommendation

**Launch, with the changes below.** Run it locally, with no cluster job; the coprime orders (rev, degdesc) are
cluster-sized and not needed.

## Corrections to the brief

1. Step 1: there is no core reduction to look for. Use M34's driver output as is (45 equations, 6 unknowns, guards h
   and s), and drop "monomial pivots / small core".
2. Step 2 is done; take the numbers above. The orders are degasc_rev, degasc_r1 and degasc_r3. Avoid rev, degdesc,
   nat and rand. The pair (degasc_rev, degasc_r1) carries Lemma C, because both have constant h-leading coefficients.
3. Add a step: strip C7 exactly (check that it divides each D over Q). Close C7 by three one-parameter statements
   (two lines and the rational quintic), and the points 4t^2 + 1 = 0 by a third order or a point certificate over
   Q(i). Alternatively, state the result for real (h, s), which is all Theorem A0^(2) needs.
4. Lemma C has more boundary than M57: points on s = 0 (24 with h != 0) and on h = 0 (8, removed by the third order).
5. Budget: 100-120 primes, about 17 core-h, at most 3 workers. Change the 5e6 / 50 core-h stop rule to "per order"
   (the degasc orders are below it).
6. Add stop rules: C7 does not divide a D over Q; the triple gcd is not a power of s at the lane's own second prime;
   a checker exceeds 3 GB even when chunked by x-monomial.
