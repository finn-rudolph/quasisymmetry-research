STATUS 11:28 | now: done, result.md written, synced | since last: Task 2 done (own engine + ambient + GS), engine = X162 on free axis, cert1 (chart-free certificate), full rerun of run_all.sh identical (exit 0); no INBOX.md | next: nothing (lane finished)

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

## Task 2: done
- `circle_fibre.py` -> `circle_fibre.txt` (my engine, betafun rows, circle): induction m=2,3,4 (c_0 = (mk/(m+1)) Df_m
  + constant; c_i, i>=1, free of f_m), and all M278 §3.2 constants re-solved: beta_1 = 0, pp2 = 0, I2 = 0,
  B2c = -j2 k^2 sigma, B2d = j2(k^4 sigma^2 - k^4 + 1)/(2k^2), 2I4 = j2(k^-2 + k^2(1+sigma^2)), beta_3 solved
  (matrix det 9/625), free: f_2, f_3, f_4, b, k, sigma, j2.
- `amb0.py` -> `amb0.txt`: M278's own map X_1..X_4 (from circle0.py) with M278's constants, tested by the primary
  equations in R^3 (J = S, |B| = b, B.X_l = G, B.X_theta = I through 4, beta_1 = 0, beta_2, div B, (curl B) x B =
  grad p through degree 2). All pass. Covers the constants of shape degree <= 3 (sufficiency); not beta_3.
- `radial0.py` -> `radial0.txt`: radial equation at n=0 degrees 1..5 (own code), mean identity checked.
- `gs0.py` -> `gs0.txt` (done): GS with iota(0)=0: round psi_2, shift C free, Boozer disk to second order:
  b20 = 1-C, b11 = 0, b02 = 1-3C, f_2 = 0, pp4 strict = GS value: equals the strict fibre (k = 1, sigma = 0).

## Validation and housekeeping (11:00-11:28)
- `xcheck_x162.py`: my rows with symbolic n (`freen.py`) = X162 `cartesian.py` on all nine coefficients, free axis.
- `n0_restrict.py`: n=0 rows = specialization of the symbolic-n rows.
- `cert1.py` -> `cert1.txt`: theorem1's moment identities without the chart: (2x)^a F, (2y)^b F in (E', E'', E''')
  by pseudo-division (remainder 0), F = 0 on x = y = 0.
- Row tables moved to `scratch/M294/` (regenerable; sha256 in result.md §9). `run_all.sh` reruns everything;
  rerun 11:21-11:27 gave identical transcripts and hashes.
- Exploratory files ana3.py, match.py, ana3_sub.json deleted (superseded by theorem1.py).

## Observations to follow
- (R4) at n=0: D beta_4 = -j2 q R beta_2 + pp2 q (S_2 - <S_2>): l-independent, so solvable iff equal to zero.
  On the circle fibre (pp2 = 0): j2 beta_2 = 0. With M278's solved beta_2 (B2c = -k^2 sigma j2,
  B2d = (j2/2)(k^-2 - k^2)) this gives sigma = 0, k = 1 (ROUND) when j2 != 0. M278 Thm 1(a) "k, sigma free" is
  literal-P5 only. GS: iota(0)=0, iota'(0)!=0 forces |grad psi_2|^2 propto psi_2, i.e. round. Verified in
  circle_fibre.txt (strict section) and gs0.txt.
