# P2: the near-axis tower with the axis among the unknowns (numerical; nothing here is a proof)

Code: `nae.py` (system and solver), `val2.py` (validation), `linax.py` (linearised tower at an axisymmetric
solution), `obs2.py` (obstruction function), `seedslope.py`, `show_sol.py`. Outputs: `linax.txt`, `obs_*.txt`.

## Setup

Boozer coordinates (r, th, ph), psi = r^2/2, th the helical angle, u ~ d/dph at fixed th, B0 = 1.
Unknown x(r,th,ph) = sum_n r^n x_n(th,ph) in Cartesian components (stored in the frame rotating with ph about z,
so axisymmetric solutions have ph-independent coefficients), beta = B_psi, constants B_nm (quasisymmetry:
B = B(r,th)), profiles G, I, iota, p' as even series in r. Equations, with Dx = x_ph + iota x_th and
sg = (G + iota I)/B^2:

    E1 Dx.x_r = r beta sg,  E2 Dx.x_th = I sg,  E3 Dx.x_ph = G sg,  E4 x_r.(x_th x x_ph) = r sg,
    E5 D beta = G' + iota I' + p' sg     (force balance; ' = d/dpsi).

P_N: unknowns x_0..x_N, beta_0..beta_{N-1}; E2, E3, E4 to order N, E1, E5 to order N-1. Every exact analytic
solution with a regular axis and regular Boozer coordinates solves P_N for every N. beta is a free unknown, so
the homogeneous term allowed on resonant surfaces (C3's question) is included. Fourier in ph with nfp field
periods and nf modes, collocation on an oversampled grid, least squares by SVD-based Levenberg-Marquardt.

IMPORTANT bookkeeping: P_N lags one order behind "quasisymmetry through order N" in the Garren-Boozer sense.
X_20, Y_20 (hence the constraint B_20 = const on the axis) are fixed by order-3 equations, and so on. So
second-order quasisymmetry (Landreman-Sengupta) is P_3 and third-order quasisymmetry is P_4.

Validation: fixed axis R = 1 + 0.045 cos 3phi, z = -0.045 sin 3phi, etabar = -0.9, I2 = 0: iota0 = 0.4183070
against 0.4183069 (pyQSC), nf = 8. QH axis (nfp 4): iota_N = -2.081 against -2.069, not converged (nf = 10 too
small). Orders 3 and 4 and E5 are checked only through the existence of axisymmetric solutions with residual
1e-15 at N = 2, 3, 4. At N = 5 the axisymmetric solve stalled at 1e-2 (unresolved: solver or an order-5 bug);
nothing below uses N = 5.

Junk to avoid: without fixing the scale (G0) the least squares collapses the axis to a point (exact zero of
the truncated system). G0 is frozen in all results quoted below unless stated.

## Result 1: linearised tower at a generic axisymmetric solution (`linax.py`, `linax.txt`)

Seed: axisymmetric solution of P_N with iota0 = 0.158, p'(0) = 0.3, I2 = 0.2, etabar = -0.7, B2c = 0.15,
B2s = 0.05 (not up-down symmetric), residual 1e-15. Perturbations of toroidal mode n decouple.
dim = dimension of the projection of ker J onto the axis coefficients of mode n; slope = min |J dz| over
perturbations with the radial cos(n ph) axis coefficient equal to 1 (all profiles and constants free).

    N   dim (n=2,3,4,6)   slope n=2    n=3      n=4      n=6
    2   4 (axis free)     1e-14        7e-14    3e-13    2e-12
    3   2 (one function)  9e-14        6e-13    3e-12    3e-11
    4   0 (rigid)         0.47         0.58     2.2      3.6

So: first-order theory leaves the axis free; second-order quasisymmetry leaves one function (count +1);
third-order quasisymmetry kills every infinitesimal non-axisymmetric deformation of the axis (count -1), with
singular-value gaps of 12 orders of magnitude. This is the Garren-Boozer count made quantitative with the axis
unknown, and it agrees with the per-mode rigidity in the report and with P1's Theorem A.
At two other axisymmetric seeds (those nearest to the non-linear near-solutions below) the slope for n = 2 is
0.14 and 0.19: no sign of special seeds with vanishing obstruction, but only three seeds were examined.

## Result 2: non-linear obstruction function

F_N(eps; nf) = minimum residual (rms over the grid, all equations) of P_N with the radial cos(nfp ph)
coefficient of the axis frozen at eps (mean radius 1), everything else free. nfp = 2.

    eps = 0.05, G0 frozen (`obs_c_nfp2_e05.txt`, then continued with `resume.py`: `resume_c_*.txt`)
      N   nf=3      nf=5      nf=7
      2   8.9e-6    6.9e-9    3.7e-12     -> 0 (trivial: P_2 does not constrain the axis)
      3   1.2e-4    4.7e-7    4.0e-9      -> decays with nf: second-order QS with B_20 exactly constant exists
      4   3.2e-4    <=1.3e-6* <=1.5e-6*   -> the apparent floor at 2-3e-4 after 60 iterations was slow
                                             convergence (260 iterations: 1.7e-4 -> 1.5e-6 at nf = 7)
      (* not converged: nf = 5 was still falling by a factor 4 per 25 iterations at 1.3e-6; nf = 7 creeping.
       Continued in `resume_c_N4_nf5.txt`, `resume_c_N4_nf7.txt`, `resume_c_N4_nf9.txt`; last line = best value.)
      Residual split at these points (`resmodes.py`): N=3 nf=7: resolved toroidal modes 2.9e-9, unresolved
      2.7e-9; N=4 nf=7: resolved 1.3e-6, unresolved 6e-7; N=4 nf=5: 9e-7 and 9e-7. No clear sign of an
      obstruction sitting in resolved modes.
      nf = 9 (padded from nf = 7, `resume_c_N4_nf9.txt`): 1.46e-6 -> 1.17e-6 -> 1.10e-6 after 50 iterations,
      creeping. For comparison P_3 gained a factor 100 from nf = 5 to 7. This is suggestive of a floor near
      1e-6 at third order (F/eps ~ 2e-5), but the same creeping preceded sudden drops before: NOT established.
      UPDATE after 300 iterations at nf = 9 (`resume_c_N4_nf9.txt`, `resume_c_N3_nf9.txt`):
          nf            5          7          9
          P_3 (2nd)     4.7e-7     4.0e-9     4.3e-11     factor 100 per two modes: converges to zero
          P_4 (3rd)     <=1.3e-6   1.5e-6     7.6e-7      flat within a factor 2 (still falling 3 percent
                                                          per 25 iterations at nf = 9)
      This is the clearest evidence so far of a FLOOR near 1e-6 at third order for the 5 percent axis mode
      (F/eps about 2e-5), i.e. of the Garren-Boozer obstruction with the axis unknown, far from axisymmetry.
      Evidence level: numerical, minimisations not fully converged, one axis family (nfp 2, one frozen mode).

    eps = 0.1, G0 NOT frozen (`obs_nfp2_e10.txt`, 150 iterations each; G0 moved from 1.0 to 1.3)
      N   nf=3      nf=5      nf=7
      3   1.1e-5    5.0e-7    7.9e-9
      4   8.9e-5    1.3e-6    (crashed, memory)

What can be said:
- P_3: the minimum residual goes to zero with resolution for a non-circular axis (curvature variation 10-17 %,
  torsion up to 0.3-0.5): quasisymmetry through second order, including B_20 = const, has non-axisymmetric
  solutions, a family of them (Jacobian nullity grows with nf). Landreman and Sengupta left this as an
  expectation; this is numerical support, not a proof.
- P_4 (third-order quasisymmetry): NO floor found down to about 1e-6 (nf = 5 and 7 at eps 0.05; nf = 5 at
  eps 0.1), against 4e-9 for P_3 at nf = 7. The minimisations converge very slowly (plateaus, then drops). Undecided whether the residual tends to zero or to a small floor;
  see the next section for why a small floor is expected and what resolution is needed to see it.
- The near-solutions are NOT small perturbations of an axisymmetric solution: the ph-dependent part of the
  second-, third- and fourth-order coefficients is 2 to 4 times larger than the ph-independent part, while the
  axis is only 5-10 % non-circular. So the linear slopes of Result 1 do not predict F_4 (they would give
  0.01), and P1's Theorem A (jets close to a generic Solov'ev seed) does not apply to them either.

## Why a small F_4 is not evidence of an exact solution

Counting free functions of ph against quasisymmetry conditions, cumulatively: order 0: +1, order 1: +2,
order 2: +1, order 3: -1, order 4: -4 (free: boundary harmonics m = 1 | m = 0, 2 | m = n+1; conditions: n+1
per order). At third order one function Lambda(ph) must vanish and nothing is left to solve for except
constants (etabar, sigma(0), B_2c, B_2s, B_3m, p_2, I_2, ...): about a dozen. With a dozen constants the
solver can cancel the dozen lowest Fourier modes of Lambda; the rest decays exponentially with the mode number.
So F_4 is expected to be exponentially small in the number of free constants even if no exact third-order
solution exists, and to show its floor only when nf exceeds that number. The same mechanism, order by order,
is why optimised configurations reach 1e-5 without being exact. A truncated tower cannot prove existence;
it can only disprove it, by a floor that persists under resolution.

## Relation to P1's Theorem A

Theorem A concerns exact solutions (the flatness equations are used to Taylor order 6 at a point) whose 8-jet
is close to a generic Solov'ev seed. The P_3 / P_4 near-solutions satisfy the equations only through r^2 / r^3
in the distance from the axis; their residual at the next order is exactly the Garren-Boozer obstruction.
There is no conflict, and no implication either way for strongly three-dimensional configurations.

## Open

1. Converge F_4 at nf = 7, 9, 11 for eps = 0.05 and 0.1 with the scale fixed (needs ~1 h of compute and
   resuming from the saved `sol_c_N4_nf5.pkl`); look for the floor once nf exceeds the number of constants.
2. Freeze the free constants in turn to see the floor rise (tests the mechanism above).
3. The axisymmetric P_5 solve that stalled.
4. An analytic derivation of Lambda(ph), the third-order obstruction with the axis unknown, would turn
   Result 1 into a lemma.
