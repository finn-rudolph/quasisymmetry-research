# M140 result: signed identities on the axis

Setting of the brief: vacuum, W != 0 and Q != 0 on the axis, M126's level-<=4 flow X on the fixed-w_0 frame
quotient (w_0 = 6 by dilation), Phi = (w_0, Xi_4, M, L) the level-5 first integrals [d5aef20e], G = (D Xi_4, U, V,
DL), the seven lower constants free. Z_J = {Dk = 0, D Phi = ... = D^J Phi = 0} and Z'_J = {D Phi = ... = D^J Phi
= 0}, on the guarded chart (Da Db != 0, K Kb Q Qb != 0); "real" adds b = conj(a), d = conj(c), v = conj(u), t > 0
and h_F < 0. Paths are relative to `swarm/M140/`.

## Most important

1. **(SI_w) has nothing below order 5, and from order 5 on it is an emptiness statement in which the sign plays
   no role.** D^2 k takes both signs on real non-Killing points of Z_3 (generic stratum) and of Z_4 (symmetric
   stratum); D^2 k != 0 makes k nonconstant along the orbit, so these points are off the Killing locus:
   - Z_3: a real point with D^2 k in [-17.288889038014204427, -17.288889038014204183] is **certified by an interval
     Krawczyk test** (50 digits, box radius 1e-18, contraction 0.10; exact, internally checked); a second real
     point with D^2 k in [+1.3880608204433282, +1.3880608204433284] **is certified the same way** (contraction
     0.018); 13 more float points of both signs (6 non-symmetric, 7 symmetric).
   - Z_4: six distinct real points on the symmetric stratum (40 digits, residual <= 1e-25, isolated in the full
     Z_4), D^2 k = +4.54265, +23.97342, +1.17766, -0.270575, -2.645831, +2.133886; two of them **certified**
     (Krawczyk on the square 8 x 8 symmetric system; the other nine equations of Z_4 vanish identically on the symmetric stratum and
     are enclosed as exactly 0): D^2 k in [4.54264919852295429, 4.54264919852295459] and
     [-2.6458308714648330, -2.6458308714648329]. Exact (interval), internally checked.
   - Z_5: expected empty in both strata (generic 13 - 20, symmetric 8 - 9); no real point found (least-squares
     floors >= 1e-5 from all real Z_4 points and from staged searches), and no complex one: the order-5 equation is
     nonzero (scaled >= 8.6e-6) at all 91 points of Z_4^sigma found (heuristic; that enumeration is incomplete).
   So the weak form is the pointwise statement "Z_5 has no real point off the Killing locus": (R5) at critical
   points of k, the brief's third outcome moved one order up. Not started as an elimination (brief).
2. **Signs are not the lever; dimension is, uniformly in the constants.** A closed real non-Killing level-5 orbit
   gamma with one critical point of k where Da != 0 has a Zariski closure S of dim >= 2 (dim 1 is algebraic, hence
   Killing [c398917b]); D^j Phi = 0 on S; Dk is not identically 0 on S [90f798f4] and vanishes at the maximum of k on
   gamma, so {Dk = 0} cap S is a hypersurface of S of dim >= 1 lying in every Z_J, at gamma's constants. Hence, with
   the seven constants as unknowns (14 complex unknowns):
   - (D_J) dim Z_J <= 0 implies (N) on this chart (closed axes, W, Q != 0, a guarded critical point of k);
   - (D'_J) dim Z'_J <= 1 implies (T) [a6f912ca] at all constants (a closure lies in Z'_J);
   - (E_J) Z'_J empty implies (R5) on the chart and (SI) with V = 0 (the tower-order-(J-1) level-5 ideal is the unit
     ideal on the guarded chart), at all constants.
   Scope of (D_J) => (N): only the critical point p is used (the closure of the analytic arc through p is the
   closure of the whole orbit), so the axis needs Q, W, K != 0 and Da != 0 at one critical point of kappa, not along
   the whole axis; the maximum of kappa always has K != 0. A non-Killing arc near p has nonconstant k ([90f798f4]
   and M126 Cor. 3.1: a closed elliptic axis is never Killing). This is wider than any orbit-integral identity,
   which needs Q != 0 on the whole axis.
   An exceptional constant point carrying a closure would appear as a positive-dimensional piece of Z_J or Z'_J,
   which is exactly the uniformity (T) lacks (its Missing (1)). Expected: (D_4), (D'_4) (generic margins 3, 3;
   symmetric margins 0, 1) and (E_5) (generic -6, symmetric -1); (E_4) is false (the real Z_4^sigma points lie in Z'_4).
   Argument internally checked; counts heuristic.
3. **The brief's count misses an excess component.** On Fix x {omega_G = l_FG = 0} (stellarator-symmetric points,
   symmetric constants) k, Xi_4, L, M_FFF, M_FGG are even and M_FFG, M_GGG odd along the orbit, so Dk = 0 and the
   conditions per order are 1, 3, 1, 3, ... instead of 4: Z_J^sigma has dimensions 7, 4, 3, 0, empty (J = 1..5)
   against the generic 9, 5, 1, -3. Newton lands there readily; "Z_J empty for J >= 4 except Killing" is false.
   This is where every count above is tight, the same place as M136's open S_1 rung [e4580e3d].
4. **(SI) has no local test; it is (E_J) plus a reality correction.** An identity D V = q (Dk)^2 + sum b_ij D^j G_i
   constrains nothing at a point (V is free locally), so no pointwise computation refutes it; only recurrent real
   non-Killing level-5 motion can. Where no complex non-Killing level-5 orbit exists, V = 0 works. Positivity
   matters only at constants carrying complex non-Killing level-5 orbits. No identity shape was searched.

## Results with evidence levels

1. **Engine** (`lane/series_engine.py`; 40-digit copy `lane/series_mp.py`; interval/dual copy in
   `lane/krawczyk.py`, all by textual substitution of one source). Batched complex series evaluation of Phi and
   D^j Phi along X from the accepted inputs (X64's r4_exact.json [6ef55225], X73's res_L45.json [c0286807]) with
   X73's definitions of M (4 x 4 W-system with frozen derivative, solved over the series ring) and L (H22 with
   h_FFF := Xi_4(x(s))). Controls (`lane/test_engine.py`): level-4 rows vanish at s^0 with h_FFF = Xi_4; all seven
   level-5 rows vanish at s^0 at (M, L) to 1e-15 relative (X73's compatibility lemma); U(1) invariance 1e-15;
   Xi_4, M, L real on real data; the mixed parts of D^j M vanish at every solution found (X75's decomposition).
   About 15 ms per point at J = 3 in float, 2-4 s at 40 digits, 5 min for an interval Jacobian. Internally checked.
2. **Z_3, generic stratum, both signs.** `lane/run_zj.py`, `lane/zj.py`. Seed 1 (`lane/runs/zj_seed1.json`): two
   points, refined (`lane/refine_mp.py`, `lane/runs/zj_seed1_mp_J3.json`) to scaled residual 1e-27. Point 0
   certified (`lane/krawczyk.py`, `lane/runs/krawczyk_seed1_0.txt`): exactly one real zero of the 13 equations
   (h_FF fixed at its 50-digit value) in a box of radius 1e-18, D^2 k in [-17.288889038014204427,
   -17.288889038014204183], h_F = -0.630734940060, |Da| >= 1.8978. Exact (interval), internally checked. Point 1
   (`lane/runs/krawczyk_seed1_1.txt`, l_FG fixed): certified likewise, D^2 k in [1.38806082044332821,
   1.38806082044332837], h_F = -1.688580952306, |Da| >= 3.5249. Seed 5 (`lane/runs/zj_seed5.txt`): six more
   non-symmetric points, D^2 k = +4.555, +6.278, -2.109, -12.970, -10.070, -10.754 (float, residual <= 2e-13).
   Census of all 15 real Z_3 points found (`lane/z3_summary.py`, `lane/runs/z3_summary.txt`): non-symmetric 3
   positive, 5 negative; symmetric 4 positive, 3 negative; at every one the largest scaled order-4 function is
   >= 3.8e-3 (none lies in Z_4).
   All rely on X75's identity that the mixed parts of D^j M vanish once lower orders do (only M(A,A,A) is
   imposed; the mixed parts are 1e-11 .. 1e-13 at all points) and on M(B,B,B) = conj M(A,A,A) on real data.
3. **Arcs of Z_3** (`lane/trace.py`, `lane/runs/trace_seed1_*.txt`): continuation 200 steps each way; D^2 k keeps its
   sign on each arc; three arcs run to large constants, one runs into the symmetric stratum. Numerical.
4. **Symmetric stratum** (`lane/zsym.py`; `lane/runs/zsym_seed2.txt`, `zsym_seed3.txt`): J = 1, 2, 3 both signs
   (155/45, 101/56, 75/46 of 200 starts). Real Z_4^sigma (`lane/collect_sym4.py`, `lane/runs/sym4_all.json`,
   refined in `lane/runs/sym4_all_refine.txt`, `sym4_all_mp.json`): five distinct points from zsym and z4_ls,
   D^2 k = +4.542649198523,
   +23.973417227722, +1.177663979067, -0.270574848122, -2.645830871465 (h_F = -0.0867, -0.188, -1.031, -1.288,
   -0.372; |Da| = 0.20, 0.52, 2.99, 2.84, 0.36); scaled residual <= 1e-25; regular (smallest singular value of the
   scaled 8 x 8 Jacobian 7e-4, 3e-5, 6e-5, 2e-6, 6e-4); the first is isolated in the full 17-equation Z_4 (rank 14,
   `lane/sym_isolated.py`). Numerical (to 1e-20); points 0 and 4 exact (interval, `lane/krawczyk_sym.py`,
   `lane/runs/krawczyk_sym4_0.txt`, `krawczyk_sym4_4.txt`, contractions 0.0024, 0.015). A sixth point came from the real Z'_4 probe
   (`lane/runs/sym4_new_refine.txt`): D^2 k = +2.133885790153,
   h_F = -0.451244, |Da| = 0.113, numerical (to 1e-18). Order-5 equation (scaled by its gradient) at the six
   points: 1.4e-3, 9.8e-3, -2.6e-5, -1.6e-5, 1.9e-4, -6.0e-3; none zero.
5. **No real non-symmetric point of Z_4 or Z'_4 found.** `lane/z4_generic.py`: along 400 points of the traced Z_3
   arcs the four order-4 functions never vanish together (largest scaled one >= 1.9e-2). `lane/z4_ls.py`: least
   squares on the full Z_4 from 80 arc points: 14 converge, all on the symmetric stratum. `lane/zjp.py 64 7 5`
   (`lane/runs/zjp_seed7.txt`): real Z'_1..Z'_3 reached by 59, 44, 23 starts; Z'_4: one zero (symmetric), the
   others floor at 1e-4; Z'_5: none (floors 4e-5 .. 3e-4). Heuristic (Newton probes).
6. **No real point of Z_5^sigma or Z_6^sigma** (`lane/sym5_from4.py`, `lane/runs/sym5_from4.txt`): least squares
   from the five Z_4^sigma points, 200 iterations: floors 1e-5 .. 1e-2; one start runs to h_F -> 0^-. Heuristic.
7. **Complex probes for exceptional constants; complex Z_4^sigma** (heuristic: Newton finds what it finds).
   - Generic complex Z'_J (`lane/zc.py`; `lane/runs/zc_seed1.txt`, `zc_seed2.txt`; 96 random complex starts, constants
     free): Z'_3 reached by 3 + 2 starts, Z'_4 by none (floors 5e-5 .. 2e-4), Z'_5 none. No excess point off the
     symmetric stratum.
   - Complex symmetric stratum (`lane/zsymc.py`; `lane/runs/zsymc_seed11.txt`, `zsymc_seed12.txt`,
     `zsymc_seed13.txt`; 120 starts each): Z_4^sigma reached by 31, 26, 30 starts (none real); Z_5^sigma by
     none (least squares from all 87: floors 1.8e-6 .. 1.7e-4; the smallest is a stationary local minimum of the
     residual, unchanged over 240 more steps, `lane/floor5.py`, `lane/runs/floor5.txt`). At J = 6 the best iterates of seeds 11
     and 12 reach 3.8e-9 and 8e-8 with |Da| = 1.3e-4 and 3.4e-3. Followed further (`lane/da_limit.py`,
     `lane/runs/da_limit.txt`): Da = Db -> 0, D^2 k ~ 100 |Da|^2 -> 0, unscaled residual ~ |Da| -> 0, row gradients
     up to 5e5, k bounded: the iterates converge to {Da = Db = 0}, consistent with the Killing locus (where every
     D^j vanishes), which lies in every Z'_J and is excluded by the guard. Not a point of Z_6^sigma in the chart.
   - Census (`lane/sym4c_census.py`, `lane/runs/sym4c_census.txt`): 93 finds, 91 distinct points of Z_4^sigma up to
     complex conjugation (6 real); only two repeats among 87 complex finds, so the complete set is much larger
     (hundreds at least). At each, the ninth (order-5) equation scaled by its gradient norm is >= 8.6e-6 (10 %
     quantile 1.1e-4, median 1.0e-3; the real points 1.6e-5 .. 1.0e-2); |Da| >= 0.044, |det A0| >= 230, all regular
     (smallest singular value of the scaled 8 x 8 Jacobian >= 2e-6). So no
     point of Z_5^sigma among them: evidence for the symmetric part of (E_5) (heuristic; the enumeration is far
     from complete).
8. **D^2 k at a critical point** (`lane/check_d2k.py`, 1e-14 against the engine): see Structure.

## What this says about the structure (graded)

- **Where a sign could come from, and why it does not** (exact formula, heuristic conclusion). At Dk = 0, level 2
  alone gives D^2 k / k = 2h_F - a^2 - b^2 - 4(b - a)(c - d) - 4(c - d)^2 - 2(c u + d v); on real data
  (a = alpha + i beta, alpha = 2 Re c at Dk = 0) D^2 k / k = 2h_F + 2 beta^2 - 16 beta Im c - 8 (Re c)^2
  + 16 (Im c)^2 - 4 Re(c u), and at a symmetric point (c = i beta_Q, c u = rho) 2h_F + 2 beta^2 - 16 beta beta_Q
  + 16 beta_Q^2 - 4 rho. u = Q'/Q is the only coordinate level 2 leaves free, and level 5 constrains it only through
  G (base degree >= 14). Wherever Z_J has real points nothing forces a sign; the data agree through order 4.
- **The obstruction to a closed orbit is dimensional.** Reality and closedness supply one critical point; the
  transcendental closure turns it into a curve of critical points inside Z_inf. The natural target is therefore a
  dimension bound with the constants free, which sees exceptional constants because they are unknowns.
- **The symmetric stratum is where all counts are tight** (margin 0 at J = 4 for Z_4 and Z'_4, real points there,
  margin -1 at J = 5). Its J = 5 piece (9 equations, 8 unknowns, constants free) is the cheapest part of (E_5) and of
  (D_5), and is M136's S_1 problem with all orders of Phi at once.
- **(SI) is (E_J) plus reality.** The brief writer's remark (V = 0 as a Nullstellensatz certificate at generic
  constants) extends to all constants exactly when Z'_J is empty for some J, expected from J = 5.

## What failed, with exact scope

- **(SI_w) at orders <= 4 fails.** Order <= 3 on the generic stratum (two certified points, D^2 k < 0 and > 0,
  regular points of real curves of Z_3) and on the symmetric stratum; order 4 on the symmetric stratum (six real
  points, both signs, one of each sign certified). Scope: real elliptic guarded chart (h_F < 0, Da != 0), w_0 = 6
  (any w_0 > 0 by dilation, w_0 < 0 by reflection), Q != 0, K != 0, constants free. What may still work: order 5,
  where it is the emptiness of real Z_5 off Killing (expected; then the sign is vacuous).
- **The brief's count "Z_J expected empty for J >= 4 except the Killing locus"** is wrong (symmetric stratum).
- **(SI) with a searched shape: not attempted**, for the reason in point 4; nothing is claimed about specific shapes.
- **Not covered by any statement here:** closed axes at every critical point of kappa of which Q = 0, W = 0 or
  Da = 0 (the closure argument needs one critical point in the guarded chart; at Da = 0 the level-5 rows themselves
  would be needed; W = 0 is (AX0) [67940337]); pressure; h_F >= 0 (not needed for (N)).

## Unfinished runs; cluster

None pending; no cluster request. (D_4), (D'_4), (E_5) are eliminations in 14 unknowns with generators of base
degree >= 14; a Groebner basis is out of reach as stated, and sections at fixed constants cannot see exceptional
constants.

## Ideas not pursued, next steps

- **Level 6 in the uniform statements.** With the four level-6 first-derivative equations (Psi, N_u, N_v, D h5;
  X78, [051b4d93]) added to G's four, the constants-free count of {D Phi_5 = D Phi_6 = 0 through order J} is
  14 - 8J, negative at J = 2; the symmetric stratum needs its own count. For (N) all levels may be used. A lane could
  do this count (symmetric stratum included) and the same Newton probes with a level-6 engine (this series engine
  extends: the level-6 rows and X78's recovery of Phi_6) before any elimination. About half a day.
- **Symmetric stratum first.** Z_4^sigma is finite (8 equations, 8 unknowns, constants free) and has real points;
  Z_5^sigma empty is equivalent to "the ninth equation vanishes at no point of Z_4^sigma". Enumerating Z_4^sigma
  completely (monodromy, or a modular solve of an 8 x 8 system with the constants free) and evaluating one more
  equation at each point would decide the symmetric part of (E_5) and of (D_5). The modular route meets M136's wall.
  HomotopyContinuation.jl (on the workstation) needs the equations as a straight-line program: tracing this engine
  with a recording scalar type (as `lane/krawczyk.py` does with interval duals) and emitting Julia would supply it;
  the number of complex points may be large (Newton found 91 distinct ones up to conjugation with two repeats).
- **More probes for exceptional constants:** a few hundred more complex starts of `lane/zc.py` (cheap; the yield at
  J = 3 is about 10 %). A real or complex zero of Z'_5 would locate exceptional constants.
- **Certify the other points** with `lane/krawczyk.py`, `lane/krawczyk_sym.py` (4-5 min each); a second engine for the rows (X73's referee
  engine `swarm/X73/review/indep_engine.py`) would make the Z_3 and Z_4 points independent of the export.
