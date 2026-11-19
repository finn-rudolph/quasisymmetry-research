Last updated 2026-11-19 04:51 by M49 (Claude Fable 5.2)

# M49 result: the degree D of the dual space at O* is small (16 to 29); cluster request OCERT; (c) rechecked on two lines

Brief: `MISSION.md`. Log and commands: `NOTES.md`. Evidence words as in `rules/COMMON.md`. Nothing here is refereed.
All three steps of the brief were done in 40 min. (O) itself is still a CLAIM: the 3-parameter certificate is
requested from the cluster (`cluster/README.md`, OCERT), not computed here.

## Outcome

- **D.** The degree in p of the kernel basis depends on the column order of the row reduction. In M46's column order
  ('lex') the 38 kernel vectors of M_7 (120 columns) have 130 non-zero entries, numerators of degree <= 16 and
  denominators g0^a (16 h0 + g0)^b with a <= 10, b <= 2: **D = 16 on both lines**. In the ascending-degree order
  ('Ds') it is 29 for numerators, 22 for denominators (38 after clearing each vector), again on both lines.
- **Decision.** D <= 30: cluster request **OCERT** posted (`swarm/sw ask`), with generator scripts tested end to
  end at small scale. The request uses the 5-variable form of the same basis (degree <= 29), which makes the exact
  check a polynomial identity in the 19 chart polynomials themselves, without the reduced power series.
- **(c).** G_sym restricted to the referee line p0 + t (2,3,5), and to a second line p0 + t (-6,2,9), equals the
  line elimination of the M42 referee's `core_line` identically in t. **Agreement, no difference.** It is a second
  run of the same exporter and elimination code, not an independently written engine.

## Results

| # | Statement | Evidence | File |
|---|---|---|---|
| 1 | Engine check: the 19 shifted chart polynomials at O*(p0) (degree <= 7) and the 17 reduced rows of `m49lib.Engine` equal those of M46's `locmult.shifted` / `reduce3.reduced` mod 2^31-1; rank M_7 = 82, Hilbert function 1,3,5,7,7,6,6,3. | exact comparison of two codes at one point, mod p | `test_engine.py` |
| 2 | Lines L1 = p0 + t (2,3,5), L2 = p0 + t (-6,2,9) (direction from random.seed(49)), t = 1..400, P = 2^31-1: rank 82 and the same pivot pattern at all 799 points (three column orders). The only failing point is t = 1 on L2, where g0 = 0 and O*(p) leaves the chart. | CLAIM (mod p, sample points) | `sample.py`; NOTES 04:26 |
| 3 | D for the 3-variable basis (table below): every entry reconstructed as a rational function of t from 380 points and confirmed at 20 held-out points; per-entry degrees identical on L1 and L2 for 'lex' (130 entries) and 'Ds' (154). | CLAIM (mod p; two lines) | `recon.py`, `runs/recon_L{1,2}_{lex,Ds}.json` |
| 4 | 5-variable basis K5 (38 functionals Lam_s = lam_s o rho on the 792 monomials of degree <= 7 in (sig, y1..y4); lex order): 2429 non-zero entries, numerators of degree <= 29, denominators g0^a (16h0+g0)^b, a, b <= 10; per-entry degrees identical on L1 (320 points) and L2 (84 points). No factor of the pivot minor (h0, s0, 96h0 - 11g0) occurs. Partial degrees of the numerators <= 14 (h0), 27 (g0), 11 (s0); N(-p) = (-1)^deg N(p) (M41's sign symmetry; 3 random points). | CLAIM (mod p; lines, axis-parallel lines through (3,5,7)) | `m49lib.k5_at`, `meta.py`, `parity.py`, `runs/k5lex_meta.json`, `runs/recon_*K5lex.json` |
| 5 | Certificate conditions (n) Lam_s(s') = delta, (a) closedness under the five variables, (b) Lam_s(Phi_j) = 0 hold mod p at every point where they were tested: p0, (3,5,7), and 3 points of each of 21 point files (8 x 100 random points of F_P^3, 12 x 44 points of L1, one test file). | CLAIM (mod p) | `k5test.py`, `gen_points.py` |
| 6 | **On the line L1 the certificate is exact:** K5 restricted to L1, reconstructed over Q(t) from 12 primes (22028 rational coefficients, <= 235 bits), satisfies (n), (b) (722 identities) and (a) (6307 identities) as polynomial identities in t (python-flint, fmpq_mpoly); a changed coefficient is detected. So dim D_7(I(p)) >= 38 at every point of L1 with g0 (16h0+g0) != 0. | exact (one engine, unrefereed) | `interp_crt.py`, `verify_exact.py`, `runs/cert_line_2_3_5.json`, `runs/verify_line_2_3_5.txt` |
| 7 | **L(O*(p0)) = 17 over Q.** From row 6 at t = 0: the certificate contains 1, 4, 9, 16, 23, 29, 35, 38 independent functionals supported in degree <= e (e = 0..7; exact ranks over Q). With the mod-p upper bounds u_e (the same numbers; M46, its referee, row 1), H_I(d) = 1,3,5,7,7,6,6,3 for d <= 7 exactly; Macaulay's bound gives H_I(d) <= 3 and H_c gives >= 3 for d >= 7. This removes Error 1 of `swarm/M46/REVIEW.md` (L0 = 17 was only mod p). | exact lower bounds + rigorous upper bounds (unrefereed) | `runs/verify_line_2_3_5.txt` (line "at p0") |
| 8 | Test of the 3-parameter path: the 1453 entries of K5 with numerator degree <= 8, interpolated on 92 + 69 monomials from 100 random points mod each of 8 primes (19575 coefficients, <= 164 bits, confirmed at the 8th prime); 11 complete functionals pass (n), (b) (209 identities), (a) (86 identities; 2 (variable, functional) pairs need other functionals and were skipped) over Q(h0, g0, s0). A test of the scripts, not a result to build on. | exact (partial) | `runs/cert_mini8.json`, `runs/verify_mini8.txt` |
| 9 | (c): CORE10's G_sym (file read directly) on L1 and on L2 against `core_line.py` (M42 referee's script, rerun here: 124 s and 116 s): the same 18 eliminated variables in the same order and stages; 18/18 pivots (monomials c h0^a g0^b s0^c on the line) equal the line pivots up to rational constants; 5/5 stage-9 and 19/19 stage-10 polynomials proportional, ratios +-2^k (2827 coefficient polynomials in t, 29927 rational coefficients per line). | exact; same exporter (M31 qexp) and same elimination code as CORE10 | `ccheck.py`, `runs/ccheck_2_3_5.txt`, `runs/ccheck_m6_2_9.txt` |

## Step 1: D on both lines (identical numbers on L1 and L2 for 'lex' and 'Ds')

3-variable kernel basis of M_7 (reduced system, free variables sig, y2, y4; pivot rows 0, 2 as in M46). Entry
C[m, s](p): the row of the pivot monomial m is m + sum_s C[m, s] s.

| column order | non-zero entries (of 82 x 38) | max deg numerator | max deg denominator | common denominator | degree of the cleared vectors |
|---|---|---|---|---|---|
| 'lex' (M46 `dualmult.monos`: negative lex, sig > y2 > y4) | 130 | 16 | 10 | g0^10 (16h0+g0)^2 | <= 16 |
| 'Ds' (ascending degree; basis adapted to D_0 < ... < D_7) | 154 | 29 | 22 | g0^6 s0^5 (16h0+g0)^9 (48s0-g0-16h0)^5 q7, deg q7 = 7 | <= 38 |
| 'dp' (descending degree; L1 only) | 327 | 23 | 34 | degree 36 | <= 34 |

Other lex-type orders (L1 only, 150 points, `runs/L1_perm_orders.txt`; numerator / denominator degrees): 11 / 20,
17 / 6, 22 / 7, 16 / 10 (twice, 128 entries, common denominator of degree 10), the rest larger: no order gives less
than about 16. 'lex' by degree e of the free monomial s: max numerator degree 0, 0, 5, 8, 8, 10,
13, 16 for e = 0..7; 'Ds': 0, 0, 0, 6, 11, 20, 26, 29.
Pivot pattern: constant at all sampled points. A basis entry has a pole only on g0 = 0 and 16h0 + g0 = 0 ('lex'),
i.e. on L1 at t = 2/3, -2/5 and on L2 at t = 1, 7/47. A drop of the rank of M_7 at isolated points of the lines
(a jump of L) would not show in the denominators and was not searched for.
5-variable basis (lex), by degree e of s, L1 = L2: max numerator degree 0, 3, 8, 14, 20, 23, 26, 29; common
denominator g0^10 (16h0+g0)^10.

## Step 2: decision

D <= 30, so the request was written and posted: **OCERT** in `cluster/README.md` (driver `cluster/ocert.py`):
24 one-core tasks of about 15 min (K5 at 1700 random points per prime), then `interp_crt.py` (interpolation on
1529 + 1617 monomials, CRT, rational reconstruction), then `verify_exact.py`; about 5-10 core-hours in all.
Expected output: `RESULT: CERTIFICATE VERIFIED: dim D_7(I(p)) >= 38 over Q(h0, g0, s0)`. That would make (O) exact
for every p with g0 (16h0+g0) != 0 at which the boundary germ is the triple point, not only for generic p.
Why the exact check is cheap: (n), (a), (b) involve only the certificate and the 19 polynomials Phi_j(p; x)
(polynomial in p and 1/g0); the reduced series, whose denominators are powers of the degree-14 pivot minor, never
appear. The argument that (n), (a), (b) imply dim D_7 >= 38 is in the doc string of `verify_exact.py`.

## What failed or was not done

- A local launch of the full point generation (three detached jobs, 1700 points each) was denied by the permission
  system and was not retried in any form; the 3-parameter certificate is therefore not computed here. The local runs
  are the line certificate (row 6) and the degree-<= 8 test (row 8).
- The full-size run of `interp_crt.py` and `verify_exact.py` is untested: certificate size (estimated 50-200 MB) and
  the time of the exact check (estimated under 1 h) are estimates; the number of primes is not known (12, 18 or 24).
- (c): no independently written engine was used (the brief asked for the comparison with `core_line`). An
  independent check would need a second exporter and a second elimination; not done.
- Not done: rank drops of M_7 at special points of the lines; other local coordinates or bases that might lower
  the degree of K5 below 29.

## Open ends

1. OCERT (pending). If it verifies, (O) is exact and what remains for generic validity of (AX)(i) is a referee's
   reading of `verify_exact.py` and the single-engine (c).
2. Row 7 should go to the referee of M46's Error 1.
3. The certificate is valid off g0 (16h0+g0) = 0 only; the planes 16h0 + g0 = 0 and g0 = 0 are where this basis
   (not necessarily the length) degenerates.

Pending cluster requests: M49/OCERT.

## Draft KNOWLEDGE entry (for the referee)

- Lesson: a truncated dual space at a point depending on parameters has a basis of low degree only for a good
  column order of the row reduction: here 16 (negative lex) against 29 / 22 (degree order) and 34 (descending).
  Measure on two lines by Cauchy interpolation before planning; check partial degrees and symmetries, they cut the
  interpolation support (here 4960 -> 1617 monomials). Verify in the unreduced variables: functionals composed with
  the pivot series satisfy closedness and Lam(Phi_j) = 0 as identities in the original polynomials, and their
  denominators (g0, 16h0+g0) are smaller than the pivot minor of the reduction.
- Scope: (AX)(i) stage 10, O*(p), chart nr2 = 1; lines through p0 and random points mod p; exact on one line.
- Evidence: CLAIM (degrees), exact on the line p0 + t (2,3,5). Source: `swarm/M49/result.md`.

## STATUS suggestion (row (AX)(i), after the sentence on (O))

Append: `M49: the dual space at O*(p) has a kernel basis of degree <= 29 with denominators g0^a (16h0+g0)^b (two
lines, mod p); exact on the line p0 + t (2,3,5), which gives L(O*(p0)) = 17 over Q; the 3-parameter certificate is
cluster request M49/OCERT. (c): G_sym agrees with the line elimination on two lines (same code, second run)
(swarm/M49/result.md)`.
