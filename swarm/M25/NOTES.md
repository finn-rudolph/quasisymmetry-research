# M25 notes: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

**Status (16 Nov, 01:50):** line machinery built and validated (linesys.py, tower.py). The line system is explicit:
polynomial ODEs in lambda = c_1'/c_1, gamma_3, gamma_5, ... (all small: <= 26k terms through normal level 7).
Structure found so far (exact symbolic): T at w^n determines gamma_(n+4); D_10 + (lambda+lambdabar) T_10 = (factor) * R1 with
R1 ONE real ODE of stage 5 (342 terms); hidden conditions (Delta^k T)_{p,0}, (Delta^k D)_{p,0} have stage p+4+k.
Stage 6 is overdetermined: new compatibility conditions of stage <= 5 (being extracted).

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
