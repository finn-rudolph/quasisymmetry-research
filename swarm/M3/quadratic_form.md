# M3: the near-axis obstruction for nearly circular axes (Lyapunov-Schmidt form)

Everything numerical uses P2's near-axis system (`swarm/P2/nae.py`, problem P_N: Boozer coordinates, Cartesian
unknowns in the frame rotating with phi, B = B(r, theta) with constant coefficients; P_N = quasisymmetry through
order N-1 in the Garren-Boozer sense, so "fourth order" = P_5). Normalisation as in P2: B0 = 1, G0 frozen (scale),
p'(0) frozen unless stated; residual norm = P2's (root of the summed mean squares of all equations).

## 1. Setting

R_N : X -> Y is a polynomial map (the P_N residual). The phi-translation (with rotation about z) is a circle action
on X and Y under which R_N is equivariant; its fixed points are the axisymmetric configurations. At an
axisymmetric solution z0 (set A_N, a manifold of dimension 21, 28, 31 for N = 4, 5, 6 with G0, p'(0) frozen;
P2's count) the linearisation splits by toroidal mode: J = DR(z0) = sum_m J_m.

A family z(eps) = z0 + eps z1 + eps^2 z2 + ... with axis non-circularity eps in mode n (P2's normalisation: radial
cos(n phi) axis coefficient = eps in the rotating frame):

- order eps:   J_n z1 = 0 with z1 having a nonzero axis part.
- order eps^2: J z2 + R''(z0)[z1, z1]/2 = 0, which has components at modes 0 and 2n only.

## 2. Linear order: bifurcation locus

Mode-n kernel at a generic z0 in A_5: one complex "dangling" direction (top-order coefficients of P_N, zero axis
part); QS cokernel 4 complex (P2). So at a generic base the axis is rigid at linear order: the least residual with
axis amplitude eps is s_n(z0) eps + O(eps^2), with the slope s_n > 0 (0.61 at P2's generic seed, n = 2).
A base admits a first-order non-circular deformation iff z0 lies in

  B_n = { z0 in A_N : ker J_n(z0) has a vector with nonzero axis part },

a rank-drop locus of real codimension 2 (coker + 1) = 4, 10, 18 for N = 4, 5, 6 (P2's count; for P_5 confirmed
here as the rank of the bordered system, see NOTES).

**B_n is not empty at fourth order (numerical).** From the polished axisymmetric part of P2's family point
(eps = 0.025) the bordered system {R_axi(z0) = 0, J_n(z0) v = 0, axis(v) = 1} converges to |F| = 2.1e-14
(`bifseed.py`, `bif_N5_n2_a.pkl`): P_5, n = 2, iota0 = 0.2158, etabar = -0.7016, I_2 = 0.269, p'(0) = 0.143,
|v| = 38.8; all constants O(1). At this point ker J_2 is 4-dimensional (real): the dangling pair and v with its
phase-rotated copy.

## 3. Second order: the quadratic obstruction

With z1 = a v + (dangling), a in C, the mode-2n part of R''[z1, z1]/2 is a^2 R''[v, v]/2 (the dangling part does not
contribute: R''[d, d] = 0 and R''[v, d] lies in the range, checked numerically). The mode-0 part is absorbed by the
axisymmetric constants (J_0 is onto there; residual after absorption 3e-13). Hence

  min |R(z0 + eps z1 + eps^2 z2)| = eps^2 |o(z0)| + O(eps^3),   o(z0) = Pi_coker(J_2n) R''(z0)[v, v]/2,

o in coker J_2n = C^4 at P_5 (C^8 at P_6). In terms of left null vectors w_1..w_4 of J_2n:
o_i = <w_i, R''(z0)[v, v]>/2 (Lyapunov-Schmidt / Melnikov form). The "quadratic form in the non-circularity" is
therefore of rank one in the amplitude: Q(a) = a^2 o(z0); it vanishes iff o(z0) = 0.

**Check against P2.** At the seed of section 2: |o| = 0.0956 (`quad.py`), all of it in harmonic j = 2 (mode 4).
P2's family: 0.0987, 0.1022, 0.1017 at eps = .025, .05, .1 (min residual / eps^2), iota0 -> 0.216. So P2's floor
0.10 eps^2 is this second-order obstruction, at (a point near) this bifurcation seed.

## 4. Can o vanish? (in progress)

Count (heuristic, with P2's dimensions; gauge orbits theta-shift and z-translation subtract from both sides):

    N    dim A_N   codim B_n   dim B_n   conditions o = 0   expected dim {o = 0} in B_n
    4    21        4           17        2                  15
    5    28        10          18        8                  10
    6    31        18          13        16                 < 0  (o != 0 on all of B_n generically)

So at fourth order (P_5) the quadratic form may vanish on special bases (then the floor is O(eps^3)); at fifth order
(P_6) it should not. Next order for P_5 (Lyapunov-Schmidt with the circle symmetry: the reduced equations at mode
jn are a^j h_j(|a|^2, z0), h_j in C^4): h_1 (10 real) + h_2 (8) + h_3 (8) = 26 <= 28, + h_4 (8) = 34 > 28:
by count a nearly circular axis can satisfy P_5 at best to O(eps^4).
