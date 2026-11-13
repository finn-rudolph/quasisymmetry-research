# P2: exact identities (all proved here; short proofs)

Setting: MHS equilibrium, J = curl B, J x B = grad p, div B = 0, nested tori psi = const, grad p != 0,
quasisymmetric in the two-term sense with symmetry field u: B x u = grad p, div u = 0, u.grad|B| = 0.

## I1. Normal form of the system (verifies the starred Shared facts)

(a) J has no grad p component and J x B = grad p, B x u = grad p give J = -u - D B for a function D.
    u.grad|B| = 0 and [u,B] = 0 give L_u B^flat = d(u.B) + i_u dB^flat = C' dp + (J x u)^flat = (C' - D) dp. Since
    L_u B^flat = (L_u g)(B,.) + g([u,B],.) = 2 S B, we get S B = (C'-D) grad p / 2.       [Shared fact, correct]
(b) Relabel: psi = psi(p), u~ = psi'(p) u (so B x u~ = grad psi, u~.B = C~ = psi' C). Then
    L_{u~} B^flat = psi'(C'-D) dp + C psi'' dp, which vanishes iff psi''/psi' = (D - C')/C. So wherever C != 0
    there is a flux label, unique up to an affine change, with
        L_u B^flat = 0,  S B = 0,  J = -p'(psi) u - C'(psi) B,   B x u = grad psi,  u.B = C(psi).      (N)
    Conversely (N) with div B = 0 implies div u = 0 (take the divergence of the J equation; p' != 0),
    [u,B] = 0 (curl of B x u = grad psi), force balance and u.grad|B|^2 = 0 (contract L_u B^flat = 0 with B).
    (N) is the direct generalisation of the Grad-Shafranov representation: for u = R e_phi it reads
    J = p' u + F' B up to orientation.
(c) Closed orbits. On a surface with irrational iota, u and B commute and are independent, so the torus is
    R^2/lattice in their flow coordinates (s,t). If the u-orbits were dense, |B| (u-invariant) would be constant
    on the surface. So if |B| varies on the surface the u-orbits are closed, with a period T(psi).
    d/dpsi of the loop integral of B^flat over a u-orbit is int d(B^flat)(X,u) ds = C' T (X any transversal with
    dpsi(X)=1, using i_J vol from (N)); the loop integral itself is C T. Hence C T' = 0: in the label of (b)
    the period is constant. [Shared fact D = (CT)'/T in the label p: follows by undoing (b).]
(d) On a regular axis (B != 0, grad psi = 0): u = C B/B^2 there, |B| = B_0 is constant along the axis
    (if C(0) != 0), and u has constant speed C_0/B_0. grad_perp |B| = |B| kappa != 0 forces the poloidal
    helicity M = 1 (a cos(M theta) variation of |B| at first order in the distance needs M = 1), so each
    u-orbit near the axis winds once toroidally and the flow of u is a free circle action on the solid torus.

## I2. Lagrangian (embedding) form

Coordinates (psi,s,t) with x_s = u, x_t = B (they commute), s periodic with period T. Then (N) is
equivalent to: a map x(psi,s,t) into R^3 with

    (1) x_t.x_t   = B^2(psi,t)        (independent of s: quasisymmetry)
    (2) x_t.x_s   = C(psi)
    (3) x_t.x_psi = W(psi,t),   W_t = d_psi(B^2) + p'(psi)     (force balance; equivalently x_tt = grad(p + B^2/2))
    (4) det(x_psi, x_t, x_s) = 1.

Proof: B^flat = B^2 dt + C ds + W dpsi; i_B d(B^flat) = (W_t - d_psi B^2) dpsi must be dp; (4) is B x u = grad psi.
The induced metric on a flux surface is B^2 dt^2 + 2C dt ds + E ds^2 with E = |u|^2, det = |grad psi|^2.
The only s-dependent metric components are g_ss = E, g_spsi, g_psipsi (with det g = 1).

## I3. Strain components

With e_1 = grad psi/|grad psi|, e_2 = e_1 x B/|B| (S B = 0, tr S = 0, so S = S_11(e_1e_1 - e_2e_2) + S_12(e_1e_2+e_2e_1)):

    S(u,u) = u.grad|u|^2 / 2,        S_11 = -S_22 = -(B^2 / 2|grad psi|^2) u.grad|u|^2,
    S(grad psi, u) = grad psi.grad|u|^2 / 4 - u.Hess(psi).u / 2,
    omega.grad psi = B.grad|u|^2        (omega = curl u).

Proofs: u.grad psi = 0 differentiated; |grad psi|^2 = B^2|u|^2 - C^2; 2 S u = grad|u|^2 + omega x u dotted with B.
Consequence: u is Killing iff |u| is constant along u-orbits and S_12 = 0. S_11 changes sign on every orbit.

## I4. Hyperbolic-plane picture

g_s = Phi_s^* g (Phi_s the flow of u) is a T-periodic family of flat metrics with g_s(B,.) = B^flat and
vol(g_s) = vol fixed. The quotient form q = g_s - B^flat B^flat / B^2 on TM/B has det q = 1/B^2: for each
u-orbit, s -> |B| q(s) is a closed loop in the hyperbolic plane SL(2)/SO(2), with hyperbolic speed 2|S|.
u is Killing iff all loops are points. The covariant acceleration of the loop is 2(u.grad S + [Omega,S])
(Jaumann rate of the strain); there is no sign or vanishing from first-order identities alone.
On the axis the loop is the Garren-Boozer ellipse w = (kappa/etabar)^2 (sigma + i) in the upper half plane,
so first-order quasisymmetry reads Im w(s) = kappa(s)^2/etabar^2.

## I5. What does NOT follow at low order (failed attempts, for the record)

- T:S = 0 for the Maxwell stress T (trivially true), Bochner identity int|S|^2 = bdry - (1/2) int u.Lap u
  (no sign), d^2/ds^2 det g_s (trivial), Gauss-Codazzi on one flux surface (3 equations for the 3 unknowns
  E, M, N: no constraint per surface). The obstruction is not visible in any identity of differential order
  <= 2 in u; this matches the report (hidden compatibility condition of high order) and Garren-Boozer
  (first-order near-axis solutions exist for every axis with kappa != 0).
- Topology: S restricted to B^perp is a section of a trivial complex line bundle on each flux torus (zero
  count 0) and on the axis; on a meridional disc the zero count is w + 2 with w the winding of S in the
  frame (grad psi, grad psi x B) on the boundary: zeros of S are forced only if w != -2. No contradiction.
