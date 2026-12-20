STATUS 10:55 | now: Task 2 (circle fibre in my engine; GS check) and strict notion at n=0 | since last: Task 1 PROVED at jet level from literal P4 (rows = X156 energy + two moments, exact) | next: circle_fibre.py, radial0.py, gs0.py, result.md

# M294 notes

Start 10:30, limit 4 h (deadline 14:30).

## Task 1: done (exact identities + cited ACCEPTED theorem 68049543)
- `free0.py` (own code, from X162 disk §§1,3; no division by n): rows c_i^(m), m=2,3,4, free axis (k, tau, sigma
  functions of l, D sigma = 2(I2-tau)/k^2), beta_1..3 constant, b through 4 constant. Output `free0_rows.json`
  (sha256 b96643af...), transcript `free0.txt`. Variant `b3fun` (b_3 functions of l): `free0_b3fun.txt`.
- `theorem1.py` -> `theorem1.txt`: (a) c21 = (4/3)E' - B10/3, E = (log k)'^2 + (tau-I2)^2 + k^2/4;
  (b) c20, c30 solve f_2', f_3' (pivots 2k/3, 3k/4); (c) then c32 = -M1, c31 = -2 M2 = X156's moments with
  lam = 2I2, C = 2I2 + B01/2, g = 2E^2 - lam^2 E/2, p = (0, j2/4, 0, 3j2/4), alpha = (B01 b02 + 2B2d + 4I4)/4,
  beta = (3B01 b11 - 8B10 + 12B2c)/24, m = -sigma. Exact, on X156's chart plus the flat case.
- Proof chain: radial eq. deg 1 (pp=0, beta_1 const), deg 2 (beta_2 const); c21 + periodicity -> B10 = 0, E'=0;
  c20, c30 -> f_2', f_3'; c31, c32 -> (1) of 68049543 with periodic m=-sigma -> x=y=0 -> k const, tau=I2;
  closure -> tau=0 -> circle, I2=0, sigma const. Then M278 §3.2.
- Uses only literal P4: X through 3, b through 3 QS (b_3 l-dependence would enter c31,c32 via D b_3), beta through 2,
  radial eq. through 2, terminal rows m=2,3. No (R4), no (R5_0), no P5 row.
- `vs_circle0.py` -> `vs_circle0.txt`: my engine on the circle = circle0.py for all nine c_i^(m) (exact).

## Observations to follow
- (R4) at n=0: D beta_4 = -j2 q R beta_2 + pp2 q (S_2 - <S_2>): l-independent, so solvable iff equal to zero.
  On the circle fibre (pp2 = 0): j2 beta_2 = 0. With M278's solved beta_2 (B2c = -k^2 sigma j2,
  B2d = (j2/2)(k^-2 - k^2)) this gives sigma = 0, k = 1 (ROUND) when j2 != 0. M278 Thm 1(a) "k, sigma free" is
  literal-P5 only. GS by hand: iota(0)=0, iota'(0)!=0 forces |grad psi_2|^2 propto psi_2, i.e. round. To verify.
