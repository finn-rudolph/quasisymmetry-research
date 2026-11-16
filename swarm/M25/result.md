# M25 result: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

Status (16 Nov 2026): **the ODE system on the symmetry line is derived explicitly and verified; its low-order structure
is proved (exact identities over Q); M24's pointwise statements (P) and (B) are replaced by one pointwise statement about
GENERIC second jets and two statements about lines (Theorem L), the latter being small problems; on slices every branch
covered by the chi-only system is decided by exact computation mod p; the generic branch is NOT decided for all second jets,
and no parametric decision of M24's (B) was obtained.** No non-symmetric field, formal solution or torus was constructed;
no unconditional non-existence theorem is claimed. Statements and proofs: `theorem.md`. Working history: `NOTES.md`.
Cluster jobs (submitted by the orchestrator, answers pending at the time of writing): `cluster/README.md`.

Notation (theorem.md, Lemma 3): on the symmetry line l, at a point with |B0| = b: k = b'/b = F'/(2F), h = turning rate of B0,
u0 = (e_par - a e_perp)/b, W = 2 k g b^6, s = b * (strain of u on l); these are X27's k, h, a and M22's g. The second jet
(a, h, k, r, t) of X27 / X29 / M22 / M24 is (a, h, k) with r, t given by Lemma 3 (c) (it involves g, k', a'). Dilation
normalisation k = 1. "Nominal stage" = X29's stage (order of the Taylor jets of chi that are used).

## 1. What is proved (LEMMA level: hand proofs and exact polynomial identities over Q)

| Statement | Where | Check |
|---|---|---|
| **Lemma 1.** On W != 0: E <=> {Delta chi = 0, T = det(grad F, grad G, grad H) = 0, D = grad W.(grad F x grad G) = 0}, with u = grad F x grad G / W. T and D are sigma-odd. | theorem.md Sec. 1 | hand proof |
| **Proposition 2.** The line system: polynomial ODEs in lambda = c_1'/c_1, gamma_3, gamma_5, ...; the component w^n of T determines gamma_(n+4) (pivot -(n+4)(n+3)(n+2)(n+1) V00, V00 = -2gk(a+i)); the conditions are (Delta^k T)_{p,0}, (Delta^k D)_{p,0}, of stage p + 4 + k, linear in their top jets; n real conditions at normal level n. (M24's Lemma S' made explicit.) | Sec. 2 | exact for all components of stage <= 9 (`tower.py`, `t27_pivots.py`); validated against a Cartesian computation (`t2_validate.py`) |
| **Lemma 3.** Real line functions (k, h, a, g): 24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2ga) + i(2g - 6kh + h'); strain: 4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g. | Sec. 3 | `t10`, `t11`; exact solution `t24_exact_check.py` |
| **Proposition 4.** Level 1 is ONE real ODE: 2 k^2 g s' = S1 (48 terms, displayed). **At zero strain S1 = 2k^2 (8kh+g) U_im - 4k^2 (5k^2+4h^2+ga-4k') U_re**, U = c_1 (u_c)'' (U = 0 <=> u restricted to l affine in x). | Sec. 4 | `t12`, `t15`, `t25_identity_S1.py`, `t28` |
| **Proposition 5.** Level 3 is: g''' determined (pivot s a), k'''' determined (pivot h a), and ONE ODE CA = 0 of stage 5 (911 terms, linear in k''', h''', g''); the second candidate condition is a multiple of CA. Generic phase space: 12-dimensional (k,k',k'',k''',h,h',h'',g,g',g'',a,s). | Sec. 5 | `t13`-`t16`; `t20_pjet_test.py` (independent engine) |
| **Theorem L** (line form of M24's Theorem 0; an implication). For an analytic stellarator-symmetric solution near a segment of l with F, u x B, W not identically zero on it: (P_G) + (U) + (S) => u Killing. (P_G): no real jet of nominal stage 11 over a second jet with s a h g k != 0; (U): no line with h = 0 identically and s g != 0; (S): on a line with s = 0 identically and W != 0, u0'' = 0. | Sec. 6 | hand proof |

Consequences.
1. With M24's Lemmas K and N, Theorem L gives M24's Theorem 1 (closed axis with definite transverse Hessian) with
   (P), (B) replaced by (P_G), (U), (S). The stratum h = 0 of (P), which X29 could not decide pointwise (umbilic slice,
   W(W+2) != 0 open), is needed only as the LINE statement (U) with three parameters (a, g, s); the axis stratum a = 0 of (P)
   is not needed at all (the point is chosen with a != 0), in agreement with M24's remark 2.
2. On a zero-strain line, (B) is equivalent to U_re = 0 wherever 8kh + g != 0 (Proposition 4). So (S) splits into the line
   cases 8kh + g not identically zero (prove U_re = 0), 8kh + g = 0 identically, and h = 0 identically.

## 2. What is decided by computation (CLAIM level: exact arithmetic mod p, msolve; i in F_p, p = 1 mod 4)

All runs use the pointwise engine `pjet.py` (independent of the symbolic route; cross-checked with it and, end to end, on an
exact symmetric solution: Section 4). "Slice": the listed parameters are numbers in F_p, every other jet is free.

| Branch (identities along l) | Parameters | Result | Files |
|---|---|---|---|
| G: generic (s a h g k != 0) | (h, a, g, s) fixed, 7 free jets | **unit ideal at nominal stage 10** on 8 random 4-tuples at p = 65521 and p = 32009 and on a ninth at 65521 (17/17; 140-390 s each; five more with prescribed parameters, also unit: Section 5). At stage 9: 5 independent conditions, quadratic in (k''', g''), 2-dimensional solution set; at stage 10: 14 linearly independent conditions | `slice.py`, `sweep_generic.sh`, `runs/sweep_generic_L10.txt`, `runs/slice_seed1_L10.txt` |
| G with s symbolic | (h, a, g) = (5, 7, 11) | input generated (75 s; 9 variables, 22 equations, 0.8 MB); msolve stopped at 3.35 GB after 18 CPU-min without answer: cluster job G1a | `cluster/gen_line.py generic --sym s0` |
| U: umbilic line (h = 0 on l), s g != 0 | (a, g, s) fixed | **unit at nominal stage 9** (0.1 s; 7 variables, 22 equations) | `slice_h0.py` |
| U with s symbolic | (a, g) = (6, 20) | **unit** (guard s != 0), 3.9 s | `par_h0.py --num a0=6,g0=20` |
| U with two / three parameters symbolic | | no local answer (memory / time): cluster job U3; with automatic guards and s symbolic the system reduces to (k', k'', g'; s) and is unit | `par_h0g.py`, cluster jobs U3, UG |
| S: zero strain (s = 0 on l), W != 0 | (h, a, g) fixed; k', h', k'', h'', k''', ... free | **U_re and U_im lie in the radical at nominal stage 9** (Rabinowitsch, 2-3 s each; not with levels <= 3 alone at stage 9) | `slice_s0.py`, `slice_branch.py --strain0 1` |
| S, sub-branch U_re != 0 with guards | (h, a, g) fixed | with U_re as a unit and 5 automatically declared guards everything reduces to (k', U_re, k''); **unit at stage 9** | `slice_s0a.py` |
| S and h = 0 on l | (a, g) fixed | U_re = k^2 - k' and U_im in the radical **at nominal stage 8 with levels 1, 3 alone**; (a, g) symbolic: no answer (Section 5) | `slice_s0h0.py`, `q_s0h0b.py` |
| S and 8kh + g = 0 on l | (h, a) fixed | U_re, U_im in the radical at nominal stage 9 (0.1 s, 5 variables) | `slice_branch.py --strain0 1 --e0 1` |
| X29's open pointwise slice: second jet (a,h,k,r,t) = (1,0,1,1,1) (h = 0 at the point only), W free | W = 2g fixed, k' = 2 + g | **unit at nominal stage 10** for W in {2, 4, 6, 10, 14, 22, -4, -6, -10, -14}, both primes (5 s each, 5 variables); W symbolic: Section 5 | `sweep_umbpt.sh`, `runs/sweep_umbpt.txt`, `par_umbpt.py` |
| W: g = 0 on l | | not treated: the chi-only system degenerates (V00 = 0; equations non-linear in gamma_5). M24's Lemma S, (R*) cover it. | `slice_g0.py` (record of the attempt) |

Each slice of G, U, S covers a 2- or 3-parameter family of the second jets of X29 / M22 (k' and with it r, and W = 2kg where
g is fixed and k' is free, are not fixed).

## 3. What the line formulation changes, and what it does not

- The pointwise statement (P) had four parameters at stage 11 and special strata (a = 0, h = 0) where the pointwise
  problem is harder. On the line only GENERIC points are needed (case G: still four parameters (h, a, g, s), seven
  unknowns, no parametric decision), and the strata become line statements with all derivatives imposed, which are small:
  the umbilic line is a 3-parameter problem that is unit at nominal stage 9.
- Parameters. A slice result says nothing about exceptional parameter values: at nominal stage 9 every generic parameter
  value carries a 2-dimensional set of jets (5 independent equations, 7 unknowns), at stage 10 none; whether an exceptional
  parameter set survives at stage 10 is open (crude count: codimension 3 if only the first derivatives of the 5 conditions
  were new), so (P_G) is stated at nominal stage 11 as in X29. A proof of (P_G) needs a new idea or a 4-parameter
  elimination; one- and two-parameter runs are evidence on lines and planes only.
- (S) = M24's (B) on W != 0: three parameters (h, a, g). Proposition 4 reduces it to U_re = 0. In coordinates adapted to the
  symmetric locus (U_re, U_im and their derivatives instead of h', g', h'', g'', h''') the conditions are small polynomials
  without constant term (3, 18, 42-57, ... terms on a slice), but with a symbolic parameter the stage-9 system is beyond
  local resources (degree 19 in g; msolve did not finish; 3 GB generator limit).

## 4. Verification

1. `t2_validate.py`: line polynomials of W, T, D = Taylor coefficients of the Cartesian determinants for random polynomial
   c_1, c_3, c_5, c_7 (sympy, exact rationals).
2. `t24_exact_check.py`: on the exact axisymmetric stellarator-symmetric vacuum field chi = 2 atan2(y,x) + f(R,z) (f a harmonic
   quintic, odd in z; Killing witness): a = direction of the witness, s = 0, S1 = 0, CA = 0, U = 0 exactly.
3. `t20_pjet_test.py`: the pointwise engine reproduces the symbolic a'' (R1) and CA on a slice.
4. `t32_engine_on_exact.py`: see Section 5.
5. `t9_killcheck.py`: hidden generators computed with killed high jets equal the full computation.
6. `cluster/gen_line.py` on numeric cases reproduces the slice results ([1]).
7. `t33_strain_check.py`: Lemma 3 with NON-zero strain against a Cartesian computation (W = 2kg b^6, u_c c_1 = 1 - ia,
   b S_u(e_x, e_perp) = -s), exact rationals.
8. `t34_level1_geometric.py`: the principal ODE equals e_perp.(F' Hess_perp W - W' Hess_perp F) u0 = 0 (exact over Q).

## 5. Further runs (log in NOTES.md)

- **Branch sweep** (`sweep_branches.sh`, `runs/sweep_branches.txt`): 10 random slices x 2 primes (65521, 32009), nominal
  stage 9: zero strain: U_re, U_im in the radical 20/20; umbilic line (s != 0): unit ideal 20/20; zero strain + umbilic 20/20;
  zero strain + (8kh + g = 0) 20/20. No failure.
- **Engine on an exact solution** (`t32_engine_on_exact.py`): with the line jets of chi = 2 atan2(y,x) + harmonic quintic all
  Taylor coefficients of T and D vanish at nominal stages 5..11 and all zero-strain conditions vanish at the solution. ALL OK.
- **Stage-9 fibre dimension** (generic branch, one slice): fixing two more jets leaves a zero-dimensional system (134-element
  basis), fixing three gives the unit ideal: 2-dimensional fibres at nominal stage 9.
- **Symbolic parameters, local attempts** (all mod 65521): umbilic with (a, s) symbolic: msolve no answer in 1500 s (2.5 GB);
  umbilic with all three: msolve above 5 GB after 12 min; zero strain with g symbolic: no answer in 4 min; zero strain +
  umbilic with (a, g) symbolic: no answer in 600 s (reduced level <= 3 system) resp. above 2.3 GB (full system); generic with
  s symbolic (9 variables, 22 equations, 0.8 MB): see NOTES. These are the cluster jobs U3, Z1, Z3, ZU, G1 (submitted by the
  orchestrator; answers will be posted on the bulletin, to be read with the caveat of `cluster/README.md`: with symbolic
  parameters a non-unit answer at the slice stage is possible and means "one stage higher").
- **Zero strain + umbilic over Q, structure** (`q_s0h0c.py`, `q_s0h0e.py`, `q_s0h0f.py`; exact): the four stage-7 conditions are
  P_i = A_i k''' + B_i; on k' = k^2 (U_re = 0) the eight level-3 polynomials and U_im vanish identically (the symmetric
  two-parameter family); for k' != k^2 the k''-resultants of the minors A_i B_j - A_j B_i have the common factor R1196(k'; a, g):
  non-symmetric stage-7 jets exist over every (a, g) and are removed by the derivative conditions (stage 8, on slices).
  Singular over Q on the 8-polynomial system with (a, g) as variables did not finish in 1500 s: no exact-Q parametric
  result.
- **Levels 1 and 3 alone** (no level-5 equations). Zero strain + umbilic: decided at nominal stage 8 (slices). Umbilic line:
  exact over Q (`t35_umbilic_det.py`), level 3 has rank 3 and is identically consistent there (the 3x3 determinant of the
  three g'''-free combinations vanishes identically): levels 1, 3 are a determined flow on (k, k', k'', g, g', a, s) without
  any condition, so only level 5 decides (one condition at nominal stage 8, ten more at stage 9, after elimination with
  guards). Zero strain: with U_re as a unit and automatic guards the level <= 3 system is NOT unit at nominal stage 9
  (three conditions in (k', U_re, k'')): level 5 is needed for (S) as well.
- **Axis-type points** (a = 0 at the point; not needed by Theorem L, comparison with X29): on a slice (h, g, s) = (3, 5, 7)
  the engine reduces to (k', h', k'', g', g''); not unit at nominal stage 9 (246-element basis), unit at stage 10 (5 s).
  With s symbolic (`par_pt.py --a0 0`, parameter guards s and 2h + s): 7 variables, 21 equations; **unit** (msolve 191 s,
  650 MB), and the guard value s = -2h is unit on its numeric slice: for (h, g) = (3, 5) no axis-type jet with s != 0 exists
  at nominal stage 10 (mod 65521). With (g, s) symbolic the generator exceeds 3 GB at stage 10; all of (h, g, s) symbolic:
  cluster job AX. Zero strain at an axis-type point (`t36_axis_s0.py`: a = 0, s = 0 at the point, no line condition): the
  conditions are consistent and s', U_re, U_im at the point lie in the radical at nominal stage 10 on 5 slices (h, g), four of
  them at both primes (9/9).
- **More generic slices** with prescribed parameters (`sweep_generic2.sh`, appended to `runs/sweep_generic_L10.txt`; p = 65521):
  (h, a, g, s) = (1, 1, 1, 1), (1, -1, 2, -1), (-2, 3, -1, 1/2), (1/2, 2, -3, 1), (3, 1, -2, -5): unit at nominal stage 10
  (5/5, 140-180 s each). With the random ones: 22/22 generic slices.
- **X29's pointwise umbilic slice with W symbolic** (`par_umbpt.py`): stage 9 generated in 70 s; stage 10 exceeds the 3 GB
  limit: cluster job UP. Guards met: g + 1 (W = -2, the value X29 had to treat separately) and two more linear factors in g.

## 6. What remains open

1. (P_G): the generic branch for all real (h, a, g, s) with s a h g != 0, at nominal stage 11. Only slices (and lines, if the
   cluster jobs G1 return) are decided, mod p.
2. (S) for all real (h, a, g): parametric; the cluster jobs Z1, Z3 and M22's B_ahw address it. A proof over Q of the
   sub-branch {s = 0, h = 0} is set up (Section 5).
3. (U) with all three parameters: cluster job U3 (locally: more than 5 GB).
4. The case W = 0 on l in the line formulation: the chi-only system degenerates; first step by hand (theorem.md Sec. 6,
   case W): T_3 = F' b {G_3, d_par G_3}, so G_3 is the cube of a linear form whose kernel is the direction of u0. Not pursued
   (M24's Lemma S and (R*) cover this case).
5. Characteristic zero for every item of Section 2 (the engine is modular; the symbolic generators of `tower.py` are over Q
   through stage 9 and could feed exact slice computations).
6. Pressure: not started in this lane (X36 works on the pressure line statements).

## Files (swarm/M25/)
`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md`, `cluster/gen_line.py`;
symbolic route (over Q): `linesys.py` (series, gauge), `tower.py` (generators, prolongation), `realvars.py`, `phase.py`,
`t3`, `t10`-`t17`, `t25`, `t27`, `t28`, `t31`, `t34`, `t35` (level 1, level 3, identities, umbilic equations),
`q_s0h0b.py` - `q_s0h0f.py` (zero strain + umbilic over Q);
pointwise engine (mod p): `pjet.py` (numeric parameters), `pjet2.py` (symbolic parameters, formal fractions, guards);
drivers: `slice.py`, `sweep_generic.sh`, `sweep_generic2.sh`, `slice_h0.py`, `par_h0.py`, `par_h0g.py`, `slice_s0.py`,
`slice_s0a.py`, `par_s0.py`, `par_s0u.py`, `slice_s0h0.py`, `slice_branch.py`, `sweep_branches.sh`, `par_gen.py`, `par_pt.py`,
`par_umbpt.py`, `sweep_umbpt.sh`, `msrun.sh` (msolve outside `ulimit -v`, with an RSS watchdog);
checks: `t2_validate.py`, `t9_killcheck.py`, `t20_pjet_test.py`, `t24_exact_check.py`, `t32_engine_on_exact.py`,
`t33_strain_check.py`, `t36_axis_s0.py`; logs in `runs/` (`sweep_generic_L10.txt`, `sweep_branches.txt`, `sweep_umbpt.txt`, ...; the pickles
`runs/stage6_real.pkl`, `runs/stage6_phase.pkl`, `runs/stage5_conditions.pkl`, `runs/umbilic_sym.pkl` hold the symbolic
level-3 polynomials and are regenerated by `t13`, `t15`, `t16`, `t31`).

Reproduce the central items:

    swarm/sw run M25 swarm/M25/t2_validate.py 1 1                 # expansion and gauge against Cartesian (25 s)
    swarm/sw run M25 swarm/M25/t3_level1.py                       # level 1: gamma_5, E_1 = factor * R1
    swarm/sw run M25 swarm/M25/t13_stage6.py; swarm/sw run M25 swarm/M25/t15_CaCb.py; swarm/sw run M25 swarm/M25/t16_Cb.py   # level 3, CA
    swarm/sw run M25 swarm/M25/t25_identity_S1.py                 # zero-strain identity (needs runs/stage6_phase.pkl from t15)
    swarm/sw run M25 swarm/M25/t24_exact_check.py                 # exact solution
    swarm/sw run M25 swarm/M25/t20_pjet_test.py                   # engine against the symbolic CA
    swarm/sw run M25 swarm/M25/slice.py --L 10 --seed 1 --msfrom 10   # one generic slice (3 min)
    swarm/sw run M25 swarm/M25/slice_h0.py --L 9 --seed 1         # umbilic line slice
    swarm/sw run M25 swarm/M25/slice_s0.py --L 9 --seed 1         # zero-strain slice, both targets
    swarm/sw run M25 swarm/M25/t32_engine_on_exact.py 11          # engine on an exact solution (levels 1-7)
    swarm/sw run M25 swarm/M25/t33_strain_check.py; swarm/sw run M25 swarm/M25/t34_level1_geometric.py
    swarm/M25/sweep_branches.sh "1 2 3" "65521 32009"             # special branches on slices (appends to runs/sweep_branches.txt)
    swarm/M25/sweep_umbpt.sh "1 5 -3" "65521"                     # X29's pointwise umbilic slice for some W
