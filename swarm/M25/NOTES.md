# M25 notes: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

**Status (16 Nov, 03:55; FINAL unless cluster answers arrive; log times before 01:55 are approximate):**
`theorem.md` (line system, exact identities, branches, Theorem L), `result.md` (evidence table, what is open),
`cluster/README.md` (jobs U3, G1, Z1, Z3, G2 submitted by ORCH at 03:00; UP, AX, ZU, ZE, UG added later, UP asked at 03:40).

What is done (details in result.md and in the log below):
- PROVED (exact over Q): chi-only form (Lemma 1); line system and its stage structure (Prop. 2); real line functions and
  strain (Lemma 3); principal ODE 2k^2 g s' = S1, its coordinate-free form, and the zero-strain identity (Prop. 4); level 3 =
  {g''', k'''', CA} (Prop. 5), no hidden ODE on an umbilic line; Theorem L (implication (P_G) + (U) + (S) => Killing).
- CLAIMS (mod p, two primes unless stated): generic slices unit at nominal stage 10 (22/22: 8 random tuples at two primes, a
  ninth and 5 prescribed ones at 65521); umbilic line / zero-strain line / their sub-branches on 10 slices x 2 primes each
  (80/80); umbilic line with s symbolic (65521); X29's open pointwise umbilic slice for 10 values of W (20/20); axis-type
  points: unit at stage 10 with s symbolic for (h, g) = (3, 5) (65521), and s = 0 at such a point forces s' = 0, U = 0 (9/9).
- VALIDATION: Cartesian comparisons (t2, t33), exact solution (t24), engine vs symbolic CA (t20), engine on an exact solution
  through nominal stage 11 (t32), coordinate-free principal ODE (t34).
Dead ends / not done: branch W = 0 in the chi-only system (degenerate; M24's (R*) covers it); levels <= 3 alone (decide only
zero strain + umbilic); parametric msolve with >= 2 symbolic parameters locally (memory); Singular over Q (too slow for the
2-parameter sub-branch); pressure (not started; X36).
NEXT (for a successor): (1) read ORCH's cluster answers and record them in result.md Sec. 5 (caveat in cluster/README.md: a
non-unit answer with symbolic parameters means an exceptional parameter set at that stage; rerun with --L + 1);
(2) if U3 is [1] at two primes, (U) is settled mod p for all parameters; UP closes X29's umbilic slice; AX gives "s = 0 at
every axis crossing"; (3) (P_G) needs a 4-parameter statement at nominal stage 11: no route yet; ideas: the level-5
conditions are 5 quadrics in (k''', g'') over the 9 stage-<=4 jets (eliminate them linearly, then work on J^4), or a
structural argument; (4) characteristic zero: the engine is modular (a Q(i) version of pjet.py would give exact slices);
(5) the W = 0 branch on the line (theorem.md Sec. 6, case W: T_3 = 0 forces G_3 = c l^3); (6) pressure.

## Setting (as M22 / M24)
E: Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1; sigma(x,y,z) = (x,-y,-z); chi odd, u anti-invariant;
l = x-axis. F = |B|^2, G = B(F), H = B(G), W = det(grad F, grad G, B).
On {W != 0}: E <=> Delta chi = 0, T := det(grad F, grad G, grad H) = 0, D := det(grad F, grad G, grad W) = 0
(u = grad F x grad G / W; T = 0 <=> u(H) = 0 => [u,B] = 0; div u = -u(W)/W). Both T and D are sigma-odd.

## Plan
1. Line variables. w = y + iz; chi = Re sum_m sum_j a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m (m odd), a_{m,j} = (-1)^j m!/(4^j j!(j+m)!);
   c_1 = B_y - iB_z on l. Gauge-invariant functions: lambda = c_1'/c_1 = k + i h-type (log-derivative), gamma_m = c_m cbar_1^{(m-1)/2}/c_1^{(m+1)/2}.
   Four real functions: lambda (complex), gamma_3 (complex). Dilation weights: lambda^(j): j+1, gamma_m^(j): m-1+j.
2. Normal expansion of T, D: T_n = sum_j |w|^{2j} Re(A_{n,n-2j} w^{n-2j}). A_{n,n} = 0 determines c_{n+4}; the other
   harmonic components are ODE conditions; expected structure: one principal ODE (weight 5), the rest hidden conditions
   (Delta^k T, lower weight than naive).
3. Differential elimination: generic branch (P), s = 0 branch (B), g = 0 branch (R*).

## Log
- (start) Observed: M20's flow form / slice form restricted to l gives the same count (4 functions; 1, 3, 5, ... conditions at
  levels 4, 6, 8); the Cartesian chi-only form is regular at the axis crossing (a = 0) and triangular (T_n determines c_{n+4}).
- 01:20 linesys.py: series in (w, wbar) with coefficients in Q[jets of lambda, gamma_m, conj]; gauge-covariant d/dx;
  Th = i T, Om = i W, Dn = D (no i needed). VALIDATED against a direct Cartesian sympy computation with random
  polynomial c_1..c_7 (t2_validate.py: W, T_10, D_10 exact match).
- 01:30 Level 1 (t3_level1.py): Th10 = -120 V00 gamma_5 + ..., V00 = -(1/2)(L0+M0)(L0^2-4L0M0-2M0^2+L1+2M1-24 K3_0)
  (u_c on l = -V00/Om00), Om00 = (1/4)(L0+M0)(3L0^2-3M0^2-L1+M1+24G3_0-24K3_0) = iW. Dn10 has gamma_5 coefficient
  120 V00 (L0+M0) and no gammabar_5: E1 := Dn10 + (L0+M0) Th10 is gamma_5-free and = const * (complex factor) * R1,
  R1 anti-self-conjugate (one real equation), 342 terms, dilation weight 8, stage 5 (lambda''', gamma_3'').
- 01:40 Hidden conditions (t6_hidden.py): (Delta^k Th)_{p,0} and (Delta^k Dn)_{p,0} have actual stage p+4+k (nominal
  p+4+2k) and are linear in their top-stage jets. Sizes: T^1_1 1136 terms, T^2_1 4357, T^1_3 4071.
- 01:45 Killing trick (linesys.Ring kill=True): generators of actual stage <= L computed in the ring of jets of stage <= L
  (series carried to stage 2L-5); verified equal to the full computation at L = 7 (t9_killcheck.py).
- 01:50 Ranks at random lower jets, complexified, mod p (t7_ranks.py): stage 5: 6 unknowns, rank 3 (gamma_5, gammabar_5, R1);
  stage 6: 6 unknowns, 8 equations, rank 5, augmented rank 6: INCONSISTENT at random stage-5 jets => hidden lower-stage ODEs.
- 02:00 Real variables (realvars.py): lambda = k + ih; u_c on l = 1 - ia; W = 2kg (Om00 = 2ikg); V00 = -2gk(a+i);
  24 gamma_3 = (-5k^2-3h^2+3k'-2ga) + i(2g-6kh+h'). R1 -> g * (42 terms), linear in a'' only (no k''', h''', g'').
  Strain: r = h - ka - a(2h^2-k')/k - (1+a^2)g/(2k) (= M24 Lemma Phi's), t = a' + h - ka,
  4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g. R1 <=> 2k^2 g s' = S1(k,h,g,a,s; k',h',g'; k'') (48 terms; t12_R1s.py, t15_CaCb.py).
- 02:20 Stage 6 (t13_stage6.py, t14, t15, t16): after eliminating gamma_5 (pivot -120 V00) and converting:
  T11 := (Delta Th)_10 -> two real equations in (a''', g''') only; D11 := (Delta Dn)_10 -> two real equations in (k'''', a''', g''').
  Coefficients: dT11/dg3 = -8 s a (1+a^2) g k^4 * (1, -a); dD11/dk4 = -32 (1+a^2) g h a k^4 * (2a, 1-a^2).
  a T11_re + T11_im =: C_a = (1+a^2) g * CA, CA 911 terms, linear in (k3, h3, g2):
     dCA/dh3 = -32 (1+a^2) h a^2 k^5,  dCA/dk3 = -8a(1+a^2)k^3 (9k^3a + 8kh^2a + 2kga^2 + 8k^2h - 8kk'a + 3hga), dCA/dg2 = 2k^2 * (48 terms).
  The k4-free combination of D11, after eliminating g3 with T11, is s a^2 (1+a^2)^2 g^2 k^4 * CA: no second condition.
  Saved: runs/stage6_real.pkl, runs/stage6_phase.pkl, runs/stage5_conditions.pkl.
- 02:30 Generators through stage 9 computed in 14 s (largest D^4_1: 83k terms). Level count (n conditions at normal level n):
  level 3 = {g''', k'''', CA}; level 5 will give 5 functions on the 12-dim phase space, level 7 gives 7, ...
- 01:50 (real time) pjet.py: POINTWISE engine mod p (i in F_p), real line functions, stage-by-stage linear solves with constant
  pivots, conditions on core variables. Independent of the symbolic route (Taylor series in x instead of the derivation D).
  Cross-check: on a slice (k0=1, h0, a0, g0, s0 numeric; core k1,k2,k3,h1,h2,h3,g1,g2) the engine's a2 equals the symbolic
  R1 solution and its first condition (nominal stage 7) is proportional to the symbolic CA (t20_pjet_test.py). 
  NB nominal stage (X29's stage) of T^k_p is p+4+2k; actual stage p+4+k.
- 01:55 slice.py: generic slice to nominal stage L + msolve. Nominal stage 9 on a random slice: 7 variables, 7 conditions (running).
- 02:00 Generic slice seed 1 (p = 65521; k0 = 1, random h0, a0, g0, s0; ALL of k1,k2,k3,h1,h2,g1,g2 free, h3 from CA):
  nominal stage 9: 7 conditions (degree 8, ~330 terms each, quadratic in (k3, g2)); nominal stage 10: 19 conditions (deg <= 10);
  msolve: UNIT ideal at nominal stage 10 (141 s). runs/slice_seed1_L10.txt, runs/slice_L10.ms. [CLAIM, exact mod p]
  So in these variables the pointwise statement (P) is a 4-parameter family (h0, a0, g0, s0) of 7-variable systems.
- 02:05 Zero-strain branch on a slice (slice_s0.py; k0=1, h0=6, a0=20, g0=29 numeric; a(x) from (E0) with s = 0; all other
  jets free): engine to nominal stage 9 in 0.4 s; BOTH targets U_re, U_im (U := c_1 (u_c)'' = -i a'' + 2 i lam a' + (lam^2-lam')(1-ia);
  U = 0 <=> u restricted to l affine in x) lie in the radical of the stage-9 ideal (msolve Rabinowitsch: [1], 2-3 s each;
  vars k1,h1,k2,h2,k3,k4,k5,tt). This is (B) on a 2-parameter family of M22's slices (r and W free). [CLAIM mod 65521]
  At s = 0: S1|s=0 = (8kh+g) k [2a k'' - (1+a^2) g'] + ..., T11 loses g''' (its coefficient is s*...).
- 02:08 pjet2.py: parametric engine (parameters symbolic, unit pivots via inverse variables z_j f_j = 1). With ONE parameter (g0)
  symbolic the zero-strain stage-9 system has 24 conditions up to 3900 terms, degree 19 in g0; msolve did not finish in 4 min
  (killed). Plain parametric Groebner does not scale; plan: line-wise sub-branching (U_re == 0 or not), then smaller systems.
- 02:12 EXACT-SOLUTION CHECK (t24_exact_check.py): axisymmetric stellarator-symmetric vacuum field chi = 2 atan2(y,x) + f(R,z)
  (f a harmonic quintic polynomial odd in z), Killing witness: a equals X f_z/d (direction of u), s = 0, S1 = 0, CA = 0, U = 0,
  all exactly (sympy rationals). Confirms the dictionary (lambda, gamma_3) <-> (k,h,a,g), the strain formula, R1 and CA.
- 02:15 theorem.md (Lemma 1, Prop. 2, Lemma 3, Prop. 4, Prop. 5, branches, verification). Pivots of gamma_(n+4): -(n+4)(n+3)(n+2)(n+1) V00
  for n = 1, 3, 5 (t27_pivots.py). S1 displayed in collected form (t28_show_S1.py).
- 02:20 Branch g = 0 (slice_g0.py): no pivots (V00 = 0), equations nonlinear in gamma_5; 19 variables, msolve timeouts. Dropped.
- 02:25 Zero-strain slice with levels <= 3 only (max_level option): at nominal stage 9 U is NOT in the radical (816-element basis);
  nominal stage 10: msolve crashed (rc -11). So level 5 is used at stage 9; whether levels <= 3 alone suffice later is open.
- 02:28 Structure on the zero-strain slice (t26_s0a_struct.py): with u1 := 2k U_re as coordinate instead of h', the three stage-7
  conditions are c_i = u1 A_i(k') k''' + B_i h'' + C_i and vanish on {u1 = 0, D u1 = 0}; k''' is free on the symmetric locus.
- 02:30 Umbilic line h = 0 (slice_h0.py, par_h0.py): random (a0, g0, s0): unit at nominal stage 9 in 0.1 s (7 vars, 22 conds);
  with s0 symbolic (a0 = 6, g0 = 20): unit with guard s0 != 0 (3.9 s). All three symbolic: running (2.6 GB).
- 02:33 pjet2.py: formal-fraction engine (canon), automatic guards (new units = factors of non-unit pivots; each is a sub-branch).
  Sub-branch S.a (zero strain, U_re != 0) on a numeric slice: with 5 automatic guards everything is eliminated down to
  (k', u1, k''): 1 condition at nominal stage 8 (252 terms), 11 at stage 9; unit ideal (2.9 s). Guards: pivot of k''' (linear
  in k'), a quartic (k', u1, k''; linear in k''), two polynomials k' u1 + c u1 + c', one more linear in k'.
- 02:35 Generic sweep started (sweep_generic.sh, seeds 2-9, primes 65521 and 32009, nominal stage 10, cores 18-19).
  First result: seed 2 (h0=29, a0=29, g0=3, s0=4): unit, 165 s.
- 02:40 (after an API interruption; orchestrator asked to continue) State: sweep_generic.sh still running (4 of 16 slices
  done, all unit at nominal stage 10). Finished meanwhile:
  * par_h0.py with ALL THREE parameters (a0, g0, s0) symbolic, p = 65521: engine 347 s, 22 conditions (up to 17263 terms,
    degree 34) in 11 variables; msolve died with rc -11 after 253 s. CAUSE (probable): msolve was started from inside
    `swarm/sw run`, i.e. under `ulimit -v 3 GB` (M24's note: msolve must not run under ulimit -v). Same for the rc -11 of the
    level-<=3 test at stage 10. To redo from the plain shell (taskset + timeout).
  * slice_s0a.py --sym g0 (zero strain, U_re != 0, one symbolic parameter, automatic guards): after nominal stage 8 ONE
    condition in (k', u1, k''; g0) (3821 terms, degree 25); stage 9 ran out of memory (3 GB). Guards met: pivot of k'''
    (k' + c1 g0 + c2), a 63-term polynomial in (k', k'', g0, u1), three more of degree 2-3.
  * cluster/gen_line.py written (standalone generator for the orchestrator: generic / umbilic / zerostrain with symbolic
    parameters, prints EXPORTED); not yet tested.
- 02:55 msolve on the 3-parameter umbilic input from the plain shell: above 5 GB after 714 s (killed by the watchdog of
  msrun.sh). So U3 goes to the cluster (cluster/README.md); locally: the three coordinate planes (two parameters symbolic)
  at two primes (queueA.sh, log runs/queueA.txt), then the generic branch with s0 symbolic (input generated in 75 s:
  9 variables, 22 equations, 0.8 MB).
- 02:55 Levels <= 3 alone do NOT decide the umbilic line at nominal stages 8-10 (slice_h0.py --maxlevel 3: non-unit): the level-5
  conditions are used. Umbilic equations over Q (t31_umbilic_sym.py): S1|h=0 has 18 terms; T11, D11 at h = 0 are linear in
  (g''', k''', g''); three g'''-free combinations (CA, T11_re + D11_re, 2 T11_re + a D11_im) are linear in (k''', g'').
- 02:57 Zero strain AND umbilic (slice_s0h0.py): U_re = k^2 - k' there; both targets in the radical at nominal stage 9 (0.0 s).
  With (a0, g0) both symbolic: input generated (137 s, 9 variables, 1.2 MB per target); msolve running.
- 03:00 theorem.md: Theorem L added (line form: (P_G) + (U) + (S) => Killing; proved implication). cluster/README.md,
  cluster/gen_line.py (tested on small cases: [1] as expected), slice_branch.py (branch slices), msrun.sh (msolve outside ulimit).
- 03:00 ORCH: cluster ASK submitted: U3 (65521, 32009), G1 (s0 / h0 / a0 / g0 symbolic, --pars 5,7,11,13, L = 10), Z1 (g0 / h0 / a0
  symbolic, --pars 6,20,29), Z3 (h0,a0,g0), G2 (a0,s0). Generators: 2 cores / 32 GB; msolve -g 2, 16 cores / 128 GB, no ulimit,
  up to 24 h, preemptable. Answers will be messaged. ORCH also reports (other lanes' jobs): R(9) (h,r)-plane and B(9) axis
  plane a = 0 have only complex exceptional points (4h^2 + k^2 = 0); X30 generic all-eta unit at two primes.
- 03:00 Zero strain with 8kh + g = 0 along the line (slice_branch.py --strain0 1 --e0 1): both targets in the radical (5 variables,
  0.1 s). With (h0, a0) symbolic the generator ran out of memory at stage 9 (3 GB): there R1 reads (5k^2+4h^2+ga-4k') U_re = 0,
  not used by the engine as a pivot. gen_line.py has the options --umbilic 1 and --e0 1 for these two sub-branches.
- 03:05 Sub-branch zero strain AND umbilic (s = 0, h = 0 on l): levels 1 and 3 ALONE give U in the radical at nominal stage 8
  (slice_branch.py --strain0 1 --h0 1 --maxlevel 3 --L 8; not at stage 7). So this sub-branch can be done over Q with the small
  symbolic polynomials: q_s0h0b.py eliminates g', g'', g''' with Z1 = S1|(h=0,s=0) and its derivatives (pivot (1+a^2) g) and
  writes 8 polynomials (240-815 terms) in (k', k'', k''', k''''; a, g) for Singular over Q (Rabinowitsch for U_re = k^2 - k'
  and U_im, saturation by a g (1+a^2)); running (runs/q_s0h0b.sing -> runs/q_s0h0b.txt). The symmetric solutions of this
  sub-branch are X17's family chi = d phi + c asinh(z/R) (no free function: a is constant, g/k^2 a function of a).
- 03:05 Dimension count for (P_G) (to state it correctly): at nominal stage 9 the generic slice system is 5 equations in 7 unknowns
  (fibres of dimension 2 over the 4-dim parameter space); stage 10 adds the derivatives, and the fibre is empty for generic
  parameters; the exceptional parameter set at stage 10 is expected to have codimension about 3 (a curve), so the pointwise
  statement for ALL parameters should be made at nominal stage 11 (as X29 did), where it is expected to be empty.
  1- and 2-parameter runs at stage 10 cannot see such a curve.
- 03:15 END-TO-END CHECK of the engine on an exact solution (t32_engine_on_exact.py, modular power series; the sympy version was
  too slow): for chi = 2 atan2(y,x) + harmonic quintic (Killing witness), with all jets of (k,h,a,g) taken from the solution,
  the engine solves gamma_5..gamma_11 and EVERY other Taylor coefficient of T and D vanishes at nominal stages 5..11
  (normal levels 1, 3, 5, 7); in zero-strain mode the 3 / 8 / 22 conditions of stages 7 / 8 / 9 vanish at the solution's jets and
  the solved jets reproduce it. ALL OK. So the engine produces no spurious equation on an actual solution.
- 03:15 Sub-branch s = 0, h = 0 over Q by hand (q_s0h0c.py): the four stage-7 conditions are P_i = A_i k''' + B_i; A(T11_re) and
  A(T11_im) are divisible by (k' - k^2) = -U_re; minor(T11_re, T11_im) = 64 a (k'-1) [164 terms] g^4 (1+a^2)^5 (k = 1).
  Singular over Q on the 8-polynomial system (parameters a, g as variables): running since 03:04.
- 03:17 BRANCH SWEEP (sweep_branches.sh, runs/sweep_branches.txt): 10 random slices x 2 primes (65521, 32009) for each of
  S (zero strain), U (umbilic, s != 0), S+h=0, S+(8kh+g=0), nominal stage 9: all 80 runs positive (U_re, U_im in the radical:
  60/60; unit ideal for U: 20/20).
- 03:17 Zero strain with levels <= 3 only: U_re NOT in the radical at nominal stage 10 either (605-element basis; msolve outside
  ulimit, 201 s). Stage 11 running. So (S) genuinely uses level 5.
- 03:18 Umbilic with automatic guards (par_h0g.py, numeric slice): reduces to (k', k'', g'): 1 condition at stage 8 (230 terms),
  11 at stage 9, unit; 4 guards (two of them of degree 2-3 in (k', k'', g'), two linear in k').
- 03:28 Umbilic plane (a0, s0) symbolic: msolve no answer in 1500 s (2.5 GB); queueA stopped (the cluster has U3).
  Sub-branch s = 0, h = 0 with (a, g) symbolic, levels <= 3 at stage 8 (q_s0h0b/d): msolve mod p no answer in 600 s (1.6 GB);
  Singular over Q still running. Structure (exact over Q, q_s0h0c.py, q_s0h0e.py, q_s0h0f.py): on k' = k^2 (U_re = 0) all eight
  level-3 polynomials AND U_im vanish identically (symmetric family, two parameters (a, g)); for k' != k^2 the resultants in k''
  of the stage-7 minors have the common factor R1196(k'; a, g) (1196 terms): non-symmetric stage-7 jets exist over every (a, g)
  and must be killed by the derivative conditions (stage 8 on slices). So with symbolic parameters a higher stage may be needed.
- 03:28 CAVEAT added to cluster/README.md: with symbolic parameters a non-unit answer at the slice stage is possible (exceptional
  parameter sets); then rerun one stage higher. theorem.md / result.md: the dimension count for (P_G) is stated as a crude
  count, not a claim.
- 03:28 More exact checks: t33_strain_check.py (Lemma 3 with non-zero strain against Cartesian: W = 2kg b^6, u_c c_1 = 1 - ia,
  b S_u(e_x, e_perp) = -s), t34_level1_geometric.py (principal ODE = e_perp.(F' Hess_perp W - W' Hess_perp F) u0 = 0; the
  e_par component vanishes modulo T_10).
- 03:36 Umbilic line over Q (t35_umbilic_det.py): the three g'''-free combinations of T11, D11 at h = 0 are linear in (k''', g'') and
  their 3x3 determinant vanishes identically: level 3 gives no hidden ODE on an umbilic line (phase space (k,k',k'',g,g',a,s));
  everything is decided by level 5. With automatic guards and s symbolic (par_h0g.py --sym s0): reduced to (k', k'', g'; s),
  11 conditions (<= 3774 terms), msolve [1] in seconds; (a, s) symbolic: running.
- 03:36 Zero strain, non-symmetric sub-branch with guard saturation and levels <= 3 only (slice_s0a.py --maxlevel 3): NOT unit at
  nominal stage 9 (3 conditions in (k', u1, k''); msolve 279 s): level 5 is needed for (S) also after saturation.
- 03:36 X29's open POINTWISE umbilic slice (a,h,k,r,t) = (1,0,1,1,1), W = 2g free, i.e. h = 0 at the point only, k' = 2 + g:
  unit at nominal stage 10 for W = 10 (msolve 5 s, 5 variables); sweep over W in {2,4,6,10,14,22,-6,-10,-4,-14} at two primes
  running (sweep_umbpt.sh -> runs/sweep_umbpt.txt); W symbolic: par_umbpt.py running.
- 03:36 Stopped for memory: generic branch with s symbolic (msolve 3.35 GB after 18 CPU-min, no answer; cluster job G1a);
  Singular over Q for s = 0, h = 0 gave no answer in 1500 s.
- 03:40 GENERIC SWEEP COMPLETE: 8 random (h0, a0, g0, s0) x primes 65521, 32009 (+ seed 1 at 65521): 17/17 unit at nominal
  stage 10 (165-384 s each). runs/sweep_generic_L10.txt.
- 03:40 X29's pointwise umbilic slice (1,0,1,1,1): unit at nominal stage 10 for W in {2,4,6,10,14,22,-4,-6,-10,-14} at both
  primes (20/20; runs/sweep_umbpt.txt); NOT unit at nominal stage 9 (403-element basis). W symbolic (par_umbpt.py): stage 9
  generated in 70 s, stage 10 exceeds 3 GB; guards met: g0 + 1 (W = -2, X29's special value) and two more linear factors in g0.
  Added as cluster job UP.
- 03:45 Axis-type points (a = 0; slice.py --pars 3,0,5,7): the engine reduces to (k', h', k'', g', g''); NOT unit at nominal stage 9
  (246-element basis), unit at stage 10 (5 s). With s symbolic (par_pt.py --a0 0, automatic parameter guards s, 2h + s):
  generated in 110 s (7 variables, 21 equations); msolve running. Cluster job AX (h, g, s all symbolic) added to the README.
- 03:45 Umbilic with automatic guards and (a, s) symbolic: one condition at stage 8 (13289 terms, degree 29), stage 9 exceeds 3 GB.
- 03:45 Extra generic slices with prescribed parameters (sweep_generic2.sh): (1,1,1,1) and (1,-1,2,-1) unit; three more running.
- 03:50 AXIS-TYPE LINE: a = 0, (h, g) = (3, 5), s SYMBOLIC (par_pt.py --a0 0): unit at nominal stage 10 mod 65521 (msolve 191 s,
  650 MB; 7 variables, 21 equations) with the parameter guards s and s + 2h; the guard value s = -2h = -6 checked separately
  on the numeric slice (unit, 5 s). So for (h, g) = (3, 5) there is no axis-type jet with s != 0 (X29 had the analogous line
  (h, k, r) = (1, 1, 2) at stage 11). Two parameters (g, s) symbolic: generation running.
- 03:52 Axis-type, two parameters (g, s) symbolic, h = 3 (par_pt.py --a0 0 --g0 sym --s0 sym): stage 9 in 171 s (8 conditions),
  stage 10 exceeds 3 GB in the generator: cluster job AX. The parameter guard of g''' is s + 2h (checked: h = 2 gives s + 4,
  and it does not involve g), the second one is s.
- 03:53 Axis-type point with ZERO STRAIN AT THE POINT (t36_axis_s0.py: a0 = 0, s0 = 0, a' from (E0), everything else free; no
  line condition): the conditions alone are consistent (3-element basis), and s'(x0), U_re(x0), U_im(x0) lie in the radical at
  nominal stage 10: (h, g) = (3, 5) at 65521 (also at stage 11), and (2, 7), (-4, 11), (5, -3), (1, 1) at 65521 and 32009
  (9/9 slices, 2-5 s each). So on these slices an axis crossing has s = s' = 0 and U = 0 (CLAIM, mod p; for (3, 5) the first
  part, s = 0, is the symbolic-s run above). This is M24's (B) at axis-type points in M25's variables (ORCH reported B(9) on the
  axis plane decided parametrically elsewhere); consistency check of the engine at a point where both level-3 pivots
  (s a for g''', h a for k'''') vanish.
- 03:54 sweep_generic2.sh finished: the five prescribed generic slices (1,1,1,1), (1,-1,2,-1), (-2,3,-1,1/2), (1/2,2,-3,1),
  (3,1,-2,-5) are all unit at nominal stage 10 (p = 65521). Generic slices in total: 22/22. runs/ tidied (regenerable msolve
  inputs and outputs deleted; logs and pickles kept).
