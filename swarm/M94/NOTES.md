Last updated 2026-11-26 09:16 by M94 (Claude Fable 5.2)

# M94 notes (exploration lane: the edge g -> 0 of E_T(R))

Status: main structure found (the SB chain; class 1 = (AX0) stage-9 jets), numerical on six arcs; classification of
all 70 half-arcs running (`classify.py` -> `classify_70.txt`). Stage-10 rows on the jet side: not yet done.

## Done (evidence level, file)

1. **Which coordinates escape** (numerical, float64, six arcs; `jetorders.py`, output in this file's history only so
   far, rerun for the record). In M40's stage-9 model (28 non-free even coordinates):
   - class "pole 2" (75293-, 63876-, 38791+): e6_2 ~ 1/g, e7_2 ~ 1/g, e8_4 ~ 1/g, e7_1 ~ 1/g^2, e8_3 ~ 1/g^2; all
     others bounded (slopes |.| < 0.05), in particular all of levels 3-5;
   - class "pole 1" (61748+, 29225+, 52560-): only e7_1 ~ 1/g and e8_3 ~ 1/g; e6_2 bounded.
   All escaping coordinates are stream-function coordinates s(psi) (pure u); chi's coordinates stay bounded.
2. **The SB chain** (exact at random rational points of M56's Q-model; `sbchain.py`; and by reading the Q-model,
   `scratch/look_inv.py`). The 28 even conditions are affine in the levels >= 6: F = F_0(y_lo) + A(y_lo; h,g,s) y_hi.
   - e5_1, e6_2, e7_1 (levels 5, 6, 7) enter the conditions of stage 7, 8, 9 only in the z-free row x^(n-3) y and in
     the row x^(n-3) z, there with coefficient exactly 12 g, 20 g, 30 g (= n(n-1) g for a_n, n = 4, 5, 6: these are
     the jets of u_y along the symmetry line, M63's SB directions s(x^n), M64's ni_n).
   - At g = 0, for every y_lo: rank A drops from 14 to 13; the new kernel vector is e7_1 + (73/6-type multiple of)
     e8_3 (SB_7 with its level-8 compensation); and e6_2 has a compensation by level-7/8 coordinates such that
     A_0 SB_6^c = kappa_6 e_(row x^4 z of stage 9).
   So with y_lo bounded the smallest singular value of A is of order g^2 and the pole order of the jet is <= 2.
3. **Class 1 = (AX0) stage-9 jets** (numerical, float64, 3 + 3 arcs; `ax0test.py`). At g = 0 the model's zeros are
   the (AX0) stage-9 jets (e7_1 free). Newton on F(y, s; h, g = 0) = 0 from the arc points: on the three pole-1 arcs
   it converges to a zero at distance proportional to |g| (e.g. 29225+: 2.8e-1, 9.0e-2, 2.8e-2, 7.8e-3, 2.8e-3 at
   |g| = 1e-3 ... 1e-5); on the three pole-2 arcs there is no zero nearby. So a pole-1 end of E_T(R) is a real (AX0)
   stage-9 jet with s != 0 ((h*, s*) on M48's exceptional curve of (AX0)(i) at stage 9, 6aa2ca0d), reached with
   e7_1 ~ c/g; a pole-2 end is a point that satisfies 14 of the 15 solvability conditions of (AX0) stage 9.
4. Hand reading (heuristic until written out): the chain is the Taylor expansion at x0 of a G_perp = -G_par on the
   symmetry line (u.grad G = 0; M34 Lemma 1 (a)), G_perp = g b^3. In the limit a = -G_par/G_perp converges away from
   a layer of width g0/g1 around x0 (the zero of W on the line runs into the axis point); the Taylor coefficients at
   x0 do not: a_5 (class 2) or a_6 (class 1) is the first that jumps.

5. **Jet-side functionals** (numerical, arb midpoints at 300 bits; `jetF.py`: Phi_6 from the Taylor jet, M63's l_i).
   - class 2 (75293-): F1, F2, F3, F4 tend to finite non-zero limits; F5 ~ 1/g (simple pole).
   - class 1 (52560-): all five tend to finite non-zero limits; F1..F4 tend to their values at the (AX0) stage-9
     jet (3.58e-4, -4.22e-3, -6.16e-2, 0.180), F5 does not (507 on the arc, -165 at the (AX0) jet).
   - at the (AX0) jet F1..F5 do not depend on t = e7_1 (to 1e-88).
   - CORE10's rows are g times the jet functionals (times a monomial in h, s; exponents to fit): log|row/F| has
     slope 1.03 in g at fixed (h, s) for all five rows. So "F1..F4 = O(g)" is CORE10's factor W0 = 2 g
     (M64: T = W0 d_z E); in the jet model nothing vanishes at the edge.
6. **A certified real (AX0) stage-9 jet with s != 0** (exact, computer-assisted, on M56's Q-model at g = 0;
   `ax0cert.py`, `ax0cert_52560m.txt`): Krawczyk PASS at h = 0.5268061470913551 (dyadic), g = 0,
   s = -0.11303949126817954...; all 765 equations of JetSys(9) vanish to 1e-173 at the jet (numerical, 600 bits);
   it is at distance 7.5e-5 from the E_T arc point at |g| = 3.0e-5 (arc 52560-). F1..F5 != 0 there (numerical).
7. **Classification of the 70 half-arcs** (numerical; `classify2.py` -> `classify2_70.txt`, running): delta = the
   least-squares defect of the (AX0) stage-9 system in y_hi at the arc point's y_lo. Class 1: delta ~ |g| (slope
   1.00) and e6_2 bounded; class 2: delta -> const and (e5_1, e6_2, e7_1) ~ (1, 1/g, 1/g^2). One half-arc
   (36387-) has (1/g, 1/g^2, 1/g^3) with levels 3-4 bounded: a class 3. `classify.py`/`classify_70.txt` (Newton
   version) is superseded: its Newton fails from far starts.

## Working hypotheses (not tested)

- F5's limit on the bounded limits S0 of the cover is a unit times the 15th (AX0) condition (the residue of e6_2):
  that would be why F5 survives exactly on class 2.
- F1 (z-exponent 5) and F2 (z-exponent 4) as jet functionals do not see the escaping coordinates: they are regular
  at the edge and CORE10's factor g is its normalisation (T = W0 d_z E, M64). F3, F4: to compute.
- Why E_T ends on (AX0) jets so often (16 of 47): the non-rigid surface H's closure should contain the curve of
  (AX0) stage-9 jets. Not tested.

## Dead ends

- "v(y) -> 0 on pole-2 arcs" as the class criterion: false (63876-, 38791+ have v(y) -> non-zero).
- "Lq = q + 4hs - h^2 + hg -> 0 on pole-2 arcs": false; e6_2's raw column is compensated by e7_2 and others.

## Next steps

1. Read `classify_70.txt` when the run ends; table for result.md.
2. Certify one class-1 end as a real (AX0) stage-9 jet in arb (Krawczyk, 28 x 28, dyadic h).
3. Jet-side F1..F5 along arcs (X0 map `swarm/M65/work/x0_Q.pkl`, level 9 by least squares, Phi_6 by polynomial
   arithmetic, mpmath): the g-content of CORE10's rows, the orders per class, F5's leading coefficient.
4. result.md, theorem.md (the SB chain as an exact statement), near-axis reading.
