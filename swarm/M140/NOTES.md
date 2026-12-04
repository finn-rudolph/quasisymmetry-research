STATUS 09:27 | now: symmetric stratum Z_J (J<=5), continuation along Z_3, 40-digit refinement of the Z_3 points | since last: EARLY TEST ANSWERED: Z_3 has real non-Killing points with D^2 k of both signs (-17.29, +1.39; float, residual 1e-15) -> (SI_w) has nothing below order 4 | next: order-4 count (generic Z_4 overdetermined by 3, symmetric Z_4 finite), signs there
# M140 notes

## Engine (09:00)
- `lane/series_engine.py`: complex128, batched float version of X73's `rank_test.py` (same inputs: X64's r4_exact.json,
  X73's res_L45.json; same definitions of M (4x4 W-system with frozen derivative, solved over the series ring) and L
  (H22 with h_FFF := Xi_4(x(s)))). D^j Phi = j! [s^j] Phi(s).
- Controls (`lane/test_engine.py`, internally checked, numerical ~1e-12): level-4 rows vanish at s^0 with
  h_FFF = Xi_4; all seven level-5 rows vanish at s^0 with (M, L) (X73's compatibility lemma) to 1e-15 relative;
  U(1) invariance 1e-15; Xi_4, M, L real on real data.
- `lane/zj.py`: Z_J equations on the real elliptic chart, 14 real unknowns (frame K = Kb > 0, w_0 = 6,
  hF = -exp(z7)); min-norm Gauss-Newton with forward-difference Jacobians; `lane/run_zj.py` staged driver.

## First observations (09:05)
- J = 2 (seed 0): 5 real non-Killing points, D^2 k of both signs (-0.19, -6.65, +5.2, +4.3, +0.76).
- J = 3 (seed 0): the one converged point lies on the symmetric stratum (Re g = Re Q = Im Q1 = J = 0,
  omega_G = l_FG = 0): Fix x symmetric constants, where k, Xi_4, L are even and Dk, D^3 k, D Xi_4, ... vanish
  automatically. Count: Fix has dim 3 at fixed w_0, plus 5 symmetric constants = 8; about 2 real conditions per
  order there, so Z_J on the symmetric stratum has expected dim 8 - 2J (6, 4, 2, 0 for J = 1..4), above the
  generic count 13 - 4J (9, 5, 1, -3). The brief's count misses this excess component; at J = 4 it is expected
  finite, at J = 5 empty: that is M136's stratification (R5_sigma).

## Early test (09:20): both signs at J = 3
- `lane/run_zj.py 64 1 3 60` (`lane/runs/zj_seed1.json`): staged from 64 random starts. J = 1: 64/64 converged, D^2 k
  +37/-27. J = 2: 36/64, +14/-22. J = 3: 2/36, D^2 k = -17.289 and +1.388, both non-symmetric (sym distance ~0.5),
  |Da| = 1.9, 3.5 (guard fine), hF = -0.63, -1.69 (elliptic), mixed parts D^j M(A,A,B) ~1e-11 relative (X75's
  decomposition confirmed numerically), scaled residual 6e-15, 1e-15. Numerical (float64), internally checked.
- D^2 k formula checked (`lane/check_d2k.py`, 1e-14): at Dk = 0, D^2 k / k = 2h_F - a^2 - b^2 - 4(b-a)(c-d)
  - 4(c-d)^2 - 2(cu + dv); on real data with a = alpha + i beta, Dk = 0 gives alpha = 2 Re c and
  D^2 k / k = 2h_F - 8(Re c)^2 + 2(beta - 4 Im c)^2 - 4 Re(c u). u is the only state variable not fixed by
  level 2; the level-5 conditions do not force a sign on Re(c u) through order 3.
