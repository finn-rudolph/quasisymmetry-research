Last updated 2026-11-19 08:19 by the prior-art checker of M53 (Claude Opus 5.5)

# M53 prior-art check: X37's chart B of (AX)(ii-a) exact over Q(h0, g0)

All measurements are mine. They ran on cores 18-19, each under 10 min and 1.2 GB, from scratch scripts (not in git).
The system is X37 `generate.py --line plane --form imag_h` at stage 10, over Q. It builds in 1 s from M31
`runs/iia_L10.json`.

## Closest earlier attempts

- **X37** (`second_chart_proof.md`, `REVIEW.md`). Chart B is 21 rows in (h0, g0, a6v, B = s1v, s2v, s5v, nr3), plus the
  guard h g (16h + g) B tt - 1.
  - Size: at most 2522 terms per row, degree 26 (h-degree <= 25, g-degree <= 20).
  - a6v occurs in one row, s5v linearly in 7. The nonlinear core is (B, s2v, nr3), of degree <= 5.
  - Mod p it is `[1]` with h0, g0 as **ring variables** (155 s, 1.15 GB, two primes). So mod p a polynomial
    certificate with no exceptional locus exists.
  - Over Q only h0 = 0 is done: a Singular `lift` in Q[g0, s1v, nr3, tt], 44 s, 478 terms, g0-degree <= 7, 16,000-bit
    coefficients. It is cheap because stage 9 already decides on h0 = 0 (M40: E_q is empty there).
  - Over Q, Singular timed out at 100 s on the plane and on g0 = 6. Mod p, Singular `slimgb` on the plane gave nothing in
    14 min (referee).
- **M40.** The stage-9 chart-B locus E_q is a curve of degree 336 in h0 and 249 in g0. Any elimination down to (h0, g0)
  meets polynomials of that size.
- **M31 Theorem 1** ((ii-b), stage 9). This is the project's only two-parameter emptiness proof over Q.
  - It worked because the monomial-pivot eliminations made the fibre linear in (a2, nr3). Three polynomials in (h0, g0)
    alone remained, of bidegree <= (20, 12). A lift in two variables (7.9 MB) and a conic chart finished it.
  - Chart B has no such linear structure (E_q), so the template does not transfer.
  - M31 LD, one parameter, 5 polynomials: lifts over Q(h0) took hours on the cluster, and two of the four variable orders
    gave nothing in 11.5 h.
- **CRT of lifts** (K23; X29 `crt_diagnostic.md`). CRT failed because Singular's lifts are not canonical: with a fixed
  support the kernel dimension is >= 692. Heights were not the cause.
- **The canonical pattern** is M43 `cert_slice.py` (fixed support at one point) plus M49 OCERT (a canonical object
  interpolated in 3 parameters: 57k coefficients of <= 184 bits, degree <= 29).
- **Other certificate forms.** Minors (K51) do not apply: only s5v and a6v are affine. OCERT bounds a local length; it
  does not certify emptiness.

## What is new

An emptiness certificate over Q, in two parameters, for a fibre that is truly nonlinear. Nothing of the kind exists
in the project.

## Measurements

| Object | Result |
|---|---|
| Point (3, -7) mod 32003, Singular `lift` | 295 terms in 11 of 22 cofactors, degree <= 6, 3 ms |
| Same support, canonical solution: pivot columns of the RREF in Singular's order, free unknowns 0 | 214 x 295, rank 210, 69 nonzero coefficients. Over Q at 4 rational points: 0.5 s each, 620-1190 bits, identity checked exactly |
| Generic line (3, -7) + t (2, 5) mod 2^31 - 1, 1400 points, rational reconstruction | numerators deg <= 229; common denominator deg 237 = h^4 g^10 x non-guard factors of degrees 183, 31, 4, 2, 1, 1, 1 |
| Lines g0 = -7 and h0 = 3 | degree 228/227 in h0 and 170/177 in g0; non-guard denominator factors on both |
| Three other pivot orders | worse: 137-200 nonzero, degree 301-366 |
| gcd of the denominators of two orders on the generic line | h^4 g^8, a guard power, so a line closes off the guards (K23 (d)) |
| `lift` over F_p(t) on the line | 333 terms, 378 s |
| Polynomial certificate on the line (t a ring variable) | `std` = [1] in 16 s; `lift` not done in 600 s at 1.2 GB |

Estimate for the plane (natural order):
- Size: 69 numerators, each with about 26,600 monomials (a <= 228, b <= 177, a + b <= 237). That is about 1.8e6
  rational coefficients, of several hundred to about 1000 bits each.
- Work: about 1.1e5 fibre solves per prime and 20-40 primes, so 30-60 core-hours (about 30 times OCERT).
- This is above the brief's 1e6 stop line.

## Expected failure mode

The exceptional locus, more than the size.
- Every fixed-support certificate over Q(h0, g0) has a denominator D whose non-guard part is a curve of degree about
  220. The curve is an artefact of the pivot order and changes with it.
- Treating D = 0 with a second certificate leaves the finite set {D1 = D2 = 0}: up to about 7e4 points over Q-bar.
- Closing that set needs either a Nullstellensatz certificate for three plane curves of degree 240-360, or the
  polynomial certificate in (h0, g0) with D a guard power. That one is larger, and Singular could not produce it mod p
  even on one line.
- Realistic outcome in two parameters: "exact off an explicit finite set", at cluster cost. On lines the method closes.

## Cheapest decisive first test

The plane test is done (above). For a re-scoped lane, in under 1 h: the line g0 = 6 of chart B.
1. Take the fixed support from a lift mod p at one point; fix the pivot columns at a random point, in two orders.
2. Evaluate at 1400 points per prime, then CRT and rational reconstruction (M49 `interp_crt.py`).
3. Verify the identity exactly with flint, plus a Singular checker and fault injection.
4. Check that the gcd of the two denominators is a guard power.
Predicted size: about 3e4 coefficients per certificate.

## Recommendation

**Do not launch as briefed.**
- Step 1 is answered, and it lands above the stop line.
- The proposed method cannot close D = 0 in two parameters.

**Launch with changes:** a one-parameter pilot that ends in a complete statement over Q, plus the reusable tool
(`cert_line.py`).
1. Calibrate on chart B along g0 = 6.
2. Then lift a one-parameter statement that STATUS lists as mod p only, for all values of the parameter: (AX0)(ii)
   with h symbolic at stage 10, (AX0_2), or (ii-b) on 16 h0 + g0 = 0 if LD (29623469) fails. Measure each first: M34's
   (ii) slice lift did not finish in 15 min.

Two-parameter exactness of chart B needs a structural idea first (K18), not a larger certificate run.

## Corrections to the brief

1. Exceptional locus. "D(h0, g0) x ... = sum b_i F_i, D = 0 separately": no fixed-support certificate has D equal to a
   product of guards (4 pivot orders measured). D = 0 is a curve of degree about 220, and treating it leaves about
   1e4-1e5 points.
2. Mod-p result. The mod-p `[1]` on the plane treats h0, g0 as ring variables. A polynomial certificate exists mod p;
   only its size is in question.
3. CRT. Never CRT raw `lift` outputs (X29). Fix the support and the pivot columns once.
4. Wrong pointers. Minors (K51), OCERT as a certificate form (K56), and M31 Theorem 1 are not templates here. OCERT's
   pipeline is.
5. Stop rules. The 1e6 stop rule is already met (about 1.8e6 predicted). Add two more: stop if the reconstructed
   degrees stay near N/2, and stop if the gcd of two pivot orders is not a guard power.
6. Pitfall: Singular hangs at start-up under `ulimit -v 2000000` but runs under 4 GB. Cap memory by polling RSS.
