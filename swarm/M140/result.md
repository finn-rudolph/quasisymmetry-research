# M140 result: signed identities on the axis

Setting of the brief: vacuum, W != 0 and Q != 0 on the axis, M126's level-<=4 flow X on the fixed-w_0 frame
quotient, Phi = (w_0, Xi_4, M, L) the level-5 first integrals, constants free. Z_J = {Dk = 0, D Phi = ... = D^J Phi
= 0} on the real guarded elliptic chart (h_F < 0, Da Db != 0). File paths are relative to `swarm/M140/`.

## Most important

1. **The early test is answered: (SI_w) has nothing below order 4.** Z_3 has real non-Killing points with D^2 k of
   both signs: D^2 k = -17.2888890380142 and +1.38806082044333 (40-digit refinement, scaled residual 1e-27, regular
   points of a real curve: smallest singular value of the scaled 13 x 14 Jacobian 1e-4, 5e-5; |Da| = 1.9, 3.5;
   h_F = -0.631, -1.689). Evidence: numerical (to 1e-20), internally checked, one engine (inputs ACCEPTED). The
   symmetric stratum gives both signs at J = 1, 2, 3 as well. RESULTS_ZJ
2. **Signs are not the lever; dimension is.** A closed real non-Killing level-5 orbit gamma (Q, W != 0 on it) with
   one critical point of k where Da != 0 forces a positive-dimensional piece of Z_J for every J, at its own constants:
   its Zariski closure S has dim >= 2 (algebraic orbits are Killing [c398917b]), D^j Phi = 0 on S, and {Dk = 0} cap S
   is a nonempty hypersurface of S. Hence the uniform finite statement
   (D_J): dim_C (Z_J minus (Killing u {Da Db = 0})) <= 0 with all seven constants free
   implies (N) on this chart, for every J, at all constants at once: an exceptional constant point carrying a
   closure would show up as a curve in Z_J. Its Dk-free sibling (D'_J): dim Z'_J <= 1 for
   Z'_J = {D Phi = ... = D^J Phi = 0} implies (T) [a6f912ca] at all constants. Expected dimensions (constants free):
   Z_J: 13 - 4J generic, 8 - (1, 4, 5, 8, 9) on the symmetric stratum; Z'_J: 14 - 4J. So (D_4) and (D'_4) are the
   first expected orders (margins 0 on the symmetric stratum of Z_4, 3 elsewhere). Argument: internally checked;
   the counts are heuristic.
3. **The brief's count misses an excess component.** On Fix x {omega_G = l_FG = 0} (stellarator-symmetric points with
   symmetric constants) k, Xi_4, L, M_FFF, M_FGG are even and M_FFG, M_GGG odd, so Dk = 0 and half the conditions hold
   automatically: Z_J^sigma has dims 7, 4, 3, 0 (J = 1..4) against the generic 9, 5, 1, -3. Newton finds it readily.
   Z_4^sigma is finite and nonempty over R: RESULTS_SYM
4. **(SI) has no pointwise test; it is (T) in another form.** An identity D V = q (Dk)^2 + sum b_ij D^j G_i
   constrains nothing at a point (V is free locally), so no local computation can refute it; only a recurrent real
   non-Killing level-5 motion can (the brief writer's duality remark). Conversely, wherever no complex non-Killing
   level-5 orbit exists, q (Dk)^2 lies in the radical of the level-5 ideal and V = 0 works in the radical sense, which
   is all the closed-orbit argument uses. So (SI) at all constants is implied by (D'_J) for any J, and is not
   easier than (T). No identity shape was searched (the brief's warning applies: blind searches in 14 variables are
   the wall, M136/M138).

## Results with evidence levels

1. **Engine** (`lane/series_engine.py`; mpmath copy `lane/series_mp.py`). Batched complex series evaluation of
   Phi and D^j Phi along X from the accepted inputs (X64's r4_exact.json [6ef55225], X73's res_L45.json
   [c0286807]) with X73's definitions of M and L [d5aef20e]. Controls (`lane/test_engine.py`): level-4 rows vanish
   at s^0 with h_FFF = Xi_4; all seven level-5 rows vanish at s^0 at (M, L) to 1e-15 relative (X73's compatibility
   lemma); U(1) invariance 1e-15; Xi_4, M, L real on real data; X75's decomposition (mixed parts of D^j M vanish)
   holds at every solution found (1e-11 .. 1e-13). About 15 ms per point at J = 3 in float, 2-4 s in 40 digits.
   Internally checked.
2. **Z_3 has real non-Killing points with D^2 k of both signs** (generic stratum). Seed 1 (`lane/runs/zj_seed1.json`,
   `lane/runs/refine_seed1_J3.txt`, `lane/runs/zj_seed1_mp_J3.json`): D^2 k = -17.2888890380142 and
   +1.38806082044333 at 40 digits (scaled residual 1e-27, Jacobian rank 13, sigma_min 1e-4 and 5e-5). Seed 5
   (`lane/runs/zj_seed5.txt`, float, residual <= 2e-13): six more non-symmetric points, D^2 k = +4.555, +6.278,
   -2.109, -12.970, -10.070, -10.754. Numerical (two points to 1e-20, the others float64), internally checked.
3. **Arcs of Z_3** (`lane/trace.py`, `lane/runs/trace_seed1_*.txt`): continuation 200 steps each way keeps the
   sign of D^2 k on each arc; three arcs run to large constants, one runs into the symmetric stratum. Numerical.
4. **Symmetric stratum** (`lane/zsym.py`; `lane/runs/zsym_seed2.txt`, `zsym_seed3.txt`): both signs at J = 1, 2, 3
   (155/45, 101/56, 75/46 of 200 starts); real points of Z_4^sigma: D^2 k = +4.54264919852295 (40 digits, residual
   1e-25, isolated: full 17 x 14 Jacobian of rank 14, `lane/sym_isolated.py`; order-5 equation 1.35e-3 scaled, so
   not in Z_5) and +23.9734 (float); none with D^2 k < 0 found; no real point of Z_5^sigma from either run. SYMC
5. **Generic Z_4** (`lane/z4_generic.py`, `lane/z4_ls.py`): Z4LS
6. **Real Z'_J** (no condition on k; `lane/zjp.py`): ZJP
7. **Complex Z'_J** (`lane/zc.py`, `lane/runs/zc_seed1.txt`): Z'_3 reached from 3 of 32 starts; least squares for
   Z'_4 and Z'_5 from them: no zero (floors 8e-5 .. 4e-4). Too few starts to weigh.
8. **Formula** (`lane/check_d2k.py`): D^2 k at Dk = 0 in level-2 terms (below), 1e-14 against the engine.
9. **Dimension reformulation** (NOTES.md, "Dimension reformulation" and "Uniform statements"): argument, internally
   checked; counts heuristic.

## What this says about the structure (graded)

- **Where a sign could come from, and why it does not.** At Dk = 0, level 2 alone gives (checked against the engine,
  1e-14; `lane/check_d2k.py`)
  D^2 k / k = 2h_F - a^2 - b^2 - 4(b - a)(c - d) - 4(c - d)^2 - 2(c u + d v),
  on real data (a = alpha + i beta, alpha = 2 Re c at Dk = 0)
  D^2 k / k = 2h_F + 2 beta^2 - 16 beta Im c - 8 (Re c)^2 + 16 (Im c)^2 - 4 Re(c u),
  and on the symmetric stratum (c = i beta_Q, c u = rho) 2h_F + 2 beta^2 - 16 beta beta_Q + 16 beta_Q^2 - 4 rho.
  u = Q'/Q is the only coordinate level 2 leaves free, and level 5 constrains it only through G (base degree >= 14).
  Through order 3 the constraints leave both signs. Heuristic: wherever Z_J is positive-dimensional nothing forces
  a sign; at J = 4 the question becomes a finite set (symmetric points), at J >= 5 it is expected vacuous.
- **The obstruction to a closed orbit is dimensional, not a sign.** Reality and closedness give one critical point;
  the transcendental closure (dim >= 2) turns it into a curve of critical points inside Z_inf. So the natural
  uniform target is a dimension bound with the constants free; it sees exceptional constants because they are
  unknowns. This is the uniformity that (T) lacks [a6f912ca, Missing (1)].
- **The symmetric stratum is the bottleneck of every count.** Fix x {omega_G = l_FG = 0} has margin 0 at J = 4
  (for Z_4 and for Z'_4), and Z_4^sigma has real points; it fails at J = 5 (one extra equation, 8 unknowns): the
  same place as M136's open S_1 rung of (R5_sigma) [e4580e3d], here with the constants free.
- **(SI) is (E_J) plus a reality correction.** Positivity in (SI) is needed only at constants that carry complex
  non-Killing level-5 orbits; the brief writer's remark (V = 0 as a Nullstellensatz certificate at generic constants)
  extends to all constants iff Z'_J is empty for some J, expected first at J = 5.

## What failed, with exact scope

- **(SI_w) through order 3: fails** (numerical). Generic stratum: two regular real points of Z_3 with D^2 k of both
  signs (40 digits), the arcs through them traced 200 steps each way keep their signs; symmetric stratum: both signs
  at J = 1, 2, 3 (hundreds of points). Scope: real elliptic guarded chart (h_F < 0, Da != 0), w_0 = 6 (any w_0 > 0
  by dilation; w_0 < 0 by reflection), Q != 0, K != 0. What may still work: order 4, where the real points are the
  finite set Z_4^sigma (plus generic points, none found); order 5, expected vacuous.
- **The brief's count "Z_J expected empty for J >= 4 except the Killing locus" is wrong**: Z_4^sigma has real
  points (one refined to 1e-25), isolated in the full Z_4 (17 x 14 Jacobian of full rank, `lane/sym_isolated.py`).
- **(SI) with a searched shape: not attempted.** Reason above (no local test; any certificate is at least as hard as
  (E_J)); nothing is claimed about specific shapes, degrees or tower orders.
- **Not covered by any statement here:** W = 0 on the axis ((AX0) [67940337]); axes on which Q vanishes somewhere
  (the chart and X are singular there); closed orbits all of whose critical points of k have Da = 0 (the closure
  argument needs one guarded critical point; the rows themselves would be needed there); pressure.

## Unfinished runs; cluster

None pending. No cluster request: the decisive statements (D_4), (D'_4) are eliminations in 14 unknowns with
generators of base degree >= 14 (D Xi_4 alone, X73 Prop. 3); a Groebner basis is out of reach, and a random-
hyperplane test of dimension needs the constants free (sections at fixed constants cannot see exceptional
constants).

## Ideas not pursued, next steps

- **Uniform targets for a lane with structure (not computation):** (E_5) (Z'_5 empty, constants free) gives (R5)
  on the chart, (T) and (SI) with V = 0 at all constants; (D'_4) gives (T); (D_4) gives (N) on the chart. All are
  eliminations in 14 unknowns; none is a cluster job as it stands. Level 6 makes the counts much better: with the
  eight level-6 first-derivative equations (X78, [051b4d93]) per order, the constants-free count of
  {D Phi_5 = D Phi_6 = 0 to order J} is 14 - 8J, negative at J = 2; the symmetric stratum needs its own count.
  A lane could set up the level-6 constants-free count first (symmetric stratum included) before any run.
- **Symmetric stratum, 8 unknowns:** Z_5^sigma empty (9 equations in 8 unknowns, constants free) is the cheapest
  piece of (E_5) and of (D_4); it is M136's S_1 problem with all orders of Phi at once. A modular run would meet
  M136's wall; numerically it can be probed further with this engine (`lane/zsym.py`).
- **More probes for exceptional constants:** the complex Newton probe (`lane/zc.py`) is cheap but its yield at
  J = 3 is about 10 %; a few hundred starts across cores (an hour) would make the "no excess component found" negative
  more meaningful. A real or complex zero of Z'_5 would locate exceptional constants.
