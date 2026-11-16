# M25 notes: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

**Status (16 Nov, start):** reading done (README, MISSION, referee X27/X29/M22/M24/M21/X15, M24 theorem/result/NOTES,
M22 theorem, X29 result, M20 theorem). Building the line machinery. No result yet.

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
