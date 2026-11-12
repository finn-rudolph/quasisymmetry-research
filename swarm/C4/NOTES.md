# C4 NOTES (symmetry field first)

Status (round 2, 11-12): foundation lemmas verified by hand; first rigidity count for STRONG quasisymmetry
without force balance done (numerical, N=8). Next: certify, then look for the special direction fields b
with V(b) larger than Killing.

## Conventions
u = (C B + grad p x B)/B^2, J = curl B = -u - D B, S = sym(grad u), B x u = grad p.

## Lemmas (proved by hand, short)
L1. L_u B^flat = i_u dB^flat + d(u.B) = (J x u) + grad C = (C' - D) grad p ; and L_u B^flat = 2 S B + [u,B]^flat
    with [u,B] = 0. Hence S B = (C'-D)/2 grad p.   (README starred fact: TRUE.)
    Check on axisymmetric GS field: u = -p'(psi) xi, C = -F p', D = -F' (per unit psi), both sides = -F p''/2 grad psi.
L2. (relabelling) For any k(p), u~ = k u is again a symmetry field (div-free, commutes with B, u~.grad|B| = 0),
    and S~ B = [k (C'-D) + k' C]/2 grad p. So if C != 0, k = exp(int (D-C')/C dp) gives S~ B = 0:
    weak QS + MHS  ==>  strong QS (Burby et al. definition) for the rescaled field u~, flux label psi with
    dpsi = k dp, C~ = k C, and J = lambda u~ + C~'(psi) B with lambda = -dp/dpsi a FLUX FUNCTION.
    If the u-orbits are closed with period T(p), k = T (README: D = (C T)'/T).
L3. Strong QS alone (no force balance), with C = u.B a flux function: J = lambda u + C'(psi) B with lambda
    u-invariant; J x B = -lambda grad psi. MHS is exactly the ONE extra scalar condition B.grad(lambda) = 0.
    (Lagrangian form: x(psi,s,t), x_s = u, x_t = B, det = 1, x_t.x_t = E(psi,t), x_t.x_s = C(psi),
    x_t.x_psi = W(psi,t); lambda = W_t - E_psi. Four equations for three unknowns already without MHS.)
L4. Consequences of strong QS: the flow Phi_s of u preserves B, B^flat, volume, hence b, b^flat, curl b,
    div b, b.curl b, the curvature one-form kappa^flat = i_b d b^flat (not |kappa|: u.grad|kappa|^2 = -2 kappa.S.kappa),
    and J. S restricted to the surface normal n: S_nn = -u.grad ln|grad psi| = -S_tautau (tau = b x n).
    So u is Killing iff |grad psi| is u-invariant AND S_ntau = 0.
L5. If u and a Killing field xi are both symmetries (independent on a surface) then |B| is constant on the
    surface (isodynamic). So a non-isodynamic non-Killing solution has no Euclidean symmetry at all.

## Dead ends
D1. u = Omega(psi) x  (Killing on each flux surface, generator depending on the surface: differential
    rotation about varying axes / varying pitch). div u = 0 needs each surface invariant under Omega(psi) and
    Omega'(psi): Omega' prop Omega (then u = k(psi) xi, trivial) or the surfaces are spheres / circular cylinders /
    planes. On spheres the kernel of S is the tangential part of omega'(r), invariant under rotation about
    omega(r) only if omega' || omega. Dead (by hand).
D2. Straight field lines: force balance gives grad(p + B^2/2) || b. Either b.grad B = 0 (isodynamic, the sheared
    pinch class) or b is a normal congruence of parallel surfaces with P - p = A/((1-k1 d)^2 (1-k2 d)^2), which
    needs constant principal curvatures and then grad p = 0. Dead (by hand).

## Result R1 (numerical, N = 8; file linV.py)
Linearisation of strong QS (div B = div u = 0, [u,B] = 0, S_u B = 0; NO force balance) at a Killing seed (B0, xi):
delta u = v must lie in V(B0) = { v : div v = 0, S_v B0 = 0 } (4 linear first-order equations, 3 unknowns; only
the direction of B0 matters), and conversely every such v extends. Formal solution counts d(K) (K-jets, prolonged
to N = 8, SVD gaps 1e-5 vs 1e-15):
  axisymmetric B0 ~ xi x grad Psi + C xi, generic Psi(s,z), C(s,z):  d = 6 for K = 1..6  (Killing only)
  same with C const:                                                d = 6
  same with C = 0 (poloidal field):                                 d = 7, 9, 10, 11, 12, 13 (K=1..6): the
        k(psi) xi family (one function of one variable) plus ONE extra (cf. ppoloidal.py)
  helical generic, translation generic:                             d = 6
So: strong quasisymmetry is infinitesimally rigid at generic Killing-symmetric fields even WITHOUT force
balance. Non-Killing admissible u cannot be reached by first-order perturbation of a Killing one (C != 0).

## Result R2 (SYMBOLIC, exact; file verify_families.py): explicit NON-KILLING strong quasisymmetries
(admissible u in the sense of Burby et al. 2024; no force balance), |B| varying on the surfaces, arbitrary functions:
  P1' : chi = x - Gam(y), psi = z - f(chi), B = k(psi)(Gam'(y),1,0), u = (1,0,f'(chi)).
  P1  : chi = Phi(r) - theta, psi = z - f(chi), B = k(psi) zhat x grad chi, u = (-y, x, -f'(chi)).
  P2  : eta = z - Lam(r), psi = theta - K(eta), B = F(psi)(e_r + Lam'(r) zhat)/r, u = zhat + K'(eta)(-y,x,0).
All of div B, div u, [u,B], S_u B, u.grad psi, B.grad psi, u.grad|B|^2 vanish identically; S_u != 0.
(The script prints "False" for the all-zero flag because of a Matrix type comparison; the printed residuals are 0.)
Mechanism ("Killing shear"): Psi = exp(k zeta), zeta Killing, k zeta-invariant, preserves (volume, B0, B0^flat)
iff zeta.B0 = 0 and B0.grad k = 0; apply to a xi-symmetric B0, u = Psi_* xi. Needs the DIRECTION field b0 invariant
under two Killing fields xi, zeta with zeta perp b0: b0 = b0(r) (rotation+translation about one axis) or b0(x).
Not toroidal: field lines are helices/spirals/planar translates; flux surfaces are graphs or helicoids.
Force balance: P1' has (J x B) x grad psi = -k^2 Gam''(Gam',1,0): needs Gam''=0, straight lines. Dead for MHS.

## Result R3 (numerical, in progress; lin_strongqs.py): linearised strong QS at P1' vs Killing control.
N=7: Killing control has second differences 2 (two functions of two variables, as expected: psi(R,Z), C(R,Z)).
P1' at N=7 not converged in N (first differences 10,12,12,11,9); rerun at N=9..11.

## Next
- Certify R1 in exact arithmetic (rational seed, sympy/modular rank).
- Characterise direction fields b with V(b) strictly larger than Killing (necessary for any non-Killing u,
  since u itself is in V(b)). Known members: constant b (V infinite), poloidal axisymmetric, sheared pinch.
- Nonlinear jet search on the Burby system (strong QS, no MHS) from random starts: does it only find
  Killing / isodynamic / straight-line solutions?
