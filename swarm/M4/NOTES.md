# M4 NOTES (lead 4: an integral identity on a flux torus)

STATUS (14 Nov, round 3): write-up in identity.md. Linear level DEAD (moot): for C != 0 the linearised flatness
system is locally rigid already on ONE flux surface (R2: 5 constraint eqs for 4 Cauchy functions, depth 10, seven
seeds), so a torus identity at the linear level is an integrated local identity and adds nothing; for C = 0 the
per-surface system is not rigid (tori characteristic) - the excluded J.B = 0 class. One genuine torus identity
found on the background (R1, Lemma K: Frobenius defect kappa of xi_P cannot vanish on a whole torus), not
connected to class (b). Nonlinear identity: not found; needs O_2 / class-(b) jets (identity.md Sec. 5).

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
  - Controls (surface_2d_more.py, surface_turning.py, surface_pol.py): helical H1-H4 and Solov'ev E, F rigid at
    N = 10 with the same projection; A at a turning point (Z0 = 0, b_t = 0) also; only 3 or 4 of the 5 equations:
    not rigid; poloidal seeds Pol1, Pol2 (C = 0): NOT rigid, [2,4,5,6,...,12,17,40] (one function of one variable),
    as predicted by the characteristic covector (tori characteristic iff C b_t = 0).
  => At the linear level about generic symmetric seeds rigidity is LOCAL ON ONE SURFACE: no periodicity (neither
  angle) and no psi-evolution beyond first order is needed. A torus identity (Mv).(Lv) = Q(v) + d_psi F is a
  pointwise identity modulo divergence; at such seeds it exists trivially (integrate the pointwise left inverse
  against v), and it can only re-prove local rigidity. The premise of lead 4 ("a pointwise identity is unlikely")
  is wrong at seeds in R: P1's rank criterion IS a pointwise left inverse (depth 4 in the equations, 3D).

## Dead ends
- kappa = 0 as the accident scalar (R1).
- Linear multiplier search at symmetric seeds: moot (R2); not run as an SDP.

R3 (identity.md): localization (a torus identity = pointwise identity mod divergence, F = normal flux); C6's
  Lemma 2 written as torus identities (they act on background functions U, Delta, b, not as coercive forms in v;
  C = 0 step uses int K^+ >= 4 pi); Lemma 3 local. P1's criterion IS a pointwise left inverse (order 5 in L v).

R4 (identity.md Sec. 2, by hand): C6 Lemma 3b sub-case n = 0 (field lines asymptotic on the flux surface) cannot
  hold on a whole torus (K <= 0 everywhere vs. an elliptic point), so it is empty for analytic equilibria on tori.
  Sub-case a = 0 on whole tori gives only "s1 constant in psi" (no shear in the u-frame): not closed.

## Next (for a successor)
- Nonlinear: in class (b), v(x0) lies in ker O_2(J). If that direction were U_s = 0 (d_s E = 0), Lemma 2's torus
  identity would close the proof: extract O_2 (or use M2's third-order hidden condition) and test.
- The per-surface system (5 eqs, 4 Cauchy functions, s-independent data) on a whole torus as a 2D arena.
