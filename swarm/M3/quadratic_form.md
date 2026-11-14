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

## 4. Validation

- `direct.py`: P2's own residual (NAE, nfp = 2, nf = 4, its grid) at z0 + eps V + eps^2 Z2 with Z2 the
  least-squares second-order correction: |R|/eps^2 = 2.19, .239, .116, .0981, .0958, .0958 at eps = 1e-3, 1e-4,
  3e-5, 1e-5, 3e-6, 1e-6, against Q = |o| = .0956. The bare series has a cubic term of about 2200 eps^3 (|v|^3 is
  large), so its eps^2 regime is eps < 1e-5. P2's finite-eps optima (all higher corrections free) give .099-.102.
- The structure (harmonic 0 absorbed, obstruction only in harmonic 2, dangling directions useless) matches P2's
  residual split by harmonic (floor in j = 2 at all three amplitudes).

## 5. Can o vanish on special base states?

Tool: `lsred.py` minimises Q = |o| along B_n (tangent Gauss-Newton with the linearised bordered constraints,
Newton projection back onto B_n to |C| ~ 1e-13, z2 eliminated by variable projection). `locrank.py` gives the
local picture: dimension of T B_n, rank of D o restricted to T B_n, and the minimum-norm linear step to o = 0.

Third order (P_4; o in C^1). The fourth-order seed truncates to a P_4 bifurcation seed (`trunc.py`). There
Q_4 = .0176, D o has full rank 2, the linear step to o = 0 has size 0.30, and the descent converges quadratically
(Q 1.8e-2, 4.5e-4, 2.8e-7, 7.8e-13) at iota0 = .2149, etabar = -.7052, p'(0) = .1389, |v| = 24 (`lsr_N4_n2_pp.pkl`).
So at third order the quadratic form vanishes on special base states, as the count predicts (codim 4 + 2 in A_4);
there the third-order floor for a nearly circular axis is O(eps^3).

Fourth order (P_5; o in C^4 = R^8). Two seeds:

    seed                       Q_5     rank D o|T    smallest s.v.   linear step to o = 0
    a (from P2's family)       .0956   7 (p'(0) frozen), 8 (free)    5.7e-6   640
    b (from the P_4 zero)      .125    8 (p'(0) free)                2.2e-4   67

Descents along B_2:
- seed a, p'(0) frozen: Q .096/.051/.034/.025/.018 at |v| = 39/69/127/190/340, with v's x_3, x_4, x_5 parts growing
  16 -> 45, 12 -> 84, 30 -> 132 and B_5 -> 17 (iota0 fixed at .2158);
- seed a, p'(0) free: Q .096 -> 8e-4 while iota0 .216 -> .045, p'(0) .143 -> .024, |v| 39 -> 524, and the tangent
  dimension of B_2 jumps by one (ker J_2 acquires a further vector: the bifurcation degenerates);
- seed b, p'(0) free: the same (Q .125 -> .015, iota0 .211 -> .084, |v| 32 -> 211).
So |o| can be made small only by approaching the singular boundary of B_2 (data -> infinity, or iota0, p'(0) -> 0
with a degenerate kernel). No zero at bounded data was found. Since the perturbative regime of a branch shrinks
like 1/|v|, such near-zeros do not lower the finite-eps floor. Evidence: numerical, two seeds, one mode (n = 2),
local descents; it does not exclude zeros elsewhere on B_2, which the count (dim B_2 ~ 19-20 > 8) allows.

## 6. Fifth order (P_6): no regular bifurcation seed found

`slopemin.py` minimises the linear slope s_n(z0) = min_v |J_n(z0) v| (axis normalised) over the axisymmetric
manifold A_N, kept exact by Newton projection, by variable projection (v eliminated). It reproduces s = 1.5e-13 at
seed a (P_5). Dimension of A_6 with p'(0) free: 32 (P2's 31 with it frozen).

- From the P_6 point reached by the bordered solver from seed b (`slo_N6_n2_b.txt`): s = .40 -> .22 -> .12 -> .046
  -> .012 -> 2.4e-3, while iota0 .20 -> .036, etabar -.66 -> -.35, p'(0) .12 -> .018, I_2 .28 -> .147,
  |v| 48 -> 2900. Along the path iota0 ~ etabar^2 (the first-order sigma equation at nearly fixed I_2),
  p'(0) ~ iota0/2, s ~ iota0^2.4, |v| ~ iota0^-2.
- From P2's generic seed `axi_N6.pkl`: s = .58 -> .021, ending at iota0 = I_2 = p'(0) = 0, etabar = -.079
  (a vacuum-like degenerate base; the tangent dimension of A_6 jumps from 32 to 46).
- Caveat: from P2's generic seed `axi_N5.pkl` the same descent also fails at P_5 (jumps to iota0 = I_2 = p'(0) = 0,
  s stuck at .011, |v| ~ 7e5), although regular P_5 seeds exist (a, b). So "not found by descent" is weak evidence.
  HOMOTOPY (pending): Newton homotopy from seed b (P_5) to P_6, `homot.py`, `hom_N6_n2_b.txt`.

The fourth-order Q-descents of section 5 (p'(0) free) follow the same path (same iota0, etabar, p'(0), I_2 values):
the near-axis obstructions for nearly circular axes become small only toward etabar -> 0, i.e. towards bases where
|B| is constant on the flux surfaces to first order (the isodynamic exception to rigidity known from the jet
analyses), where the near-axis expansion itself degenerates (Y_1 ~ kappa/etabar) and the data blow up.

## 6. Count (heuristic, P2's dimensions; gauge orbits theta-shift and z-translation subtract from both sides)

    N    dim A_N   codim B_n   dim B_n   conditions o = 0   expected dim {o = 0} in B_n
    4    21        4           17        2                  15      (zeros found, section 5)
    5    28        10          18        8                  10      (none found at bounded data)
    6    31        18          13        16                 < 0     (o != 0 on all of B_n generically)

Measured: dim of the constraint tangent space in (z0, v) at P_5 is 21 with p'(0) frozen (= dim B_2 + 2 dangling),
so dim B_2 = 19 there, one more than P2's count predicts. With the circle symmetry the reduced equations at mode jn
are a^j h_j(|a|^2, z0), h_j in coker J_jn: h_1 (10 real) + h_2 (8) + h_3 (8) = 26 <= 28 at P_5, + h_4 = 34 > 28:
by count a nearly circular axis meets P_5 at best to O(eps^4); at P_4 (2 real per harmonic) to about O(eps^9).
