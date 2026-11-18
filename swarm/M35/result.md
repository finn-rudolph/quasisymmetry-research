# M35 result: the line system with pressure and its Lemma F

**Status (18 Nov 2026): the goal of the brief is reached as a reduction; (AX_p) holds mod p at stage 11 on the slices
tested (all three parts on one slice at two primes).** The pressure analogue of M25's line system
is derived in closed form (normal orders 1 and 3, exact over Q) and validated four ways; the pressure analogue of M27's
Lemma F is proved (Lemma F_p); so the stellarator-symmetric case WITH pressure near an elliptic axis rests on ONE
pointwise statement (AX_p) at the axis crossing (Theorem A_p), instead of X36 / M26's (P_p) + (B_p)_L. (AX_p) itself is
open; the evidence mod p on slices is in Section 4 (stage 11 is needed with pressure, one more than in vacuum). No field, formal solution or torus is constructed or excluded.
Statements and proofs: `theorem.md`. Working notes: `NOTES.md`. Jets are not fields.

## 1. Main results, with evidence levels

| # | Statement | Level | Where |
|---|---|---|---|
| 1 | **Normalised system (S)**: with u := u_o/C(p), psi := int dp/C, a quasisymmetric equilibrium of class (b) is curl B = -P(psi) u - l(psi) B, F u = B + grad psi x B, div B = 0, B.grad psi = 0 (P = dp/dpsi, l = D): vacuum's (chi, u) system plus two profile terms. The V(B)-witness is v = c(psi) u, c = exp(int l). | hand | theorem.md Sec. 0 |
| 2 | **Line system with pressure (Proposition 1)**: free line functions = vacuum's (k, h, a, g) + the two profiles; all normal Taylor coefficients are slaved with pivots 1 - ia and **K = (p + F/2)'/F** only (never W); conditions: 1, 3, 5, ... real ODEs at normal orders 1, 3, 5, ... as in vacuum. Orders 1 and 3 in closed form: E4 (424 terms), E6_re32, E6_re41, E6_im41 (16771, 17145, 11911 terms). | exact over Q (machine algebra with internal residual assertions; checks 3.1-3.5) | `pline.py`, theorem.md Sec. 1 |
| 3 | Vacuum limit of E4 = M25's R1 exactly: an independent derivation of M25's principal ODE from the first-order system, valid also where W = 0. | exact | `v1_vacuum.py` |
| 4 | **Fact 1_p**: the four conditions vanish identically on the Killing family (m_v'' = 0, s_v = 0) for arbitrary a(x) and arbitrary profiles. | exact identity | `v2_symfam.py` |
| 5 | **Linearisation about the Killing family in closed form (Proposition 3)**: each linearised condition is a differential operator in M = nu'' + 2 pi nu' (the perturbation of v0'') and the strain sg only, order (0, 1) at normal order 1 and (2, 3) at normal order 3. | exact | `lin.py` |
| 6 | **Lemma F_p**: line data solving E4 = E6 = 0 near an axis-type point x0 (a = 0) with K(x0) g(x0) != 0 (F' != 0, W != 0): if s_v and m_v'' (i.e. the strain of v on l and v0'') vanish to second order at x0, they vanish identically. Arbitrary profiles, arbitrary h(x0). The singular point is regular, with universal indicial factors j(j-1)(j-2), j(j-1), j; the induction runs from j = 2. | LEMMA (hand proof, exact inputs, nonlinear end-to-end check) | theorem.md Sec. 4, `lemmaFp_check.sh` |
| 7 | **Theorem A_p**: (AX_p) => an analytic stellarator-symmetric quasisymmetric equilibrium with an axis-type point where F' W != 0 has a Killing V(B)-witness; with M26 Sec. 15: (AX_p) alone gives axisymmetry near an elliptic axis. | proved implication (uses M26 Cor. 64, Prop. 33, accepted in outline there) | theorem.md Sec. 5 |
| 8 | (AX_p) on slices | CLAIM (mod p, slices) | Section 4 |

What (AX_p) must deliver: s_v = s_v' = 0 and m_v'' = m_v''' = 0 at the crossing (six real equations), exactly the four
start values of vacuum. Parameters: (h0, g0, s0) and the two profile values (p0, l0) on the axis; all profile tails and
higher jets are unknowns. The answer to the brief's question "is the singular point irregular or resonant with
pressure?": no; the table is vacuum's with h0 replaced by h^ = h0 + (p0 + l0)/2 (p0 + l0 = -J.B/|B|^2 on the axis) in
the leading terms, and no profile-dependent resonance occurs.

## 2. The indicial table (theorem.md Sec. 4 (iv))

sg = sum s_t X^(j+t), M = sum (mr_t + i mi_t) X^(j+t); hh = h0 + (p0+l0)/2, c0 = p0 + l0; K(x0) = 1.

    E4      [X^(j-1)]:  -(1/8)(16 hh + g0) j s_0
    E6_re32 [X^(j-3)]:  (1/192)(32 hh + g0) j(j-1)(j-2) s_0
    E6_re41 [X^(j-3)]:  -(1/8) hh j(j-1)(j-2) s_0
    E6_re32 [X^(j-2)]:  (1/192) j(j-1) [(16 hh + g0) mi_0 + 2(32 hh^2 - 7 hh g0 + 8 hh c0 - 2) mr_0 + (32 hh + g0)(j+1) s_1] + (*) s_0
    E6_re41 [X^(j-2)]:  -(1/64) j(j-1) [4 hh mi_0 + (24 hh^2 - 3 hh g0 + 4 hh c0 - 1) mr_0 + 8 hh (j+1) s_1] + (*) s_0
    E6_im41 [X^(j-2)]:  -(1/12) hh j(j-1) mr_0 + (*) s_0
    E4      [X^j]    :  -(1/8)(8 hh + g0) mi_0 - (1/4)(8 hh^2 - 4 hh g0 + 4 hh c0 - 1) mr_0 - (1/8)(16 hh + g0)(j+1) s_1 + (*) s_0
    det of the last four in (mi_0, mr_0, s_0, s_1) = g0 hh^2 j^3 (j-1)^3 (j+1) Phi / 1769472,  Phi(j=2) = 4(80 hh + 3 g0)
    det of the three E6 rows in (mi_0, mr_0, s_1)  = -g0 hh^2 j^3 (j-1)^3 (j+1) / 36864
    hh = 0: mr_0 = 0 (re41), mi_0 = -(j+1) s_1 (re32), and E6_im41 [X^(j-1)] = (1/48) j (j+1) s_1.
    Remainders: E4: O(X^(2j-1)); E6: O(X^(2j-3)); one order better when s_0 = 0.

## 3. Validation of the engine and of the conditions

1. `v1_vacuum.py`: vacuum limit of E4 equals M25's R1 (exact).
2. `v2_symfam.py`: Fact 1_p on the 3-function Killing family (exact).
3. `v3_cartesian.py` (independent of the engine's algebra: sympy, Cartesian, exact rationals; seeds 2, 3): for random
   NON-symmetric line jets with pressure, the reconstructed polynomial fields satisfy div B = 0, B.grad psi = 0 and the
   current equations to the orders solved, and the Cartesian residual (F u).grad F at the base point equals 0 / E4 /
   E6_re32 / E6_re41 + i E6_im41 in the components w^(2m-1) / w^2 wbar / w^3 wbar^2 / w^4 wbar. "ALL OK".
4. `v4_x36jet.py`: on X36's exact rational non-symmetric stage-8 jet with pressure (M19 / X32's Cartesian model,
   `swarm/X36/runs/Bbasic_Q_L8_counterexample.json`): s^ = 0 at X^0..X^6, m_v''(0) = -120 + 6i (= X36's v_y,xx, v_z,xx),
   E4 = 0 at X^0..X^3 and the three E6 = 0 at X^0..X^1, exactly the orders that stage 8 determines; the next
   coefficients are non-zero. A cross-lane check of the dictionary and of the conditions with pressure and v0'' != 0.
5. `fz3_check.py`: the indicial table against the nonlinear closed-form conditions (j = 2..6, exact rationals).
6. `pcross.py` (the engine over X-series at the crossing): the Killing jets satisfy every condition through level 8 at
   stage 9 (vacuum and pressure); the vacuum slice (h0, g0) = (1, 6) reproduces M27's (ii-b) at stage 9 (M25's
   independent chi-only engine): a check of the level-5 conditions.
7. `v6_solovev.py`: on the explicit Solov'ev tokamak (c = 2, 1/3, 5/4), at the axis crossing x0 = 1 and at generic points of its
   symmetry line: s^ = 0, m_v'' = 0, E4 = E6 = 0 as exact rational power series (10 orders).

## 4. Evidence for (AX_p) (CLAIM level: exact arithmetic mod p, msolve; slices only)

Engine: `pcross.py` (adapted unknowns a_n, s_n, n_n, p_n, l_n; numbers h0, g0, s0, p0, l0), driver `ax1.py` (linear
elimination of unknowns with constant pivots, Rabinowitsch targets), `axrun.sh` (msolve from the plain shell).
Stage L uses the conditions of level n to X-order L - 1 - n (E4 to L-5, E6 to L-7, E8 to L-9).

| Part | Stage | Slices (h0, g0, p0, l0) | Primes | Outcome |
|---|---|---|---|---|
| (ii-b), vacuum | 9 | (1, 6) | 65521 | s_1, nr_3, ni_3 in the radical (reproduces M27 with an independent engine) |
| (i), vacuum | 10 | (h0, g0, s0) = (1, -2, 3/2) (X29's second jet (0,1,1,2,1), excluded there exactly over Q) | 65521 | unit ideal; 10 conditions in 5 unknowns after linear elimination (M32's count): agrees with X29 / M25 / M27 (`runs/axv_L10_i.txt`) |
| (ii-b) | 9 | (1,6,1/2,-1/3), (-1,-6,2/3,1/5), (2,10,-1,3/2), (1/2,3,-3/2,1/2), (0,5,1,1), (-1/2,4,1/2,1/2) [hh = 0], (5,-3,2,-7/3), (1,6,0,1), (1,6,1,0) | 65521, 32009 | all three targets in the radical in all 18 runs (9-10 conditions in 11 unknowns after linear elimination; all profile tails free); `runs/ax_sweep_iib.txt` |
| (ii-b) | 9 | on the line 16 hh + g0 = 0: (1,-16,0,0), (3/4,-16,1/3,1/6) | both | NOT decided at stage 9 (no target in the radical), exactly as in vacuum on 16 h0 + g0 = 0 (M27); explained by the table: at j = 1 the level-1 equation gives (16 hh + g0) s_1 = 0 |
| (ii-b) | 10 | the same two slices | both | all three targets in the radical on both slices at both primes (14 conditions in 12 unknowns; `runs/ax_sweep2.txt`): decided at stage 10, as in vacuum |
| (ii-a) | 10 | (1,6,1/2,-1/3) | 65521 | NOT decided locally: 13 conditions (degree <= 12) in 12 unknowns after elimination; msolve on the base system stopped at 900 s / 2 GB (`runs/axp4_L10_iia.txt`). Needs the cluster. |
| (i) | 10 | (1,6,1/2,-1/3), s0 = 3/2 | 65521 | **NOT the unit ideal** (msolve: Groebner basis with 2995 elements, 403 s, 1.3 GB). After linear elimination the stage-10 system is SQUARE: 9 conditions in 9 unknowns (vacuum: 10 conditions in 5 unknowns, unit); the four extra unknowns are profile tails. So over the algebraic closure of F_p there are stage-10 jets with non-zero strain at an axis-type point with pressure: stage 10 cannot decide (i). Stage 11: next rows. |
| (i) | 11 | (1,6,1/2,-1/3), s0 = 3/2 | 65521, 32009 | **unit ideal at both primes** (cluster jobs 29430052, 29430054; generator 18-21 min, msolve about 1 min; `swarm/ORCH/cluster/JOBS.md`, 18 Nov 07:20) |
| (i) | 11 | (-1,-6,2/3,1/5), s0 = -2 | 65521 | **unit ideal** (job 29430056) |
| (ii-a) | 11 | (1,6,1/2,-1/3) | 65521, 32009 | **nr_2 and ni_2 in the radical at both primes** (jobs 29430051, 29430053; msolve -g 2 -m 2000, 33 min to 1 h 22 min). The reduced Groebner basis of the base system (s0 = 0) is {ni_2, nr_3, nr_2}: after the linear elimination the stage-11 ideal over this slice is the linear ideal of the Killing jets (see the check in Section 4.1) |

So with pressure part (ii-b) behaves exactly as in vacuum (stage 9 off the line 16 hh + g0 = 0; stage 10 on it), with hh
in place of h0. Parts (i) and (ii-a) need a HIGHER stage than in vacuum: at stage 10 they are not overdetermined (count
above; in agreement with M19's count for invariant jets with pressure: stage 11 expected dimension +1, stage 12: -10),
and at STAGE 11 they hold on every slice tested. **So on the slice (h0, g0, p0, l0) = (1, 6, 1/2, -1/3) all of (AX_p)
holds mod 65521 and mod 32009 with L = 11** (part (i) at the single value s0 = 3/2), with all profile tails and higher
jets free. This is evidence (two primes, isolated parameter points), not a proof; nothing is certified over Q.
Count at stage L (raw): sum over even n <= L - 1 of (n - 3)(L - n) conditions: 28 at L = 10, 44 at L = 11, 60 at L = 12.

Not done: parameters symbolic (cluster job AXPiibS pending); characteristic zero; part (i) beyond isolated values of
s0; part (ii-a) beyond one slice.

### 4.1 The stage-11 ideal with s0 = 0 on the slice (1, 6, 1/2, -1/3)

`ax1.py --L 11 --mode iia --symcheck 1` (local, 41 min; `runs/symcheck_L11_iia.txt`): the linear elimination (numeric
pivots only) removes exactly the 18 deviation unknowns s_1..s_7, nr_4..nr_8, ni_3..ni_8 and no other unknown; expressed
through the remaining unknowns, all 18 vanish identically on nr_2 = ni_2 = nr_3 = 0, and so do the 26 remaining
conditions. With the cluster's reduced basis {ni_2, nr_3, nr_2} of the base system: **over this slice the stage-11
variety with s0 = 0 is exactly the set of Killing jets (all s_n, nr_n, ni_n = 0; a_n, p_n, l_n free), and the ideal is
the linear ideal of the symmetric jets** (mod 65521): reduced, no other component, as M27 found in vacuum at (1, 6).

### 4.2 Part (ii-b) on one-parameter lines (18 Nov; `ax1.py --pelim 1`: elimination with pivots that are polynomials in
the symbolic parameter, recorded as guards and saturated; msolve mod 65521, locally)

| Line through (h0, g0, p0, l0) = (1, 6, 1/2, -1/3) | Stage | Outcome |
|---|---|---|
| vacuum, (h0, g0) BOTH symbolic (control) | 9 | s_1, nr_3, ni_3 in the radical off the guards h0, g0, 16 h0 + g0 (2 s, 103 s, 91 s; <= 1.35 GB): M27's parametric (ii-b) reproduced by this engine |
| p0 symbolic | 9 | s_1 in the radical; **nr_3, ni_3 NOT**: eliminating all unknowns (`--plast 1`, `msolve -e`) gives a shape-position basis with a univariate polynomial of degree 16 in p0: exactly 16 isolated exceptional values of p0 (over the algebraic closure of F_p), each with one non-symmetric stage-9 jet (s0 = 0, n_2 = 0, n_3 != 0; the profile tails p_1, l_1 take definite values) |
| l0 symbolic | 9 | same pattern (s_1 in the radical; nr_3 not; basis of the same length 79) |
| p0 symbolic | 10 | **s_1, nr_3, ni_3 all in the radical** (2 s, 70 s, 121 s; 0.86 GB): the 16 exceptional points do not survive stage 10. Guards on this line: p0 = -29/12, -5/3, -49/24, i.e. exactly 16 hh + g0 = 0, hh = 0, 32 hh + g0 = 0 (the leading coefficients c1, hh, c2 of the table of Lemma F_p) |
| p0 symbolic, second prime 32009 | 10 | all three targets in the radical (2 s, 106 s, 114 s) |
| l0 symbolic | 10 | all three targets in the radical (2 s, 133 s, 182 s; 1.1 GB) |
| h0 symbolic | 10 | all three targets in the radical (2 s, 162 s, 141 s) |
| g0 symbolic | 10 | all three targets in the radical (2-4 s); guards g0, 16 hh + g0 |
| the three guard points of the p0-line as NUMERIC slices: p0 = -29/12 (16 hh + g0 = 0), -5/3 (hh = 0), -49/24 (32 hh + g0 = 0) | 10 | all three targets in the radical at each point (65521). So on the p0-line part (ii-b) holds at stage 10 for EVERY p0 (mod 65521), the guard points included |
| (p0, l0) BOTH symbolic (the plane of the two profile values over (h0, g0) = (1, 6)) | 10 | generated locally (21 min, < 3 GB: 15 conditions in 14 unknowns, <= 20438 terms, degree 23; guards hh and 16 hh + g0, which depend on p0 + l0 only); s_1 in the radical (2 s); for nr_3 and ni_3 msolve exceeds the local 3 GB (stopped after 2 min): cluster job AXPiib10_pl |
| cross-check at an exceptional value (`v7_exceptional.sh`) | 9, 10 | the degree-16 eliminant of the p0-line factors mod 65521 as 1 + 1 + 14, roots p0 = 19007, 9823 in F_p; on the NUMERIC slice p0 = 19007: stage 9: s_1 in the radical, nr_3 and ni_3 not; stage 10: all three in the radical. Symbolic and numeric runs agree |

So with pressure part (ii-b) is a stage-9 statement only off a hypersurface of the parameter space (the profile tails
p_1, l_1 are two unknowns more than in vacuum, where M31 finds isolated exceptional points only), and it holds at stage
10 on the lines tested. The same phenomenon was found by M34 for vacuum (AX0)(ii) (1554 exceptional h at stage 9, none at
stage 10). Whether the exceptional stage-9 parameter values are real is not known (mod p only); it does not matter for
(AX_p), which asks for SOME stage.

## 5. What remains open, and suggested next steps

1. (AX_p) for all parameters: five parameters for part (i), four for (ii); profile tails as unknowns. With pressure
   the stages are 10 for (ii-b) (9 off a hypersurface of parameters) and 11 for (i), (ii-a). Evidence so far: numeric
   slices and one-parameter lines mod p (Section 4). Next: the cluster jobs of `cluster/README.md` (S1: more stage-11
   slices; S2: (ii-b) at stage 10 on parameter planes and with all four parameters symbolic; S3: (i) with s0 symbolic),
   then exact work over Q for (ii-b) in M31's style (`ax1.py --pelim 1` exports the reduced systems; `SerBase(p=None)`
   in `pcross.py` works over Q).
2. The crossing with W = 0 with pressure: the conditions E4, E6 do not divide by W, so M34's analysis can be repeated
   with `lin.py` / `cross.py` at g0 = 0 (not done here).
3. Level 5 (E8) in closed form was not attempted (the pointwise engine has it); the closed-form linearisation of
   level 5 at the crossing with j = 0, 1 would give the linearised (AX_p).
4. The referee should rerun `lemmaFp_check.sh` (3 min) and `v3_cartesian.py 2`, `v4_x36jet.py`.

## 6. Files

`pline.py` (engine: differential-ring base), `plib.py` (cache, g, s), `pcross.py` (engine at the crossing, X-series
base), `lin.py` (linearisation about the Killing family), `cross.py` (indicial table, j symbolic), `rem.py`
(remainders, homogeneity), `fz1_table.py`, `fz2_lemma.py` (assertions for Lemma F_p), `fz3_check.py` (nonlinear check),
`v0_look.py`, `v1_vacuum.py`, `v2_symfam.py`, `v3_cartesian.py`, `v4_x36jet.py`, `v5_crest.py`, `ax0_sizes.py`,
`ax1.py`, `axrun.sh`, `msrun.sh`, `lemmaFp_check.sh`, `ax_sweep.sh`, `ax_sweep2.sh`, `ax_lines.sh`, `ax_lines10.sh`,
`runs_plane.sh`, `v7_exceptional.sh`, `cluster/README.md`; logs in `runs/` (pickles above 2 MB are not committed; they are
regenerated by the scripts).
