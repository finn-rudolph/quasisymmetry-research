STATUS 14:16 | now: done; result.md final | since last: non-real g reduced exactly (reality: P=g/(2g+1), H=1/4, so only at j2=n/4, codim-4 corner; reality.py), 17 non-real slices UNIT over Q (order 5 suffices at 6); g=-1/6 order 7 over Q no answer in 1500 s (mod 32003 UNIT) | next: cluster results; (a,b) symbolic; over-Q exceptional values

# M293 notes

Started 10:33 EST, deadline 14:33 EST (20 Dec 2026).

## Route chosen (and why)

Not the transfer of (J1)-(J4). With H free each of X151's comparisons turns into an exceptional profile point
(e.g. the order-two comparison of (J1) has the common zero g=-17/134, P=9/4), so the global route needs a case list.
Instead: **the pair relations are three exact differential identities on the lower state**
(X158 theorem.md (2)):

    N in ker (D^2+n^2)(D^2+9n^2),   D N = n A,   n B + p(3nN + DA) - 5n^2 A - D^2 A = 0,

so at any place the formal series must satisfy Q=C=M=0 and these three to ALL orders. At a ratio -1
divergent-spin place the series is determined by (g, P, W, n, X_2, rho_3) and the profiles; from order 4 on there
are four constraints per order (M, N, A, B) and no new unknowns except b1, b1', b3'. So a local contradiction is
to be expected at finite order, and it is found (below).

In the chart: N = b3 E3 + b1 E1 + b1' /E1 + b3' /E3 with E_m = z^-m exp(-m w), w' = (delta/(1-delta))/z,
delta = V - X + 1. A = DN/n, B = -2Jn[(V+2)(b1 E1 - 3 b3 E3) + (V-2)(b1'/E1 - 3 b3'/E3)].

## Done

- probe2.py: X151's scratch rows C430, C420, Q40 are identical polynomials to X158's N, A, B (pole7.build(True)).
- local.py (engine, g rational), elim.py (Groebner in Singular). Slice g=1/3, order 7: after eliminating
  c12, I4, c21, e40, e31, b1, e22, e04, pp2, b1', b3' with unit pivots, 10 equations remain in (n, W, P, X_2, rho_3):
  M3 M4 M5 N5 B5 M6 N6 B6 M7 A7. With the guard H != 0 the ideal is the UNIT ideal (exact, over Q, one engine).
  Consistency of the normalisation: A3 and B3 are multiples of the resonance condition Q3.

- subsets.py (out/subsets_1_3.txt): at g=1/3 the six equations M3 M4 M5 B5 M6 B6 (order 6) already give UNIT.
  Order <= 5 does not. M and N alone, or M alone through 7: no answer in 100 s.
- loc2.py (general slice engine: rational or number-field g, series in z^(1/den), resonances automatic,
  optional free b11, c03) and batch.py. out/batch_generic.txt: g = -3, -2, -1/3, 1/7, 1/2, 2, 5, -5/7, 3/11:
  UNIT each, same six equations (exact). g=-1/2: H = 0 identically (no shear).
- place.py + gelim.py: g symbolic, canonical common denominators in g, intermediates canonical (first version
  without that ran out of 2 GB at order 6). Inverted g-factors through order 6 (exceptional g):
  g, 4g+1, 6g+1, g+1, 13g+1, 2g^2+21g+2, 6g^2+115g+10, 2g^2+61g+5, 7g+1.
- Theorem A with shear, audit by reading: X153 keeps j2 (horizon.py: combo = coeff + 3*ni*j2; fast.md c30 formula
  has -j2/(5n)); X158's check_mixed.py, secondary.py, audit.py, boundary.py never set j2 = 0 (grep). Not rerun.

## Plan of the proof of (K) (what each part needs)

1. Theorem A with shear: transfers by the audit above (weak evidence: reading).
2. Logarithmic places with divergent spin:
   - r=-3/4: X158 (5), unchanged (M278 audit).
   - r=-2/3, -7/16 (first harmonic only): X158's indicial argument uses top faces of Q,C,M: no j2.
   - r=-1, first harmonic only: N_1 = -(2J/5) H n^3 != 0 but a first harmonic starts at order 3 (M278).
   - r=-1 with a third harmonic: LOCALLY IMPOSSIBLE (this lane; slices exact, symbolic g running).
3. Bounded logarithmic poles: r=-1 with third harmonic impossible (N ~ h^(-3/2), but indicial roots at a bounded
   r=-1 pole are 1, 3/2 only: no h^(1/2) in h^2 N). So third harmonic => all log places are bounded r=-3/4.
4. No ordinary pole of k beside bounded log poles, with H: OPEN in this lane so far (X158 L Sec. 5 with the
   table shifted by -H/5, H/3).

## Done since 11:32

- Symbolic g (gelim.py 6 real, 20 min): out/sym_real_6.json. Structure: B5 + (2/5) M3 = factor * L1 with
  L1 linear in W (structure.py). Resultant elimination (biv*.py): W by L1, R by M3, y by M4, A by Phi (a 257-term
  factor of the y-resultant of M4, B6) leaves T, U5, U6 in (P, g) with cores of 1909, 1863, 2968 terms
  (out/biv3.txt, biv4 json). The final univariate gcd (biv5.py) did not finish (killed at the 12:19 pause).
- Workstation Groebner with g a variable: no answer (Singular mod 32003 in 600 s; char 0 in 1200 s; msolve 0.11.0
  480 s). -> cluster: gb_real_p (jobs 33844568, 33844570), unit_msolve (33844572, 33844573), gb_real_q (33844849).
  Small-size tests: gb_job.py --fix g=1/3 UNIT mod 65521 (1 s) and over Q at g=1/3,-3,5/7,-2/9 (10-15 s each)
  (out/gb_test). msolve 0.11.0 SIGSEGV on the fixed-g input (master build not reachable here).
- Exceptional slices (out/batch_exc.txt, out/batch_exc2.txt): g=-1/13, -1/7, -1, -29/16 UNIT; g=-1/6 no answer
  (Singular 400 s); complex-mode slices (b11, c03 free) at g=1/3: no answer in 400 s.
- Fractional branch: g=-1/4 with series in z^(1/2) through z^6 (out/loc2_quarter_den2.txt): UNIT. This covers the
  brief's profile point (P=-5/14, W=-59/56, H=25/112) and the integer branch at g=-1/4.
- Indicial: H enters the rows one order below the leading face, so the first-noninteger test is X151's (H-free); its
  gcd R(R-4)^2(R-2)(R-1)(2R-3)^2(5R-3)(4R^2-8R+7) has the positive rational roots 1,3/2,2,3,4,3/5 only, so at
  any order the only first nonintegers are 3/2 (g=-1/4) and 3/5 (g=-1; X151's 6/5 obstruction uses Q,C,M at order
  6/5, where H cannot enter).
- Bounded r=-3/4 pole (bounded.py, bounded_small.py; third harmonic in N at order 0): M4 = -2 A n^2 (3H+d-1),
  M8 = -(2/3) A^2 n^2 (d-1)(12H+4d-1), A = X_{4/3}. With H != 0 they force A = 0 (exact). Also Z = (16H-4W+2d-1)/4,
  c30 - c12 = 1/16.
- partner34.py (bounded order 2): fast partner pins H=-65/48; linear Y^2=-1/9 pins H=-245/432; Y^2=5/583 pins
  H=-72608895/5438224. Groebner: dim 2 / 1 / 1, not yet a contradiction (out/partner34_2.txt).
- X85 (constant curvature, cubic pair, shear): X85's engine keeps j2 free (cc_jets.py PROFILES), statement "for all
  profile constants"; cubic increments contain no j2 (M278 brief/cubic_shear.txt). Transfers (by reading).

- partner34.py 4 (out/partner34_4.txt): bounded side Q,C,M through h^4 (C0 M0 M3 Q6 M6 M9 M12) + partner.
  Linear Y^2=-1/9: UNIT (21 s). Linear Y^2=5/583: UNIT (53 s). Fast (d=4, H=-65/48): dim 0, not unit.
- Quadratic field 2g^2+21g+2 (order 6): UNIT mod 32003 (2 s); over Q running.
- result.md drafted (PENDING marks to fill).

- 13:35-13:47 (Opus):
  - Fast partner, bounded side through h^5 (C0 M0 M3 Q6 M6 M9 M12 M15) + pc30 pC3 pC4: UNIT over Q, partner34.py
    (232 s, out/partner34_5f.txt) and partner34b.py (1332 s, out/partner34b_5_f.txt); UNIT mod 32003, 65521.
  - 6g^2+115g+10, 2g^2+61g+5: UNIT mod 32003, 65521, 49157; over Q no answer in 900 s (out/batch_quad.txt,
    out/batch_modp.txt). g=-1/6: UNIT mod 65521, 49157 (order 6), mod 32003, 65521 (order 7).
  - Non-real g: cplx.py (loc2 complex mode; slice (g-a)^2+b^2=0; conj S->-S, g->2a-g, P<->Pb; reality at orders 0,1:
    b11=-3S(g-a), c03 from c30 real, P,Pb,W from d,H,b20 real). Every slice: H=1/4 (P=(18g+13)/68 at 1/3+i/2,
    P=(g+10)/13 at -2+i; d=-9a-1/2 at both; out/cplx_diag.txt). Order 6 (M4 M5 B5 M6 N6 B6): UNIT mod 32003, 65521 at
    7 slices (out/cplx_6.txt), over Q at 1/3+i/2 and the others (out/cplx_6_q.txt). Order 5 (M4 M5 B5) suffices at
    1/3+i/2. Ten more slices with Re g at special values (-1/2, 1/2, -1/4, -1/6, -1, 0, -1/7) and 5+7i: UNIT over Q
    and mod 32003 (out/cplx_6_special.txt). Scope: generic (a,b) only; special curves not excluded.
  - 13:48: g=-1/6 at order 7 over Q started (out/batch_m16_q7.txt; mod 32003 UNIT again).
  - 13:50: reality.py (sympy, g = a+ib symbolic, both S = +-i; input out/order1_complex.txt from place.py complex
    mode): b11 = +-3b, c03 = c21 -+ (58ab+4b)/3, P = g/(2g+1), H = 1/4, d = -(18a+1)/2, W, b20 explicit; det of the
    reality system b^2 |2g+1|^2/4 (out/reality.txt). Proof by hand: t = P(2g+1) - g is real by d, 4H = t(2g-1)+1,
    so H real forces t = 0.
  - 13:53: order 5 (M4 M5 B5 only) UNIT over Q at -2+i, 1+2i, 5+7i, -1/6+i/2, i (out/cplx_5.txt) and 1/3+i/2.
  - Corollary: H = j2/n is a global constant, so non-real places need j2 = n/4 exactly (and Re g = -(2d+1)/18).
    For any other shear only real g occurs.
  - Leading face (loc2.py:48): Delta = b02 - b20 = -1/2 - 3g + S b11, so g = (S b11 - Delta - 1/2)/3 is fixed by
    the profiles; g real iff b11 = 0. Non-real: a = -(Delta+1/2)/3, b = +-b11/3, and d = 3 Delta + 1, W, b20 fixed:
    with H = 1/4 a codimension-4 corner of profile space.
  - 14:15: g=-1/6 order 7 over Q: NO ANSWER (1500 s, peak 0.21 GB; out/batch_m16_q7.txt). Not a result.
  - All runs of this lane have ended.

## Running / next (13:32; superseded: all finished, see above)

- out/partner34b_5_f.txt: fast partner, bounded side through h^5 (M15), eliminant to N if dim 0.
- out/batch_modp.txt: quadratic fields mod 65521, 49157; g=-1/6 mod primes at orders 6 and 7.
- out/batch_quad.txt: 2g^2+61g+5 over Q.
- Cluster: gb_real_p (33844568, 33844570), unit_msolve (33844572, 33844573), gb_real_q (33844849). Read the
  RESULT lines; [1] confirms Sec. 2.1 of result.md for all real g off Lambda.

## For a successor (what to do next, in order)

1. Non-real g with (a,b) symbolic (result.md Sec. 2.4, Sec. 7): reality.py proves P = g/(2g+1), H = 1/4,
   d = -9 Re g - 1/2, W explicit (denominator |2g+1|^2), b11 = 3S(gb-g)/2, c03 = c21 -+ (58ab+4b)/3; nonsingular
   for b != 0. Then place.py real=False with g, gb symbolic (inverse symbols also for 2gb+1), substitute, Groebner
   with pivot guards. Slices GB < 1 s. Expect [1] off finitely many curves.
2. Cluster results gb_real_p / gb_real_q / unit_msolve (real g symbolic).
3. Over Q: g=-1/6 (order 7), 6g^2+115g+10, 2g^2+61g+5 (all UNIT mod primes).
4. Rerun X158 Theorem A checks with j2 asserted symbolic.
