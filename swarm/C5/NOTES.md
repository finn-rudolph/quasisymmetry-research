# C5 NOTES (ansatz brute force)

## SUMMARY (final state of the lane; details in the dated log below)
Status 11-13 13:45 (FINAL): NO candidate. Every ansatz class searched contains only Euclidean-symmetric quasisymmetric
equilibria (plus isodynamic / vacuum junk). All evidence is numerical (Levenberg-Marquardt, float64, residual
threshold 1e-9..1e-10) unless marked "hand". "a/b" = converged starts / starts.

Formulation used everywhere (validated on the iota=2 Solov'ev solution to 1e-12; same as the C6/P2 normal form):
x(r,s,t), u ~ x_s, B = omega(r) x_t, det[x_r,x_s,x_t] = 1, E = |x_t|^2 = E(r,t), F = x_s.x_t = chat(r),
W = x_r.x_t = W(r,t), W_t = E_r + lam E + pi(r), pi = p'/omega^2 (normalised to +-1: p' != 0).
Closed-line relaxations (C1's caveat): level 2 = C(p), D per line; level 0 = C, D per line; level 3 = C, D and
Jacobian per line (needed when the Fourier variable is s). Level 3 implies all stronger levels.

| class | result | files |
|---|---|---|
| Both families of arXiv:2610.07304 (no stellarator symmetry) | exact (1e-15), not QS: two-term residual 0.02-1 | t1_nostell.py |
| Doubly periodic maps x(r,s,c), all 799 subsets (3-5 mode pairs) of modes with abs(j),abs(k) <= 2, general real coefficients, Taylor degree 2 in r | 264 subsets solvable, every solution Killing on the exact r=0 surface | dp_solver.py, dp_enum.py, enum_J2K2_n2.txt |
| CLASS I: u-orbits closed, trig polynomials in u-time s; 3-jets in (r,t); isodynamic deflated; harmonics forced nonzero at the base point (excludes Killing at degree 0) | | jets3d.py |
| harmonic 1 only (ellipses) | hand: surface of revolution, or horizontal-B junk that is never an embedded torus (= P2 Lemma E) | log R4 |
| harmonics {1,2}: strong / weak (level 0) / level 3 | 0/120, 0/120, 0/120. Baseline without the constraint: 11/24, all single-harmonic | j3_c1_K2_n3_*.txt |
| harmonics {1,2,3}: strong / level 3 | 0/80, 0/80 | j3_c1_K3_n3_strong_*.txt, j3v2_c1_h123_* |
| harmonics {1,3}, {2,3}, {1,4}, {3,4}: level 3 | 0/80, 0/80, 0/30, 0/30 | j3v2_c1_h*_n3_lev3_*.txt |
| CLASS II: field lines closed, trig polynomials of degree K in B-time t; 3-jets in (r,s); deflated: isodynamic, and neighbouring lines infinitesimally congruent (k00) | | jets3d.py |
| K=2 strong / weak | 0/120, 0/120. Baseline: 11/30, all Killing at low degree. Hand argument: equal B profile => lines congruent; twist space 1-dim unless planar; planar = moulding class => rotation | j3v2_c2_K2_*.txt, twist_space.py |
| K=3 strong / weak | 0/120, 0/120. Baseline only 1/16: weak evidence. Congruent case: twist space 1-dim unless planar | j3v2_c2_K3_*.txt, twist_space3.py |
| K=4 weak | 0/40 (weak evidence) | j3v2_c2_K4_n3_lev0_pi+1.txt |
| Polynomial Cartesian B, degree d, exact polynomial identities at random points, grad p != 0 | undeflated: d=2 94/100, d=3 30/40 converge, all with a Killing field (2 borderline d=3 cases resolved by poly_refine2.py); Killing+isodynamic deflated: d=2 0/150, d=3 0/150, d=4 0/60 | poly_solver.py, poly_d*.txt |

Junk that passes naive QS tests (so nobody rediscovers it):
1. p' = 0: the symmetric vacuum field B = c0 grad(ln R + 2 kappa phi) with arbitrary non-symmetric "surfaces"
   z = z0(r) + H(s + delta(r)) satisfies every QS condition with a non-Killing u. Always normalise p' != 0.
2. Isodynamic ruled / sheared-pinch solutions (the report's exception) attract LM; deflate them.
3. Truncated jets: a Killing solution plus free top-degree coefficients looks non-symmetric. Two "leads"
   survived promotion to degree 6 and 8 and were exactly this (kill_by_degree.py: defect 1e-15 on all degrees
   below the top one). Test symmetry on degrees <= n-2 only.
4. Deflation by a Gram matrix: do not normalise columns separately (a zero column becomes unit noise).

Tools (all in swarm/C5): dp_solver.py, dp_enum.py, dp_closed.py (doubly periodic; closed-line version with
resonant modes free), jets3d.py (classes I/II, levels 0-4, harmonic mask, deflations), promote_all.py,
kill_by_degree.py, j3_inspect.py, c2_congruence.py, twist_space.py, twist_space3.py, poly_solver.py.

Limits: LM non-convergence is evidence, not proof; hit rates fall with K (46% / 37% / 6% baselines). Jets of
degree 3 only give necessary conditions (stronger negative: even the truncated system has no solution).
Not done, for a successor: class II K>=3 with more starts or n=4; squares ansatz (Smorodinsky-Winternitz
orbits, x_i^2 finite Fourier); elliptic-function content; polynomial degree >= 5 and rational fields;
dp_closed.py bulk run (subsumed by class I level 3 for abs(j) <= 2).

---
## LOG

Status (11-12 22:25, after restart): steps 1 and 2a done (negative). Now: one-surface and 3D jets with
finite Fourier content in the symmetry angle (class I) or along B (class II); polynomial fields queued.

## Formulation (validated; use this)
Map x(r,s,c), 2pi-periodic in s (symmetry angle, u ~ x_s) and c; B = omega(r) bh, bh = x_c + tau(r) x_s.
QS + MHS is equivalent to:
 (1) det[x_r,x_s,x_c] = 1 (flux label r chosen so)   (2) |bh|^2 = beta(r,c)   (3) x_s.bh = chat(r)
 (4) W = x_r.bh has no s-dependence and d_c W = d_r beta + lam beta + const(r), lam = omega'/omega.
Derivation: covariant force balance D_t(B_i) - d_i B^2 = d_i p with D_t = d_c + tau d_s; u = k(r) d_s.
p' is fixed by the (0,0) mode of (4). Killing <=> x_s = k (alpha + beta x X).
Equivalent local form in coordinates (r,s,t), d_t = bh at fixed s (C6's normal form, their LEMMA 18:26):
 det = 1, E=|x_t|^2 = E(r,t), F = x_s.x_t = chat(r), W = x_r.x_t = W(r,t) (+ d(r) s if u-orbits not closed),
 W_t = E_r + lam E + pi(r).
ONE-SURFACE SYSTEM (necessary on each flux surface): x(s,t) with E = E(t), F = const.

## Done
- R1 `t1_nostell.py`: both families of arXiv:2610.07304 exact (div, force <= 7e-15) but NOT QS
  (two-term residual 0.02..1.0, 12 parameter sets x 2 surfaces). Numerical.
- R2 `dp_solver.py` (TOOL): doubly periodic finite-Fourier solver, Taylor degree n in r, LM.
  `dp_test_exact.py`: axisymmetric iota=2 Solov'ev satisfies the system to 2e-12 (n=4): signs validated.
  From random starts the solver finds that family by itself (tau -> -1/2, Killing defect 1e-15).
- R3 `dp_enum.py`, results `enum_J2K2_n2.txt`: ALL 799 mode subsets (sizes 3,4,5, up to c -> -c) of the
  12 half-plane modes |j|,|k| <= 2, each of x,y,z a general real trig polynomial on the subset, n=2,
  8 random starts each: 264 subsets have converged solutions (res < 1e-10), every one of them Killing
  (defect < 1e-6); 0 non-Killing. Non-converged subsets: best residual >= 2.8e-5. Numerical, LM.
- R4 by hand: class I with K=1 (u-orbits ellipses x = a(t) + Re(A(t) e^{is})) on one surface:
  (2),(3) give Q.Q = A.Q = a'.Q = a'.A = 0, Q = A_t. Then A.A = const. Branch A.A = 0: circles in parallel
  planes, centres on the common normal => surface of revolution, u = rotation. Branch A.A != 0:
  x+iy = conj(G(t)) e^{-is}, z = a_z + gamma cos(s+delta): B horizontal; never an embedded torus (two rotated
  copies of the planar curve G at each height intersect), and in 3D det=1 forces |G|^2 linear in t (open
  spirals). So K=1 gives only surfaces of revolution.
- `poly_solver.py` written and debugged (degree-d polynomial B, div-free basis, curl(JxB)=0 + triple
  product at collocation points, normalisation B(0)=e_z, (JxB)(0)=e_x). Converges for d=2. Not yet run in bulk.
- `surf_jets.py`: one-surface system in jets. CAUTION: trivial solutions x_t = 0 (class I) pollute the
  first K=2 run (all "non-Killing" hits there have chat = 0, E ~ 0); need normalisation E_0(0) = 1.

## Dead ends
- Families of 2610.07304: not QS (R1).
- Doubly periodic maps with all Fourier modes |j|,|k| <= 2 and at most 5 mode pairs: only Killing (R3).

## Next
1. Fix surf_jets normalisation; classify K=2 (class I and II) one-surface solutions.
2. 3D jets with finite s-content (class I, K=2,3): system above in (r,t) jets.
3. Bulk polynomial-field runs d=2,3,4.
4. Larger doubly periodic sets: full superset |j|,|k|<=2 (12 pairs) and |j|,|k|<=3 subsets of size <=4.

## 22:40 update
- `surf_jets.py` (one-surface system) has junk solutions even with x_t != 0 normalisation: K=2 class I hit is a
  cylinder x = a(t) + n g(s) (non-injective s-parametrisation, chat = 0). One-surface jets are not decisive;
  moved to 3D jets where det = 1 excludes these.
- `jets3d.py` (TOOL): 3D class-I jets, x = sum_{|k|<=K} c_k(r,t) e^{iks}, total degree n in (r,t), LM,
  diagnostics kill0 / killr (r-dependent Killing fit) / Evar_t (0 = isodynamic). Validation K=1, n=3, no
  normalisation: 7/8 starts converge to Killing solutions (defect 1e-15), 1 to an isodynamic-looking
  non-Killing jet (Evar_t 2e-6) - to be promoted to higher n before believing it.
- Running: K=2, n=3, 40 starts, |c_1(0)|,|c_2(0)| fixed nonzero (excludes Killing solutions).

## 23:05 update
- jets3d K=2 n=3 (first run, no p' normalisation): 3/40 starts gave non-Killing, non-isodynamic jets that extend
  to n=4,5 (res 1e-14). Inspection (`j3_inspect.py`): B lies in parallel planes. Solved by hand: this is
  x+iy = g(r,t) e^{ims}, z = h(r,s); the equations force p' = 0 and B = c0 grad(ln R + 2 kappa phi): a symmetric
  VACUUM field with non-symmetric "surfaces" (no pressure to define them). Junk; not a counterexample.
  Lesson: must normalise pi = p'/omega^2 != 0. Added `pinorm` (+-1 at base point; WLOG by the two scalings).
- jets3d now has class II (finite Fourier along B, jets in (r,s)), strong/weak flag, memory-light products.
  `jets3d_test_exact.py`: class II residual 1.2e-12 on the iota=2 Solov'ev solution (n=4): validated.
- K=1 with pinorm=1: 5/6 Killing, 1 non-Killing with Evar_t~0, planar~0: the isodynamic sheared-pinch
  family of the report (known exception), as expected.
- Running: class I K=2 n=3, 40 starts each for pinorm=+1 and -1 -> j3_c1_K2_n3_pi+1.txt, ...pi-1.txt.

## 23:28 update (after second restart)
- Class I, K=2 (u-orbits closed, x = c_0 + Re(c_1 e^{is}) + Re(c_2 e^{2is}), both harmonics nonzero at the base
  point, so Killing excluded), 3D jets n=3, STRONG form (F = chat(r), W = W(r,t)), p' != 0 normalised (pinorm +-1):
  * without isodynamic deflation (`j3_c1_K2_n3_pi+-1.txt`): 13/80 starts converge, all 13 isodynamic and planar
    (Evar_t <= 1e-7): the ruled / sheared-pinch junk (B along straight rulings; see hand analysis below).
  * with isodynamic deflation 0.05 (`..._iso.txt`): 0/120 converge (best residual 2.7e-5).
  => no non-Killing, non-isodynamic 3-jet in this class (numerical, LM, 200 starts).
- Hand analysis, K=2 one-surface, branch "top harmonic isotropic, c_2 = g(t) N0, g' != 0": c_1 = a N0 + b n0,
  then b' (b' - g' b/g) = 0; b = kappa g gives all coefficients affine in z_0(t) => ruled surface, E const =>
  isodynamic junk; b' = 0 gives Killing double cover, ruled junk, or the planar vacuum junk. Other branches
  (g' = 0; c_2.c_2 != 0) not done by hand; covered by the numerics above.
- jets3d options added: Killing deflation (`defl`), isodynamic deflation (`isodefl`).
- poly_solver: same deflations added; bulk runs still to do.
- C1's caveat (22:42): with closed lines C and D may vary per line (weak QS). Class II already has a weak flag;
  class I weak variant (F = F(r,s), W = W0(r,t) + W1(r,s)) to be added and run.

## Next (in order)
1. class I weak variant K=2; class I strong K=3.
2. class II (finite Fourier along B) K=2 with Killing deflation, strong and weak.
3. polynomial fields d=2,3,4 with deflation.

## 23:45 update
- jets3d: three QS levels (arg 7): 1 strong (C(p), D(p)); 2 Boozer/two-term (C(p), D per line; relevant only if all
  lines closed); 0 weak (C and D per line). Harmonic mask `hset` (arg 11), e.g. harmonics {1,3} only.
- Weak, class I, K=1 (u-orbits ellipses): non-Killing jets exist at n=3,4,5 (e.g. j3_sol_c1_K1_n4_s11_16: Killing
  on the base surface only, killr 0.03) but promotion (jets3d_promote.py) to n=6,7 lands on Killing solutions
  (killr 1e-13). So low-order non-Killing jets are truncation artifacts; any candidate must survive to n >= 7.
  (Searches that find NO solution at n=3 are unaffected.)
- queue1.sh running: weak K=1 n=4, weak K=2 n=3, strong K=3 n=3 (all class I).

## 00:00 update
- C3's ASK (closed lines: D, C and also the Jacobian of my (r,s,c) coordinates may vary from line to line):
  * `dp_closed.py`: doubly periodic enumeration with tau0 = -P/Q fixed and all "per line" quantities allowed
    (resonant modes k + tau0 j = 0 free in det, x_s.bh, W). Smoke-tested (tau0=-1/2 finds iota=2 Solov'ev). Not run in
    bulk because the next item covers it more generally:
  * jets3d class I levels 3 and 4: det = Jac(r,s) (t-independent, s-mean 1), F and W_1 per line (3) or
    F = chat(r) Jac (4). Local in t, so it covers every rational tau0 and any c-content at once.
- queue1 (weak K=2, strong K=3) still running; queue2.sh prepared: class I K=2 level 3; class II K=2 levels 1, 0
  with Killing + isodynamic deflation; class I K=1 level 3 at n=6.

## 23:50 update (clock corrected; earlier "00:00" entry was really 23:35)
- Class I, K=2, WEAK level 0 (C, D per line), p' != 0, isodynamic deflation, n=3: 0/120 converge
  (`j3_c1_K2_n3_weak_pi+-1.txt`, best residual 6e-6). Same conclusion as strong.
- Structure of class II (finite Fourier of degree K along B, lines closed): one-surface conditions are
  E(t) = |x_t|^2 the same on all lines, x_s.x_t = F(s) (equivalently x_s.x_tt = 0). The speed profile E fixes
  4K+1 real numbers; a degree-K curve has 6K-3 shape parameters modulo rigid motions. K=1: -; K=2: 9 = 9, so
  generically all lines on a surface are CONGRUENT, x = R(r,s) g0(r,t) + d(r,s), and the body twist of the motion
  must lie in T(g0) = {Killing xi : xi(g0).g0' = const} (8 real linear conditions on 6 unknowns). dim T = 1 gives
  u = (factor per line) x Killing; dim T >= 2 needs special curves (circle: 2, centred ellipse: 4 = report's
  central-force class, segment: 3). K=3 is the first degree with non-congruent lines (2 free shape parameters).
- Queues: queue1 finishing (class I K=3 strong); queue2 (class I K=2 level 3; class II K=2; class I K=1 n=6);
  queue3 (class II K=3; class I harmonics {1,3}, {2,3}; polynomial d=2,3 with deflation). Outputs j3_*.txt, poly_*.txt.

## 00:05 (11-13) update
- Class I, K=3, STRONG, all three harmonics nonzero at base point, p' != 0, isodynamic deflation, n=3:
  0/80 converge (`j3_c1_K3_n3_strong_pi+-1.txt`, best residual 6e-6).
- P1's guidance (bulletin 23:38): spurious non-symmetric jets exist up to degree 5 and die at degree 6; matches my
  promotion experiment. Negative results at n=3 stand; positives need n >= 7.
- queue2 running (class I K=2 level 3, then class II K=2, then class I K=1 n=6 level 3), queue3 after it.

## 07:30 (11-13) update (machine was suspended 23:46-07:16; queues survived)
- Class I, K=2, level 3 (weakest closed-line version: C, D and Jacobian per line), both harmonics present,
  p' != 0, isodynamic deflation, n=3: 0/120 converge (`j3_c1_K2_n3_lev3_pi+-1.txt`). Answers C3's ASK for
  u-orbits of degree 2 (C3 ran the doubly periodic closed-line enumeration themselves: all Killing).
- Class II (finite Fourier of degree 2 along B), strong, Killing + isodynamic deflation, n=3, pi=+1: 5/60 converge,
  all non-Killing non-isodynamic 3-jets (`j3_c2_K2_n3_lev1_pi+1.txt`, files j3_sol_c2_K2_n3_s25_*.npy).
  Promotion WITHOUT deflation: slides to the isodynamic family at n=4 (Evar 1e-16, c_1 -> 0) and towards Killing.
  So these are truncation artifacts unless they survive promotion WITH deflation: `promote_all.py` running
  (-> promote_c2_K2_lev1_pi+1.txt).
- jets3d Jacobian now chunked (memory); promotion to n=7 works with SW_MEM_GB=4.

## 07:42 (11-13) update
- Class II K=2 n=3 with Killing + isodynamic deflation: strong pi=+1: 5/60, pi=-1: 6/60, weak pi=+1: 4/60 converge
  (all non-Killing by construction of the deflation). Candidate j3_sol_c2_K2_n3_s25_11 promoted WITH deflation
  (promote_all.py): survives n=4,5,6 (res 1e-14, killr 0.35-0.43, Evar 0.10-0.16). n=7 timed out; rerunning to n=8
  (promote_c2_K2_lev1_cand11.txt, saves each level as j3_sol_c2_K2_n<k>_s25_11.npy). NOT yet a claim: P1 says
  spurious jets survive to about this degree.
- `twist_space.py`: for degree-2 curves the space T(g) of Killing fields with xi(g).g' = const has dim >= 2 only for
  PLANAR curves (60/60 BFGS minima planar, dim T = 3: rotations about in-plane axes through the centre, translation
  along the normal). Non-planar: dim T <= 1. So in class II K=2 (congruent lines): non-planar lines => motion along
  a one-parameter group (Killing, deflated); planar lines => moulding surfaces (report: dead). The surviving jet
  must therefore sit in the non-generic case (lines on a surface not congruent) or be an artifact.
- ORCH request (07:17) "rerun dp_closed at higher degree and size-5 sets": covered more generally by jets3d
  class I level 3 (K=2: 0/120; K=1 n=6 queued), since every doubly periodic solution with |j|<=2 restricts to
  such a jet. dp_closed bulk run only if time remains.

## 07:52 (11-13) update: two leads under promotion (neither is a claim yet)
- (A) class II K=2 strong, j3_sol_c2_K2_n3_s25_11: survives n=4,5,6 with deflation (killr 0.35-0.43, Evar 0.1-0.16).
  Structure at n=3 (c2_congruence.py): c1.c1 = c1.c2 = c2.c2 = 0, i.e. both harmonics circular in one plane:
  field lines are planar curves w = a e^{it} + b e^{2it}, congruent on the surface, F = 0 (C = 0, the J.B = 0 class).
  Hand analysis of exactly this "moulding" class in my coordinates (x = c0 + X(r,t) e1 + Y(r,t) e2, u = h n):
  E, F conditions hold for free; W = W(r,t) and det = 1 force the frame motion in s to have s-independent body
  twist => rotation about a fixed in-plane axis => axisymmetric poloidal field. So (A) should die at higher n;
  n=7,8 running (promote_c2_K2_lev1_cand11.txt).
- (B) class I K=1 level 3 (weakest: C, D, Jacobian per line), n=6 direct search: 1/30 converged
  (j3_sol_c1_K1_n6_s23_12): Killing on the base surface (kill0 1e-15) but not off it (killr 0.37). Promotion with
  isodynamic deflation: n=7 res 2e-15, killr 0.15, Evar 0.18. n=8 running (promote_c1_K1_lev3_cand12.txt).
  killr falling with n (0.37 -> 0.15) looks like the artifact pattern (non-Killing part pushed to higher order).
- Class II K=2 n=3 deflated hit rates: strong 5/60, 6/60; weak 4/60, 10/60. All presumably of type (A).

## 08:05 (11-13) update: both leads are truncation artifacts; Killing diagnostic corrected
- `kill_by_degree.py`: Killing defect restricted to monomials of total degree <= m.
  Lead (B) (class I K=1 level 3, n=8): defect 1e-15 for every m <= 7, 7e-2 only at m = 8.
  Lead (A) (class II K=2 strong, n=5): defect 1e-15 for m <= 3, 0.35 only at the top degree m = 4.
  So both are Killing solutions with free top-degree coefficients (the top degree of a truncated jet is constrained
  only by the symbol). DEAD. All earlier "NONKILLING/CANDIDATE" flags from full-degree defects (kill0, killr) in
  class II and in class I K=1 runs were of this kind; the old class II deflation was fooled the same way.
- Unaffected: dp_enum (Killing test on the exact r=0 surface), class I K>=2 searches (Killing excluded by forcing
  two harmonics nonzero at the base point, a degree-0 statement).
- Fix: jets3d deflation and diagnostics now use low-degree data only: k00 (class II: x_s on the base line is a
  Killing field there = neighbouring lines infinitesimally congruent) and klow (degree <= nmax-2).
  With it: class II K=2 strong n=3: 0/12 converge (old deflation: 5/60 artifacts).
- queue4.sh running (outputs j3v2_*): class II K=2,3 levels 1 and 0; class I harmonics {1,3}, {2,3}, {1,2,3} level 3.
  Stopped the old queues (their class II K=3 runs used the flawed deflation).

## 08:08 (11-13) update: class II with the corrected deflation
- Class II K=2 (field lines of trig degree 2 in B-time), n=3, deflation on k00 (base-line congruence) + isodynamic,
  p' != 0: strong 0/120, weak 0/120 converge (`j3v2_c2_K2_n3_lev{1,0}_pi+-1.txt`).
  Baseline without deflation (seed 71): 11/30 converge, ALL with k00 ~ 1e-14 and klow ~ 1e-15 (Killing at low
  degree; 9 of them isodynamic theta-pinch-like). So LM finds solutions at a 37% rate and every one is
  Killing; with congruent neighbours excluded it finds none. Agrees with the hand argument (equal |B| profile =>
  degree-2 lines congruent; twist space T is 1-dimensional unless lines are planar; planar = moulding => rotation).
- Class II K=3 strong pi=+1: 0/60 (best 8e-5); remaining K=3 runs, class I harmonic subsets, K=4, polynomial
  fields are queued (queue4 -> queue5 -> queue6).

## 08:15 (11-13) update
- Class II K=3 baseline without deflation (seed 72): 1/16 converge (Killing at low degree). LM hit rate for K=3 is
  low (~6%), so "0/N with deflation" is weaker evidence for K=3 than for K=2 (37% baseline).
- `twist_space3.py`: degree-3 curves with dim T >= 2 are all planar (80/80 BFGS minima planar, dim T = 3);
  non-planar degree-3 curves have dim T <= 1 (29 non-planar minima found with dim T = 1). So for field lines of
  degree <= 3: congruent neighbours => one-parameter motion (Killing) unless the lines are planar (moulding class,
  which my hand analysis reduces to rotation at the strong level).

## 08:20 (11-13) update
- Baseline for class I K=2 WITHOUT forcing both harmonics (seed 73, strong, p' != 0, isodynamic deflation):
  11/24 converge (46%), every one with a single harmonic at the base point (amps [a,0] or [0,a]). So LM finds
  solutions of this system easily, and none has two harmonics; with both forced: 0/120 (strong), 0/120 (weak),
  0/120 (level 3). Low-degree Killing defects of the single-harmonic 3-jets are 1e-13 .. 1e-3: at n=3 the hidden
  conditions that force exact symmetry have not all appeared (P1: needs degree >= 6), as expected.

## 08:25 (11-13) update
- Class II K=3, n=3, deflation on base-line congruence + isodynamic, p' != 0: strong 0/120, weak 0/120
  (`j3v2_c2_K3_n3_lev{1,0}_pi+-1.txt`; best residuals 8e-5, 1e-4). Baseline hit rate only ~6%, so this is weaker
  evidence than for K=2. Contains the Fourier patterns of the N=2 field-period families and of 1:2:3, 1:1:3, 2:3
  oscillators.

## 12:36 (11-13) update (machine suspended 08:27-12:34; queue4 survived and continues)
- Class I harmonics {1,3} only, level 3, pi=+1: 0/40 (`j3v2_c1_h13_n3_lev3_pi+1.txt`). Remaining queue4 items
  ({1,3} pi=-1, {2,3}, {1,2,3} level 3), then queue5 (polynomial d=2,3), queue6 (K=4, polynomial d=4).

## 12:52 (11-13) update
- Class I, weakest level 3 (C, D, Jacobian per line), 3-jets, p' != 0, isodynamic deflation, harmonics forced
  nonzero at the base point: {1,3}: 0/80; {2,3}: 0/80; {1,2,3}: 0/40 (+40 running). Files j3v2_c1_h*_n3_lev3_*.txt.

## 13:00 (11-13) update
- Class I {1,2,3} level 3: 0/80 in total (queue4 finished).
- Polynomial fields: first deflated run was invalid (bug: per-column normalisation of the Killing Gram matrix
  turns a zero column into unit noise, so the deflation never fired; d=2: 32/150 converged, all Killing with
  defect 1e-14, 0 non-Killing). Fixed (global scale). Rerunning: queue7.sh -> poly_d{2,3}_defl.txt, then
  poly_d2_nodefl.txt (baseline), class II K=4 weak, class I {1,4}, {3,4}, poly d=4.

## 13:06 (11-13) update: polynomial Cartesian fields (step 4)
- Setup: B polynomial of degree <= d, div B = 0 built in, equations curl(J x B) = 0 and
  (J x B) x grad B^2 . grad(B.grad B^2) = 0 at 150 random points (verified at 400 fresh points), normalisation
  B(0) = e_z, (J x B)(0) = e_x (WLOG for grad p != 0).
- d=2, no deflation (seed 2): 94/100 converge, every one Killing-symmetric (relative defect of [xi,B]=0 at most
  9e-8, typically 1e-13; 11 have two Killing fields; none isodynamic).
- d=2 and d=3 with Killing + isodynamic deflation (corrected): 0/150 and 0/150 converge.
  => no non-symmetric, non-isodynamic QS polynomial field of degree <= 3 with grad p != 0 (numerical).
  Files poly_d2_nodefl.{txt,json}, poly_d{2,3}_defl.txt. d=4 queued.

## 13:15 (11-13) update
- Class II K=4, weak level, pi=+1: 0/40 (`j3v2_c2_K4_n3_lev0_pi+1.txt`). No baseline hit rate measured for K=4
  (expected low, as for K=3): weak evidence.
- Running: class I harmonics {1,4}, {3,4} (level 3), polynomial d=4 (deflated), polynomial d=3 baseline.

## 13:45 (11-13) final update
- Class I harmonics {1,4}: 0/30, {3,4}: 0/30 (level 3, pi=+1). Class II K=4 weak: 0/40.
- Polynomial d=4 with Killing + isodynamic deflation: 0/60 (best residual 6.6e-6).
- Polynomial d=3 baseline without deflation (seed 4): 30/40 converge; 28 have Killing defect <= 4e-8; 2 stall at
  residual 3e-13 / 9e-13 with defect 2e-6 / 7e-6 (near a doubly symmetric solution; residual ~ 0.03 defect^2 =
  degenerate root). `poly_refine2.py`: with the fitted Killing vector imposed, an exactly symmetric solution
  (defect 4e-15, residual 6e-14) lies at relative distance 1.2e-4. So all 30 are Killing.
- All queues finished; nothing is running. Lane complete: every item of MISSION.md steps 1-4 done, all negative.
