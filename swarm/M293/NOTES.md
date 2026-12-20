STATUS 11:32 | now: the open place (ratio -1, divergent spin, third harmonic, shear) is locally impossible at order 6 on 9 rational slices of g (exact, UNIT ideal from M3 M4 M5 B5 M6 B6); symbolic-g run at order 6 in elimination | since last: slice engine, 9 slices, symbolic engine | next: symbolic result, resonant g, branch 3/2 at g=-1/4, complex g, then L Sec. 5 with H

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

## Running / next
- gelim.py 6 real (symbolic g) -> out/gelim_6_real.txt, out/sym_real_6.json.
- batch.py at resonant g: -1/6 timed out in Singular with all equations (400 s); needs a hand-chosen subset.
