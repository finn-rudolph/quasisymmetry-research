# M25 notes: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

**Status (16 Nov, 01:55; earlier log times below are approximate, about 40 min too late):** the line system is explicit, validated, and reduced to real line functions (k, h, a, g; strain s).
Found (exact, symbolic over Q): (E0) a' = N1/(2k) [definition of s]; (E1) s' = S1/(2 k^2 g), S1 = 48 terms [the principal
stage-5 ODE R1]; stage 6 (level-3 hidden conditions (Delta T)_10, (Delta D)_10) gives exactly: g''' determined (pivot s a),
k'''' determined (pivot h a), and ONE new stage-5 ODE CA (911 terms, linear in k''', h''', g''); the two candidates agree
(C_b = s a^2 (...) CA). Generic phase space: (k,k',k'',k''',h,h',h'',g,g',g'',a,s), 12-dim (h''' from CA). Next: stage 7+
conditions as functions on this phase space; slices mod p; branches s = 0, g = 0.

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
