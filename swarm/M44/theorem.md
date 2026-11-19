Last updated 2026-11-19 02:23 by M44 (Claude Fable 5.2)

# M44: the symmetric corner of the closed-line (W) branch is obstructed at order r^5

Definition used: weak quasisymmetry (W) (triple-product / symmetry-field form; with all lines closed: every line of a
flux surface carries the same profile of |B| up to a shift). Not the Boozer form. Evidence words as in
`rules/COMMON.md`. Nothing here has been refereed.

## 0. What is claimed

L2's branch (regular axis, |B| varying along it, lines closing after one turn; `swarm/L2/closed_line_near_axis.md`) is
characterised at first order by a constant c_a != 0 (tilt of the |B|-contour planes; the axis curvature is
proportional to c_a B0'). At c_a = 0 the axis is straight, and the axisymmetric closed-line "bumpy cylinder"
(B = grad(psi) x grad(phi), B_phi = 0, any on-axis profile B0(z)) is a symmetric member of the cylinder version of the
branch. The corner c_a -> 0 is therefore a linear problem about a symmetric base. The statements:

- **Proposition 1 (normal form, order r^3; exact, computer algebra, cross-checked).** Let (Bs, ps) be an analytic
  axisymmetric MHS equilibrium with B_phi = 0 near a segment of its axis, psi = sum_k a_2k(z) r^2k its flux function,
  ps' = P1 + P2 psi + ..., B0(z) = |Bs| on the axis, f = sqrt(B0) and g = 1/f (the flux-tube radius on the axis, up
  to a constant). Let xi be a first-order deformation into MHS + (W) with closed lines whose flux label at eps = 0 is
  psi, of bending type (m = 1 in phi, A0 != 0 below), as a formal power series in r. Then, with alpha = sqrt2 A0
  normalised to 1 and rigid motions removed:
  1. order r: the axis is displaced by v0(z) e_x with v0' = 4/f, and the planes of constant |B| tilt by w1 = -2/f; no
     condition on the base;
  2. order r^3: there are constants mu, kappa and a function y(z) (= g v2, v2 the r^2 coefficient of xi_r) with
         (I)   y'  = g g''/2 + 3 g'^2/2 + P1 g^4/4 - kappa,
         (II)  g'' y = -g^2 g'''/2 - g'^3/2 + P1 g^4 g' + mu g'.
     So (g, g', g'', y) follows a polynomial vector field X (4th-order ODE for g, three constants): order r^3 is
     solvable for a 7-parameter family of profiles (4 parameters modulo translation and the two scalings).
  3. order r^5: there are constants a2, c2, P2 with Rt(g, g', g'', y; P1, mu, kappa; a2, c2, P2) = 0 along the flow X,
     where Rt is the explicit polynomial of `corner/Rt.txt` (92 terms, affine in a2, c2, P2).
- **Proposition 2 (obstruction at order r^5; exact over Q at the extrema, given Proposition 1).** If the on-axis
  field of the base has a critical point on the segment (in particular: if B0 is periodic and not constant), no such
  deformation exists through order r^5. Precisely: at a critical point of g one has g'' != 0, the scalings normalise
  (g, g', g'') = (1, 0, +1) or (1, 0, -1), and the polynomials E_k = (4 g^2 X)^k Rt, k = 0..13, restricted to that
  point have no common zero over Q-bar in (y, P1, mu, kappa, a2, c2, P2). Evidence: explicit Nullstellensatz
  certificates over Q, verified by two programs (python-flint and Singular), Sec. 4a; the same ideals are [1] modulo
  65521, 32003, 2147483629 (msolve, Singular).
  CLAIM (modulo two primes only): the same holds if g = B0^(-1/2) has an inflection point on the segment and g'' is
  not identically zero (Sec. 4).
- **Consequence.** Let X(eps) be a family of (W) equilibria of L2's branch (c_a != 0 for eps != 0), analytic in
  eps, with X(0) an axisymmetric B_phi = 0 closed-line equilibrium whose B0 has a critical point on the axis, and
  suppose the bending (m = 1) is the leading non-axisymmetric term of the family. Then its leading coefficient solves
  the linear problem (lower orders are axisymmetric and only move the base), which Proposition 2 excludes: no such
  family exists. This covers periodic bumpy cylinders, tori with many field periods tending to such a cylinder in
  this way, and vacuum bases (P1 = P2 = 0) with their axisymmetric foliation. If a non-axisymmetric term with
  m >= 2 comes first, the bending is driven by products of lower orders and the statement does not apply (this is
  the case "limit onto a non-axisymmetric straight-axis (W) field").

Not claimed: anything about L2's branch at finite c_a (planar S4 has local solutions, X1; S5 open, X14); bases with
B_phi != 0; limits c_a -> 0 onto a non-axisymmetric straight-axis (W) field; profiles on which g' g'' has no zero.

## 1. The linear problem

Closed-line coordinates (rho, theta, z) (L2, Sec. 1): B = lam(rho) X_theta, p = p(rho); MHS + (W) is
    (a) g_thth = E(rho, theta),  (b) d_th g_thz = 0,  (c) d_th Jac = 0,  (d') d_th d_z g_rho,th = 0,  (e) one radial ODE,
and more precisely d_th g_rho,th = p'/lam^2 + (lam'/lam) E + E_rho (a function of rho and theta).
For the axisymmetric base X0 = Z(rho,theta) e_z + R(rho,theta) e_r(z) (z = azimuth) and a displacement
X = X0 + eps xi(X0) in the sector cos z / sin z, the first-order parts of E, lam, p vanish (they are z-means), so
    delta g_thth = 0,  delta g_thz = G1(rho) sin z,  delta g_rho,th = g1(rho) cos z,  delta Jac = J1(rho) cos z,
and J1 = 0 after the relabelling z -> z + eps a(rho) sin z (which changes none of the other three).
With delta g = 2 S (S the strain tensor of xi) and regularity on the axis (g1 even, G1 odd in rho ~ sqrt(psi)):

    S.Bs = A(psi) psi^(-1/2) cos(phi) grad(psi) + psi^(1/2) C(psi) sin(phi) grad(phi),     div xi = 0,          (L)

A, C analytic. Equivalent forms (not used in the computation): the Lagrangian change of |B| vanishes and the 1-form
(S.B)^flat is invariant under the flow of B; or: x -> x + eps xi maps orbits of x'' = grad(p + B^2/2) to orbits of the
transported potential. Rigid motions solve (L) with A = C = 0.
Components, xi = (Vr cos phi, xiphi sin phi, Vz cos phi):
    (ir)   Vr_r Br + (Vr_z + Vz_r) Bz / 2 = A r Bz / sqrt(psi)
    (iz)   (Vr_z + Vz_r) Br / 2 + Vz_z Bz = -A r Br / sqrt(psi)
    (iphi) (xiphi_r - (xiphi + Vr)/r) Br + (xiphi_z - Vz/r) Bz = 2 sqrt(psi) C / r
    (ii)   xiphi = -(r Vr)_r - r Vz_z.
Series: Vr = v0 + v2 r^2 + v4 r^4, Vz = w1 r + w3 r^3 + w5 r^5, A = A0 + A1 psi + A2 psi^2, C likewise;
a_2 = f^2/2, a_4 = -(a_2'' + P1)/8, a_6 = -(a_4'' + P2 a_2)/24 (Grad-Shafranov).

The general m = 1 deformation is the sum of a cos-type and a sin-type one (the base is mirror symmetric), each
solving (L) with its own constants; bending means A0 != 0 for at least one of them, and that one obeys Props. 1, 2.

## 2. Elimination (files in `corner/`)

- Order r (`corner.py`, `elim5.py`): (ir)_0, (iz)_1, (iphi)_0 give w1 = -2 alpha/f + tau, v0' = 4 alpha/f - tau,
  C0 = -2 A0 (alpha = sqrt2 A0; tau = tilt).
- Order r^3: (ir)_2 gives w3; (iphi)_2 is f^4 (v2/f)' = -f f''/2 + 5 f'^2/2 + P1/4 - kappa f^4; (iz)_3 is a second-order
  linear ODE for v2. In g = 1/f, y = v2/f these are (I), (II) with kappa = a1/8 + 3 c1/16, mu = (2 a1 + 2 kappa)/3,
  a1 = sqrt2 A1, c1 = sqrt2 C1 (`gy.py`; hand derivation in `NOTES.md`).
- Order r^5: (ir)_4 gives w5; (iphi)_4 is (g^3 v4)' = g^3 src; (iz)_5 with it is g'' (g^3 v4) = h := g^6 c0, where
  src and c0 are polynomials in the lower data. Hence g'' X(h) - g''' h - g''^2 g^3 src = 0, which is Rt up to the
  factor -1/96 g^-4. In the f-variables the same relation is R = -Rt / (96 g^7 g''^2) (`ord5.pkl`, 177 terms).
  The coefficients of the new constants are
      Ra = -2 g^4 (11 g''^2 - 10 g' g'''),  Rc = -g^4 (7 g''^2 - 2 g' g'''),
      RP = -4 g^7 (3 g g''^2 + 16 g'^2 g'' - 4 g g' g''')          (g''' through the flow).
- Invariance: Rt = 0 along a trajectory iff all X^k Rt vanish at one of its points. The two scalings
  (z -> lambda z; g -> nu g, with P1, mu, kappa, a2, c2, P2 rescaled) and z -> -z act on the data.
  At a critical point of g: g'' != 0, since g' = g'' = 0 at one point gives g = const (uniqueness for X at g != 0).

## 3. Checks (all exact unless said otherwise)

| check | file | result |
|---|---|---|
| Eulerian linearised MHS (3 force components, B1 = curl(xi x Bs), p1 = -xi.grad ps) and linearised triple product P{Q0,G0} - q{ps,G0} + g{ps,Q0} (Q = B^2, G = B.grad Q), with the order-3 solution inserted | `check_euler.py` | force 0 at r^0..r^3, triple product 0 at r^2, r^4 (symbolic identities) |
| the same at order 5, at a random rational point, power series in z | `check_euler5.py` | random (a2,c2,P2): residuals non-zero at z = 0; (a2,c2,P2) with R = R' = R'' = 0: force r^4, r^5 and triple product r^6 vanish at z = 0 |
| R (symbolic, reduced) against the unreduced series pipeline | `ord5_num.py` self-test | equal at a random rational point |
| R against Rt | `check_gy.py` | R g^7 g''^2 / Rt = -1/96 at 3 random rational points |
| (I), (II), f'''' = Phi along the flow X | `gy.py` | identically 0 |
| E_k (flint derivatives along X) against the series pipeline in the f-variables | `check_ek.py` | k = 0..13 equal at a random rational point |
| explicit order-3 solutions at order 5: g'^2 = c g^4 + d (P1 = 31c/5, mu = d/2, kappa = 3d/20, y = 27 g g'/20) and the power law g = z^m, 8m^3 - 13m^2 + 8m - 2 = 0 | `quartic.py`, `power_scan.py` | both fail order 5 (leading coefficient 916704 c^4/25; numerical for the power law) |
| positive control: slice (g,g',g'') = (1,1,0), which contains the trivial component g'' = 0 (monopole field) | `gy_slice.py ... "pt=1;1;0"` | NOT unit, positive-dimensional (as it must be) |
| threshold | `gy_slice.py` | K = 9: positive-dimensional, y in the ideal; K = 11: 142 points over F_p-bar; K = 13: [1] |

## 4a. Exact certificates over Q at the extrema

At g' = 0 the polynomial E_k has parity (-1)^k in y (z-reversal), so with Y = y^2: E_odd = y Et_odd(Y), E_even(Y).
Every E_k is affine in o = (a2, c2, P2): E_k = M_k0 + M_k1 a2 + M_k2 c2 + M_k3 P2 with M_kl polynomials in
p = (Y, P1, mu, kappa). A common zero (p, o) puts (1, o) in the kernel of the matrix M(p), so every 4x4 minor D_S of M
vanishes at p. Hence a polynomial identity sum_S c_S D_S^h = h^D (D_S^h the minors homogenised with h, c_S in
Q[h, p]) excludes all common zeros (set h = 1).
- Case A (the system {E_even, Et_odd}, k <= 9, 10 x 4 matrix in (Y, P1, mu, kappa)): identity with D = 9, 7 minors,
  603 cofactor terms, rationals up to 1376 digits, for the minimum and for the maximum. So the E_k, k <= 9, have no
  common zero with y != 0 (nor with Y = 0 in this divided system): y = 0 at every extremum.
- Case B (y = 0, the even E_k, k <= 12, 7 x 4 matrix in (P1, mu, kappa)): identity with D = 18, 7 minors, 1084 terms,
  rationals up to 4924 digits, for the minimum and for the maximum. So the E_k, k <= 13, have no common zero with
  y = 0.
`cert_minors.py` finds the cofactors (Macaulay matrix in degree D; pivots modulo a 62-bit prime; exact solve with
fmpz_mat) and verifies the identity with exact fmpq_mpoly arithmetic, again after reloading the stored file.
`check_cert_sing.py` verifies it independently in Singular over Q (its own determinants of the polynomials written
by `sing_split.py`, its own rational arithmetic): all four identities give 0; a faulty version of the checker
(integer division of small coefficients) gave non-zero remainders, so the check discriminates.
A third, direct certificate for case A at the minimum: sum_i c_i E_i^h = h^8 (`cert_la.py min A 9 8`; 4315 terms).
Files: `runs/certminors_{min,max}_A_K9_D9.pkl` (1.6 MB, in git); `runs/certminors_{min,max}_B_K13_D18.pkl` (10 MB) and
`runs/cert_min_A_K9_D8.pkl` (20 MB) are too large for git: regenerate (1 min; 15 min).

## 4. Ideal computations (CLAIM: modulo primes)

`gy_slice.py K prime timeout mode` writes the msolve input with `qslib.msolve.write_input` and runs it.

| slice (g, g', g'') | K | primes | answer |
|---|---|---|---|
| (1, 0, 1) minimum of g = maximum of B0 | 13 | 65521, 32003 | [1] (3 s each); Singular std: 1 at both |
| (1, 0, -1) maximum of g | 13 | 65521, 32003 | [1]; Singular std: 1 at both |
| both | 17 | 2147483629 | [1] |
| (1, 1, 3/7), (1, 1, -5/3) generic points | 13 / 17 | 65521, 32003 | [1] (25 s each) |
| (1, 1, c), c = 1/5, 1, 2, 5, 12, -1/4, -1, -3 | 13 | 65521 | [1] (40 s each) |
| (1, 1, 0) inflection point of g, guard P1 != 0 | 13, 17 | 65521, 32003 | [1] (135 s each) |
| (1, 1, 0), P1 = 0, guard 2 mu - 1 != 0 | 13 | 65521, 32003 | [1] (0.6 s) |
| parity split at the extrema (`sing_split.py`): case A (y != 0, K = 9), case B (y = 0, K = 13) | | 65521 | Singular std = 1 for min and max; control case B with K = 11: 119 elements |

At an inflection point of g with g' != 0 the only trajectory with P1 = 0 and mu = g'^2/2 is the trivial one
(g'' = 0 identically: there g''' = 0 too, and g' = const solves the flow), so the two inflection rows exclude every
non-trivial profile with an inflection point. Together with the extremum rows: **no profile on which g' g'' has a zero
survives order r^5** (other than g'' = 0 identically). What is left are profiles with g' != 0 and g'' != 0 on the whole
segment: for them only ten generic-point slices (g g''/g'^2 = c, table) were run; a statement for all values of
g g''/g'^2 needs that value symbolic (9 variables: no answer in 13 min at K = 14, stopped). Heuristic completion: the
set V of normalised points on order-5 trajectories is algebraic and a union of trajectories; a component of V on which
g g''/g'^2 is not constant would meet all but finitely many slices, and where it is constant the profile is a power
law or an exponential, of which only g = z^0.71602 solves order 3, and it fails order 5. So V should be empty off
g'' = 0; this is not proved (finitely many slices).

## 5. Open

1. Exactness over Q of the inflection-point and generic-point slices (modular only; not needed for periodic
   profiles). The exactness of Proposition 2 rests on the polynomials E_k: derived by computer algebra and checked
   as in Sec. 3, not by hand.
2. Profiles with g' != 0 and g'' != 0 on the whole segment (g = B0^(-1/2)): only sampled slices.
3. Bases with B_phi != 0 (the cos and sin sectors couple).
   The trivial component g'' = 0 (g = g1 (z - z0), B0 = 1/(g1 (z - z0))^2: the monopole field on the axis; P1 = 0,
   mu = g1^2/2) is NOT obstructed at order r^5: there the condition is h = g^6 c0 = 0, which holds iff P2 = 0 and
   20 a2 + 2 c2 = 9 g1^4 - 16 g1^2 kappa (`corner/conical.py`, exact). Not periodic, B0 unbounded: no closed axis.
4. The branch at finite c_a.

## 6. Reproduce

From the repository root, each under `swarm/sw run M44` (3 GB; seconds unless noted):
    cd swarm/M44/corner; python elim5.py            # ord3.pkl, ord5_raw.pkl, ord5.pkl (30 s)
    python gy.py                                    # gy.pkl, checks (I), (II)
    python check_euler.py; python check_euler5.py 3 # Eulerian checks (4 min; 1 min)
    python ord5_num.py 1; python check_gy.py; python check_ek.py 13 11
    cd ../../..; swarm/sw run M44 swarm/M44/corner/gy_slice.py 13 65521 300 min      # and: max; 32003; 17 2147483629
    swarm/sw run M44 swarm/M44/corner/sing_slice.py 13 65521 min 300
    swarm/sw run M44 swarm/M44/corner/cert_minors.py min A 9 16 28                   # and: max A 9 16 28 (6 s each)
    swarm/sw run M44 swarm/M44/corner/cert_minors.py min B 13 24                     # and: max B 13 24 (65 s each)
    swarm/sw run M44 swarm/M44/corner/check_cert_sing.py swarm/M44/corner/runs/certminors_min_A_K9_D9.pkl   # 0
