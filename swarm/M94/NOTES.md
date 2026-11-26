Last updated 2026-11-26 09:30 by M94 (Claude Fable 5.2)

# M94 notes (exploration lane: the edge g -> 0 of E_T(R))

Status: ENDED (exploration; ideas explored as far as the tools here go). `result.md` and `theorem.md` are
written; all runs finished; no cluster request. A successor starts from `result.md` Sec. 8 (Next steps).

## Done (evidence level, file)

1. **Which coordinates escape** (numerical, float64, seven arcs; `jetorders.py`, `jetorders_7.txt`). In M40's stage-9 model (28 non-free even coordinates):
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

8. **Classification finished** (`classify2_70.txt`): 23 class 1 (delta slope 0.99-1.04), 27 class 2 (delta slope
   -0.04..0.10), 1 clean class 3 (36387-: slopes -1, -2, -3), 5 with e5_1 escaping but not clean, 5 unresolved, 8
   without polished points in the window.
9. **CORE10 rows = g x monomial(h, s) x jet functional** (`fitmono.py`, `jetF_fit.txt`, 30 arb points on five arcs):
   core[8] = c h^4 g s^3 F1 (c ~ 30780), core[5] = c' h^5 g s^4 F2 (c' ~ 24568); exponent of g 0.98-1.005 for all.
10. **Odd data at the (AX0) jets** (`ax0_odd.py`, `ax0_odd.txt`): on the arcs S (M56's Schur complement) has rank 1
    and S v = 0; at the (AX0) jet at the end, for e7_1 = 0 .. 1e6, S has rank 2 and v is not in Pi. So the limit of
    the odd data depends on c' = lim g e7_1: the boundary piece of class 1 is {(AX0) jet} x {c'} (dimension 2), which
    is why class 1 is common.
11. **F1..F4 at 17 class-1 ends** (`jetF_class1.txt`): all non-zero, log10|F_i| in [-3.4, 8.3].
12. Hand derivation of the shear rows (`theorem.md` Sec. 1): d(u.grad F) = x^n (2 Lq y + g z) for the shear x^n e_y
    with its compensation; Lq = F_yy(0)/2.

## Hypotheses left open

- F5's residue on class 2 is a unit times the 15th (AX0) condition (only its zero set was checked: 50 arcs).
- kappa_6 is a multiple of g'(x0).
- Z_0 = empty: F1..F4 have no common zero on the (AX0) stage-9 jets with s != 0 (17 sample points only).
- Why l2 (class 2), l3, l4 are blind to the shear chain.

## Dead ends

- "v(y) -> 0 on pole-2 arcs" as the class criterion: false (63876-, 38791+ have v(y) -> non-zero).
- "Lq = q + 4hs - h^2 + hg -> 0 on pole-2 arcs": false; e6_2's raw column is compensated by e7_2 and others.

## Next steps

See `result.md` Sec. 8. Commands used (all through `swarm/sw run M94`):
- `sbrows.py`; `elimpivots.py`; `sbchain.py 12 2026`
- `jetorders.py 75293:minus:400 63876:minus:400 38791:plus:300 61748:plus:400 29225:plus:600 52560:minus:400 36387:minus:400`
- `classify2.py swarm/M94/prior/gedge_classify_cl.txt` (SW_TIMEOUT=3000; about 15 min)
- `ax0test.py <arcs>`; `ax0_odd.py 52560:minus:400 29225:plus:600`
- `AX0=1 GLIST="-2,-2.5,-3,-3.5,-4,-4.5,-5" jetF.py <arc> 300` (five arcs); `GLIST="-4,-4.5" jetF.py <arc> 300` for the
  23 class-1 arcs (-> `jetF_class1.txt`); `ONLYPTS=1` lists (g, h, s) of the points; `fitmono.py`
- `ax0cert.py 52560:minus:400 600 150`
