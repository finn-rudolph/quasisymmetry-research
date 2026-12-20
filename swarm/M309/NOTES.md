STATUS 13:45 | now: done (result.md written) | since last: GS order 5 = strict P8 at 3 rational samples; gs5.py symbolic stopped by timeout (unfinished) | next: none (lane ends)

# M309 notes

Start 12:17 EST, deadline 14:17 EST (2 h). Cores 14-15, 3 GB.

## Done (all exact, internally checked; GS is the derivation independent from the equations on)
1. `radial.py` -> `radial.txt` (70 s). Own sympy derivation of (D + omega R) beta = p_psi (S - <S>) at n = 0,
   S = (G + omega I)/b^2, G from the mean condition, beta_d(l) general, b general through 7. Closed forms of
   degrees 1..7 asserted. On the strict P5 fibre: (R6)_0: j2 R beta_4 = pp4 q (S_2 - <S_2>) (the brief's guess is
   right); (R7)_0: j2 R beta_5 = pp4 q S_3 + pp6 q^2 S_1 - j4 q R beta_3. R on degree 5: det 225 (so (R7) vacuous
   at P6). Fibre right sides -> scratch/M309/radial_fibre.json.
2. `boozer6.py` = X87 boozer.py + STRENGTH[6] (diff: only that). `rows.py` -> `rows.txt` (1 s): c_mj, m = 2..6,
   circle, n = 0, sources as in M294 review/x87_n0.py one order up. -> scratch/M309/rows_circle_6.json.
3. `solve.py` -> `solve.txt` (40 s). Strict P5 fibre reproduced. m=5: I6, beta_4 mod q^2. (R6)_0:
   c30 = (96 b20^2 - 68 b20 + 59)/96, c12 = -(96 b20^2 - 188 b20 + 61)/32, c21 = c03 = -f3. m=6 rows: matrix in
   beta_5 = R/7 (det 225/7^6), beta_5 unique. (R7)_0: rank 6 in (e40..e04, f4, pp6):
   e31 = e13 = 4 f3 (b20 - 1), f4 = -f3 (2 b20 - 1), e40, e22, e04 = explicit in (b20, j2, j4, pp6).
   Not read: b_4, f_4, b_5, f_5 at P6; b_5, f_5, b_6, f_6 at P7.
4. `gauge.py` -> `gauge.txt`: theta_B -> theta_B + t1 q acts (first order exact through degree 4) as
   dc21 = dc03 = t1, df3 = -t1, de31 = de13 = -4 t1 (b20 - 1), df4 = t1 (2 b20 - 1) (Y_2 = -(2 b20 - 1) uv from the
   engine): exactly the odd line of P6 and P7. Coordinate artifact (disk.md §1 gauge c03 = 0).
5. `gs3.py` -> `gs3.txt` (340 s). GS psi_3..psi_5, Boozer disk map through degree 4 (kinematic up to O(rho^6):
   u^2 + v^2 = 2 psi, det = F/R, b = F/R, binormal = Z), symmetric gauge. Toroidal-flux compatibility fixes f3
   (FF' at q^3). Results: b_3, b_4 (even), I4 = j2, I6 all EQUAL the strict P6/P7 values with b20 = 1 - C,
   j2 = i1/2, j4 = i2/4, pp4 = P2, pp6 = P3; odd data 0. PASS.

6. `radial8.py` -> `radial8.txt` (215 s): degree 8 at pp = 0, closed form asserted; (R8)_0 on the fibre
   j2 R beta_6 = pp4 q (S_4 - <S_4>) + pp6 q^2 (S_2 - <S_2>) - j4 q R beta_4.
7. `rows8.py` -> `rows8.txt` (10 s): m = 2..7 (b_7, beta_6, j6, I8, pp6 added at run time). m <= 6 rows have the
   same term counts as rows.txt. `solve8.py` -> `solve8.txt` (550 s, mostly parsing), gauge f3 = 0: P6, P7 as
   before; m = 7 rows: matrix (R/8 | I8 column), rank 7: I8 fixed (reads j6, pp6), beta_6 mod q^3.
   (R8)_0: rank 6: g41 = g05 = -f5, g23 = -2 f5 (t2 orbit), g50, g32, g14 explicit in (b20, j2, j4, pp6);
   no j6, no pp8.
8. `gauge.py` extended with the t2 orbit (g41, g23, g05, f5) = t2 (1, 2, 1, -1).

## Structure seen
- The m-rows read beta_{m-1} only through R beta_{m-1}/(m+1) (matrix = R/(m+1) at m = 6; m = 5 likewise with the
  q^2 kernel), and (R_{m+1})_0 reads it only through j2 q R beta_{m-1}. So rows(m) + (R_{m+1})_0 eliminate
  beta_{m-1}: one condition set on b_{m-2}, f_{m-2}, matching GS at degree m+1 (which fixes psi_{m-1}).
- Strict P_N (N = 5, 6, 7) = GS truncation through shape degree N-3 (mod t1 gauge), with b_{N-2}, b_{N-1},
  f_{N-2}, f_{N-1} free (not read). So: larger than GS truncations at every fixed order, but converging (lag 2).

9. `rows_b5fun.py`, `oq3.py` -> `oq3.txt`: non-QS b_5(l): m = 5 rows read only b_5' (linearly); with beta_4 and
   I6 constant the b_5' terms vanish; the l-mean of (R6) is the QS (R6)_0. No strict P6 extension off the P6
   relations, even with non-QS b_5.
10. GS order 5: `gs5q.py` (all at once) and `gs5f.py` (degree by degree) at sample (3/7, -2/5, 5/11, -1/3, 2/9):
   all 22 coefficients of b_2..b_5, f_2..f_5 = strict P5..P8. PASS both. Samples 2 (-1/5, 3/4, -2/7, 5/6, -7/3)
   and 3 (11/13, -5/3, 1/4, -3/8, 6/5): `gs5f_2.txt`, `gs5f_3.txt`, PASS. Order 5 is CLAIM (sample points).

## Dead ends
- `gs5.py` (symbolic profiles, all psi_j unknowns at once): too slow (> 50 min, killed by SW_TIMEOUT, no output).
  Use `gs5f.py sym` (degree by degree) instead; not run for lack of time. `gs5.txt` holds only the stop message.
  `cmp8.py` (comparison for gs5.py's output) is therefore unused.

## If continued
- `gs5f.py sym` with interleaving (fix f3 at map degree 3 before solving psi_5, psi_6) to make order 5 exact.
- A general proof of "rows m + (R_{m+1})_0 = GS degree m+1 through the Boozer map" on constant data (result.md §6).
