# Integral identities on a flux torus (M4, lead 4)

Notation of `swarm/C6/normal_form.md` and `swarm/P1/theoremA.md`: normalised label psi, adapted coordinates
(psi, s, t), u = d_s, B = d_t, unit Jacobian, data pi = (b, w, C, p') independent of s, unknowns y = (E, F)
(E = |grad psi|^2, F = grad psi . grad s), flatness Phi[y; pi] = 0 (six Ricci numerators: pp, ps, pt, ss, st, tt).
v := d_s y solves L_y v = 0 (P1); u is k(psi) x Killing iff v = 0. A flux torus is R^2/Gamma in (s, t),
Gamma = Z(T,0) + Z(s1,t1); s-independent functions are t1-periodic in t.

## 0. Summary

1. A torus identity is a pointwise identity modulo divergence (Section 1). It can use the torus only through
   the vanishing of tangential fluxes, and concludes only if the normal flux vanishes on solutions or has a sign.
2. C6's two lemmas, written as identities (Section 2): Lemma 2 integrates over the t-period, but applies the
   integral to BACKGROUND functions (U, Delta, b) after the non-Killing hypothesis has produced an ODE for them;
   neither is a coercive quadratic form in the perturbation. Lemma 3 uses no integration.
3. Linear level about symmetric seeds (Section 3): the system restricted to ONE flux surface (five constraint
   equations for the four Cauchy functions dE, dF, dE_psi, dF_psi) is already locally rigid for C != 0
   (exact mod p, seven seeds), and not rigid for C = 0. So at the linear level no periodicity is needed for C != 0,
   torus identities exist trivially (integrated pointwise left inverses) and give nothing beyond local rigidity.
   Periodicity is needed exactly when the flux tori are characteristic, i.e. C b_t = 0: the excluded class J.B = 0.
4. One genuine torus identity on the background (Section 4): the Frobenius defect kappa of the characteristic
   covector cannot vanish on a whole flux torus. It is not L3's accident scalar.

Verdict on the lead: DEAD at the linear level (moot, for every multiplier order); at the nonlinear level an
identity would have to act on the background in class (b), as in Lemma 2, which needs P1's O_2 (or the
third-order hidden condition) in closed form.

## 1. What a torus identity can do (localization)

Class considered: for all smooth v on a shell,

    (*)   \oint\oint_{Sigma_psi} [ sum_j (M_j v).(L_j v) - Q(j^k v) ] ds dt = d/dpsi \oint\oint_{Sigma_psi} F(j^k v) ds dt,

M_j differential operators of any order with smooth coefficients, Q, F quadratic forms in a finite jet, Q >= 0 with
Q = 0 only for v = 0 (P1's formulation, where Killing deformations are v = 0). Since (*) holds for every v, the
density D(v) = sum_j (M_j v).(L_j v) - Q(v) - d_psi F(v) integrates to zero over every torus for every v, so it is a
total (s,t)-divergence (its Euler operator in v vanishes); equivalently

    sum_j (M_j v).(L_j v) = Q(v) + div G(v),     F = G^psi            (unit Jacobian).

So (*) is a pointwise identity modulo a divergence; the torus removes only the tangential flux. On a solution,
\oint\oint Q = -d/dpsi \oint\oint F: the identity concludes only if (a) F = 0 on solutions (a per-surface identity;
then each solution defined near ONE torus has v = 0 there, which local rigidity near that torus already gives), or
(b) F has a sign and vanishes at the axis. Conversely every pointwise left inverse v = sum c_alpha d^alpha(L v)
yields an identity of type (*): multiply by v and integrate over the torus.

At every point whose 8-jet lies in P1's set R, P1's criterion rank M_6 = rank M'_6 + 2 says exactly that the 0-jet
functionals lie in the row space of M_6: v(x0) = sum c_alpha d^alpha (L v)(x0) for ALL smooth v (|alpha| <= 4 for the
five second-order equations, <= 5 for Raychaudhuri), with c rational in the jet, hence smooth on R. The premise of
lead 4 ("the obstruction appears only at order 8, so a pointwise identity is unlikely") is therefore wrong on R: the
pointwise identity exists, of order 5 in L v.

## 2. C6's lemmas as identities

Lemma 2 (U_s = 0), C != 0. Per s-mode k != 0 (phi_k(t), kappa_k = 2 pi k/T):
- (A1) i kappa (Delta phi)' = C U'' phi gives the conservation law d/dt |Delta phi_k|^2 = 0
  (multiply (A1) by conj(Delta phi), take the real part); globally: \oint (Delta Lambda_s)^2 ds independent of t.
- If phi_k != 0, (A2) gives U'' = -(kappa c0/C) Delta^3. Torus identity: U is s-independent, hence t1-periodic,
  so 0 = \oint U'' dt = -(kappa c0/C) \oint Delta^3 dt with Delta > 0: c0 = 0.
- Then the real part of (A2) is (1/Delta)'' = 0; identity \oint ((1/Delta)')^2 dt = -\oint (1/Delta)(1/Delta)'' dt = 0,
  so Delta is constant and b = (Delta + C^2)/U is constant on the surface: excluded.
Lemma 2, C = 0: \oint (ln U^2 b)' dt = 0 against -(F_k/A_k) \oint b dt gives F_k = 0; the last step needs a point of
positive Gauss curvature, i.e. the integral inequality \int_Sigma K^+ dA >= 4 pi (Chern-Lashof) for a closed surface.
Lemma 3 (branch B): Bezout and Newton polygon at U = infinity, purely local; no integration.
Its open sub-case "n = 0 on an open set" (n proportional to II(B,B), the normal curvature of the field lines) is
excluded on a whole torus by the same global fact: II(B,B) = 0 at every point of a torus makes B an asymptotic
direction everywhere, so K <= 0 on the torus, but a closed surface in R^3 has a point with K > 0. Hence for an
ANALYTIC equilibrium on nested tori (n = 0 on an open set => n = 0 on whole tori) the sub-case is empty; the smooth
local sub-case stays open. (Sub-case a = alpha_t = 0 on whole tori: the N-flow then maps field lines to field lines
and shifts s uniformly, which forces s1 constant in psi, i.e. no shear of the transform measured in the u-frame; no
contradiction found.)

In every case the integral is applied to functions of the background surface (U, Delta, b), after the hypothesis
"a non-Killing direction exists" has forced an ODE on them. This is the template for a nonlinear identity.

## 3. Linear level about symmetric seeds: rigidity on one surface

Structure (linop_structure.py): in P1's six linearised equations in v = (dE, dF), pt, st, tt contain no
psi-psi derivative, pp, ps, ss contain E_pp, and F_pp occurs nowhere. Eliminating E_pp from pp, ps, ss gives two
more equations without psi-psi derivatives. On a surface psi = const these are FIVE linear PDEs in (s, t) for the
four Cauchy functions (e, f, e1, f1) = (dE, dF, dE_psi, dF_psi). (Interpretation, not checked: Gauss, two Codazzi,
and the evolution equations of the two prescribed metric entries g_st = C, g_tt = b, which become constraints.)

Exact computations (mod 67108859 unless stated; kernel of the jet matrix projected on low degrees):

| system | seeds | result | script |
|---|---|---|---|
| 5 eqs, 2D (s,t)-jets, degree N | Solov'ev A, C, D, E, F; helical H1-H4; A at a turning point (b_t = 0) | N = 10: projection [0,0,0,0,0,0,0,1,4,8,31]; N = 12: zero up to degree 8. Locally rigid, depth 10 | surface_2d.py, surface_2d_more.py, surface_turning.py, surface_pol.py |
| same | poloidal Pol1, Pol2 (C = 0) | N = 10: [2,4,5,6,...,12,17,40], grows by one per degree: NOT rigid | surface_pol.py |
| only pt, st, tt (3 eqs) / plus one combination (4 eqs) | A | not rigid (projection grows by 7-14 resp. 5 per degree) | surface_2d_more.py |
| 5 eqs per s-mode e^{lam s}, t-jets | A, C; lam over all of F_101 | rigid from t-depth 6, for every lam (lam = 0 included) | surface_modes.py, surface_lamscan.py |

Consequences.
- For C != 0, at the linear level about symmetric seeds, v is forced to vanish by the equations on a single flux
  surface, locally: neither angle needs to be closed and no psi-evolution beyond first order is used. A per-surface
  pointwise left inverse exists (order 8 in (s,t) in the equations); integrated against v it is a torus identity
  of type (*) with F = 0. By Section 1 no torus identity can do more at these seeds.
- Characteristic picture (Lemma S, L3 R6): the real characteristic covector is xi_P = (dP)_{perp B},
  P = p + b/2, and 2b xi_P = A dpsi + Bs ds, A = 2b p' + b b_psi - b_t w, Bs = -C b_t. Its part tangent to a flux
  torus is -(C b_t/2b) ds, so the tori are characteristic iff C b_t = 0 (C = 0, or isodynamic). For C != 0 the
  characteristic curves on each torus are the field lines and the per-surface system is rigid; for C = 0 the torus
  is characteristic and the per-surface system keeps one free function of one variable. This is where periodicity is
  genuinely needed: the known extra deformation at poloidal seeds is secular in s (C6, P1), and is removed only by
  closing the u-orbits. That is the J.B = 0 class, not pursued (user decision).
- Searched class, for the record: identities (*) at the linear level about symmetric seeds, any order of M_j, k.
  Outcome: exist trivially for C != 0 and add nothing; an SDP search for low-order ones was not run (moot, and no
  solver). For C = 0 they are needed but out of scope.

## 4. A torus identity on the background: the Frobenius defect of xi_P

Lemma K. Let (B, p) be a quasisymmetric equilibrium, C != 0, p' != 0, normalised label. Then xi_P is u-invariant,
and its Frobenius defect kappa := (xi ^ d xi)/(dpsi ^ ds ^ dt) for xi = 2b xi_P is

    kappa = Bs A_t - A Bs_t = C [ b b_tt (2p' + b_psi) - p' b_t^2 - b b_t b_psit ],

a function of (psi, t) only. If on a flux torus b(psi, .) is not constant and its critical points in t are
non-degenerate, then kappa does not vanish identically on that torus.

Proof. xi has no dt part, so xi ^ d xi = (Bs A_t - A Bs_t) dpsi ^ ds ^ dt (the s-derivatives cancel; A, Bs are
s-independent anyway). With w_t = b_psi + p' one gets A_t = b_t p' + b b_psit - b_tt w, hence the formula. Put
H = 2p' + b_psi (so H_t = b_psit). Then kappa/C = -b_t^2 [ b (H/b_t)_t + p' ] where b_t != 0. At a critical point
t* of b (b_t = 0, b_tt != 0), kappa = C b b_tt H, so kappa = 0 forces H(t*) = 0, and K := H/b_t extends smoothly
across t*. If kappa = 0 on the whole torus, K_t = -p'/b everywhere; K is s-independent, hence t1-periodic, and
integrating over one period gives 0 = -p' \oint dt/b, impossible since b > 0 and p' != 0. QED

Remarks.
- kappa = 0 iff the plane field ker xi_P = span(B, B x xi_P) is integrable, iff the characteristic set
  {xi parallel to xi_P} of the linearised system is coisotropic (the Poisson bracket of xi.B and xi.(B x xi_P) on
  it is proportional to kappa). Where kappa != 0 the characteristic set is not involutive, which is the expected
  mechanism for finite type (rigidity) at generic jets; Lemma K says this mechanism cannot be switched off on a
  whole torus. It does not say that class (b) needs kappa = 0.
- kappa = 0 is NOT L3's accident: seed A with f0 over F_101 has rank 162 at f0 = 48, 53 and kappa != 0 for every f0
  (kappa_test.py, which also checks the closed formula against a direct series computation at 101 seeds).

## 5. What remains

- Nonlinear: an identity must act on the background, as in Lemma 2. In class (b) every point has det O_2(J) = 0
  and v(x0) in ker O_2(J): if that kernel direction were (0, 1) in (d_s E, d_s F), i.e. U_s = 0, Lemma 2's torus
  identity would finish the proof. Testing this needs O_2 in closed form or class-(b) jets (none known).
- The per-surface reduction gives a 2D arena: a non-symmetric equilibrium contains flux tori whose first-order
  Cauchy data solve the five per-surface equations with s-dependent data; a global (torus) argument for that 2D
  overdetermined system would suffice.
