# M3: the near-axis obstruction for nearly circular axes (Lyapunov-Schmidt form)

Summary. (1) The fourth-order floor 0.10 eps^2 of P2 is the second-order term of a Lyapunov-Schmidt expansion
about an axisymmetric base on the bifurcation locus B_n: |o| = .0956 at a seed with iota0 = .2158 (P2: .216),
validated on P2's residual. (2) Off B_n (codim 4/10/18 real at third/fourth/fifth order) a nearly circular axis is
obstructed at O(eps) (codim measured 4/9/- ); on B_n at O(eps^2) unless o = 0; the "quadratic form" is a^2 o(z0), o in C^1/C^4/C^8.
(3) Third order: o has regular zeros (found). Fourth order: no zero at a regular base was reached from two seeds;
|o| -> 0 only toward etabar -> 0 (|B| constant to first order, elongation and data -> infinity). Fifth order: no
regular bifurcation seed found. All numerical except Lemma 1 and the counts; no closed form beyond the Melnikov
formula (the mode-n linearisation of P_5 has 156 real unknowns, the base 28 constants).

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

a rank-drop locus of real codimension 2 (coker + 1) = 4, 10, 18 for N = 4, 5, 6 by P2's count; measured from the
rank of the bordered system: 4 at P_4 and 9 (not 10) at P_5 (section 8).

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

**Lemma 1 (necessary conditions; elementary, exact for P_N).** Let z(eps) be a C^2 curve of solutions of P_N
with z(0) = z0 axisymmetric and z'(0) = z1 whose mode-n part has a nonzero axis component. Then
(i) J_n(z0) z1^(n) = 0, so z0 is in B_n; (ii) the mode-2n part of J z''(0)/2 + R''[z1, z1]/2 vanishes, hence
Pi_coker(J_2n) ( R''[z1^(n), z1^(n)] + 2 R''[z1^(-n), z1^(3n)] ) = 0 with z1^(3n) in ker J_3n.
Proof: differentiate R(z(eps)) = 0 once and twice at eps = 0 and split by toroidal mode; the linearisation at an
axisymmetric point commutes with the circle action, so J maps mode m to mode m, and R''[z1, z1] at mode 2n
collects the products of modes (n, n) and (-n, 3n) (and (m, 2n - m) for other excited modes m, whose kernels
contain only dangling directions at a generic base). Numerically z1^(n) = a v + b d with R''[d, d] = 0 and
R''[v, d] in range J_2n, which gives a^2 o(z0) = 0 when z1 has no mode-3n part. The mode-3n dangling term was not
included in the computations below (it is a truncation artefact of P_N: P_{N+1} fixes it).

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
Cross-check with `quad.py` (independent Hessian): Q = 7.0e-13 against |R''[v,v]/2| = 69, |J_n v| = 1.3e-14.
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
- Newton homotopy F(w) - (1-lam) F(w0) from seed b (P_5, padded) to P_6 (`homot.py`, `hom_N6_n2_b.txt`): the
  path exists at regular data for lam <= .0081 (|F| 4e-14, iota0 .211, |v| 32), but every larger step fails with
  12 corrector iterations (|F| ~ lam^1.9: ill-conditioning, not a fold), so it crawls. UNDECIDED whether the P_5
  seed continues to a regular P_6 seed; needs a predictor-corrector with tangent prediction and 40+ corrector
  iterations (about 1 h at N = 6).

The fourth-order Q-descents of section 5 (p'(0) free) follow the same path (same iota0, etabar, p'(0), I_2 values):
the near-axis obstructions for nearly circular axes become small only toward etabar -> 0, i.e. towards bases where
|B| is constant on the flux surfaces to first order (the isodynamic exception to rigidity known from the jet
analyses), where the near-axis expansion itself degenerates (Y_1 ~ kappa/etabar) and the data blow up.

## 7. Next steps

1. Fifth order: run the homotopy to lam = 1 with a tangent predictor and more corrector iterations; if a regular
   P_6 seed exists, compute o there (C^8) and the rank of D o on B_2 (count: 14 dims against 16 conditions).
2. Fourth order: more seeds (other n, nfp 3, up-down asymmetric bases) and a Newton homotopy o(mu) = (1-t) o(mu0)
   on B_n with bounded data, to separate "no regular zero" from "zero far away" (linear steps 67-640).
3. Explain the measured codim 9 (not 10) of B_2 at P_5, and the etabar -> 0 limit analytically (first-order
   sigma equation: iota0 ~ etabar^2 at fixed I_2; Y_1 ~ kappa/etabar).
4. The mode-3n dangling term of Lemma 1 (not included).

## 8. Count (heuristic, P2's dimensions; gauge orbits theta-shift and z-translation subtract from both sides)

    N    dim A_N   codim B_n   dim B_n   conditions o = 0   expected dim {o = 0} in B_n
    4    21        4           17        2                  15      (zeros found, section 5)
    5    28        10          18        8                  10      (none found at bounded data)
    6    31        18          13        16                 < 0     (o != 0 on all of B_n generically)

Measured (tangent space of the bordered constraint set in (z0, v), minus the 2 dangling directions):
dim B_2 = 18 at P_4 (p'(0) free; A_4 = 22: codim 4 as counted) and 19 at P_5 with p'(0) frozen, 20 with it free
(A_5 = 28, 29: codim 9, one less than the naive count 10; not understood). A_6 = 32 with p'(0) free (P2: 31 frozen). With the circle symmetry the reduced equations at mode jn
are a^j h_j(|a|^2, z0), h_j in coker J_jn: h_1 (10 real) + h_2 (8) + h_3 (8) = 26 <= 28 at P_5, + h_4 = 34 > 28:
by count a nearly circular axis meets P_5 at best to O(eps^4); at P_4 (2 real per harmonic) to about O(eps^9).
