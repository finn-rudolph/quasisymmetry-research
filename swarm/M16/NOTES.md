# M16 NOTES (vacuum class (b): formal jets away from symmetry; near-axis tower about a 3D axis)

Status: R1 started 14 Nov 14:45. Setting up the formal system and solvers.

## Formulation (R1, derivation by hand; to be checked numerically)
Vacuum B = grad chi, chi harmonic, weak QS u with div u = 0, [u,B] = 0, u(F) = 0, B x u = grad psi.
Class (b) needs C = u.B = c(psi) != 0 (L4 H2v); normalise c = 1. Then L_u B^flat = d(u.B) = 0, so S_u B = 0 and
u(F) = 2 B^T S_u B = 0 follow. Class (b) local system (the WITNESS form, bilinear):
    Laplace chi = 0,  div u = 0,  [u, grad chi] = Hess(chi) u - (grad u) grad chi = 0,  u . grad chi = 1.
Equivalent chi-only form (u = e/W, e = grad F x grad G, W = e.B = det(gF, gG, g chi)):
    T := det(gF, gG, gH) = 0  and  Q := det(gF, gG, gW) = 0  (Q = 0 <=> div u = 0 <=> C constant on flux surfaces;
    [u,B] = 0 is automatic once T = 0). Symbols: sigma_T = 2(e.xi)(B.xi)^3, sigma_Q = 2(e.xi)(B.xi)^2((B x gF).xi):
    characteristic scheme on the null cone has degree 8 (T alone) / 6 (T and Q); symmetric solutions use 2 per degree.
Levels for exact elimination (bilinear form): chi_k -> k, u_k -> k+1; every bilinear monomial of an equation at
degree d has level sum d+3, so stage L (top level L) is affine in the levels > L/2 (as in M2).
