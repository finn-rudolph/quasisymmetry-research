# M4 NOTES (lead 4: an integral identity on a flux torus)

STATUS (14 Nov, round 1-2): linear level about symmetric seeds examined. Finding: the torus is NOT needed there:
the linearised flatness system is locally rigid already on a single flux surface (R2), so every "torus identity"
at the linear level is an integrated local identity. Pivot under way to the nonlinear question (class (b)).

## Results
R1 (kappa_test.py; by hand). Real characteristic covector of the linearised system (Lemma S / L3 R6):
  2b xi_P = A dpsi + Bs ds, A = 2b p' + b b_psi - b_t w, Bs = -C b_t (no dt part; s-INDEPENDENT for every QS
  equilibrium in the normalised label, since it is built from the data pi = (b, w, C, p') only).
  - On a flux torus its tangential part is -(C b_t/2b) ds: the tori are characteristic iff C b_t = 0, i.e. only
    for C = 0 (J.B = 0, the excluded class) or isodynamic. For C != 0 the characteristic curves on each torus
    are the field lines.
  - Involutivity defect kappa := xi^dxi / (dpsi^ds^dt) = Bs A_t - A Bs_t
        = C [ b b_tt (2p' + b_psi) - p' b_t^2 - b b_t b_psit ]          (uses w_t = b_psi + p').
    Exact check: formula = direct series computation at 101 seeds (0 mismatches).
  - Integral identity (by hand): kappa cannot vanish on a whole torus if p' != 0 and the turning points of b
    along the lines are non-degenerate. Proof: with H = 2p' + b_psi, kappa = 0 <=> b H^2 (b_t/H)_t = p' b_t^2
    <=> (H/b_t)_t = -p'/b; at a turning point (b_t = 0, b_tt != 0) kappa = 0 forces H = 0, so K = H/b_t is smooth
    and t1-periodic (functions of t alone on the torus are t1-periodic, C6 Lemma 2 step 0); integrate over a
    period: 0 = -p' * \oint dt/b, contradiction.
  - BUT kappa = 0 is NOT L3's accident: seed A, f0 over F_101: rank drops (162) at f0 = 48, 53, kappa != 0 for every
    f0 (P1_PRIME=101 kappa_test.py solovev A f0). So kappa is not the accident scalar mu_P.
R2 (linop_structure.py, surface_modes.py, surface_lamscan.py, surface_2d.py; exact mod p).
  Structure of P1's six linearised Ricci equations in v = (dE, dF): pt, st, tt contain no psi-psi derivative;
  pp, ps, ss contain E_pp; F_pp occurs NOWHERE. Eliminating E_pp gives two more, so on each surface psi = const
  there are FIVE constraint equations for the four Cauchy functions (dE, dF, dE_psi, dF_psi)(s,t).
  - Per s-mode e^{lam s}: t-jet kernel at the base point is pure truncation freedom from t-depth 6 on
    (seed A: proj [0,...,0,2]); for EVERY lam in F_101 (no exceptional mode, lam = 0 included). Seeds A, C.
  - Without Fourier in s (2D (s,t)-jets): locally rigid at depth 10 (proj [0]*7+[1,4,8,31] at N=10;
    [0]*9+[1,4,8,35] at N=12), seeds A, C, D identical. Before (N <= 9) 2-4 survive at degree 0.
  => At the linear level about generic symmetric seeds rigidity is LOCAL ON ONE SURFACE: no periodicity (neither
  angle) and no psi-evolution beyond first order is needed. A torus identity (Mv).(Lv) = Q(v) + d_psi F is a
  pointwise identity modulo divergence; at such seeds it exists trivially (integrate the pointwise left inverse
  against v), and it can only re-prove local rigidity. The premise of lead 4 ("a pointwise identity is unlikely")
  is wrong at seeds in R: P1's rank criterion IS a pointwise left inverse (depth 4 in the equations, 3D).

## Dead ends
- kappa = 0 as the accident scalar (R1).
- Linear multiplier search at symmetric seeds: moot (R2); not run as an SDP.

## Next
- Nonlinear: the per-surface system (5 equations, 4 Cauchy functions, data pi(t) s-independent) on a whole torus is
  a 2D overdetermined system on a compact torus: the natural place for an identity over both angles (Lemma 2 is
  such a statement under U_s = 0). Check whether class (b) has a per-surface analogue.
