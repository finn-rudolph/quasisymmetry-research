# Fork E log (equal-rate results)

## Step 1: reruns (review raw table), cores 2-3, 1 GB cap
All five byte-identical to the committed transcripts; peak RSS 140 MB each.
- static_equal.py review: 1.6 s, identical to static_equal_review.txt
- static_moments.py review: 1.0 s, identical to static_moments_review.txt
- lower_bound.py review: 6.7 s, identical to lower_bound_review.txt
- short_symbols.py review: 13.3 s, identical to short_symbols_review.txt
- tie_next.py review 10: 26.0 s, identical to tie_next_review.txt
Outputs: review/E/*_rerun.txt (+ .err with timing).

## Step 3a: own physical chart (own_phys.py, own_coeffs.py), no lane chart code
Rows: X84 review/eng.py via review/c2/own_lib.raw_table; own physical derivation E = tD (not frozen speed),
own jets C_{k+1} = E C_k - 2k lam C_k, D2 from C3, C3 from W11. Build 7.5 s, coefficient run 6.8 s, 140 MB.
- C3 Laurent part = (4 - omF) A^2 / T = F; pivots 8c (D2), 32d (C3): matches the Free chart's C3 + F.
- W30, W31, W11, H41, H42 have NO T^-1 part; H30's is -(4/3)(2 lFG + omF omG) A^3/T = -(4/3) K0 A^3/T.
- All lower.md coefficient facts reproduced: H covector denominators 3(4hr+h+r); J_A covector denominators
  (h+1)(r+1)(4hr+h+r); corrected A-coefficients 0 identically in rates; J_A, J_T constants 0; J has no pure (n,z)
  term to degree 3; on the W30 graph at equal rate: corrected H z^2 = 0, T = -1/6; corrected J/A z^2 = -64;
  J_T z-coefficient 0; v z coefficient 0. W31 on the W30 graph: z, A, T coefficients 0 at equal rate.
- Short symbols: physical T-constant -3/2 and rhs 3*(-7)*S/T = 7/2 (frozen: -11/2 and -1/2; the two J differ by
  24 (T(c+d) - A) H30reg); both give z^2/T = -5/64.

## Step 3b: moment identities and static division (own extraction)
- own_moments.py (1.0 s): static parts extracted directly from the referee rows (a = 0, minimal t-shift),
  3 H30 + 2 C3'' = 32 (c1 d1)'', W31 - C3''' = -32 (c1 d1)''', 3 H30' + W31 + C3''' = 0: all exactly zero.
  Static rows are profile-free (C3 5 terms, H30 7, W31 8). Output own_moments.txt.
- own_static.py part (b) (part (c) in sympy was too slow; killed, redone in flint as own_double.py): on the own physical rows at F = 0, U = 1/8 + kc, z = kU + b0, V = 1/8 - kd + ne,
  W30 solved for ne: W31 and H30 vanish through degree 2 and their cubics are exactly
  -96 c^2 b0^2 (8 b0 + k)/((c-d)(c+d)) and -128 c^2 b0^2 (8 b0 + k)/(3(c-d)) (the lane's).
- Lane citation detail: the G form of lower.md is printed in lower_tie_bounded_{review,lane}.txt (tracked, not
  linked from lower.md); lower_tie_review.txt is a timed-out run (marked unused in NOTES).

## Step 3c: weight-four identity on the own physical rows (own_double.py, flint; 1.0 s each)
At (c,d) = (2,3) and (3,7), omF = 4 (F = 0), all other profiles symbolic, weights (v,z,A,T) = (1,1,2,4), W30 solved
for V: the physical J = 3 E H30reg + W31 vanishes below weight 4 and its weight-4 part is exactly -64 A z^2
(no A v^2, A v z, A^2, T terms). Equals X84's -64 A z^2/3 for E H30 + W31/3 (frozen and physical J differ by
24 (T(c+d) - A) H30reg, weight >= 5). W31's weight-3 form equals X84's Gamma exactly
(8 z (v - 128 c z)^2 + [5 (v - 128 c z) - 512 hF omG z] A, times 3/(512 (c-d)(c+d))).
Outputs own_double_2_3.txt, own_double_3_7.txt.

## Step 3d: the m = 1/3 tie on the own physical rows (own_tie.py, flint; 2.1 s each)
Positions (2,3) and (3,5), all profiles symbolic, A = y u^4, T = y u^6, z = Z u^3, 16U - 2 = uR,
V = (U - F + n)/(16U - 1), F = (4 - omF) y u^2, n solved from W30 (starts at u^3).
- W31's first u-order is 5, equal to -3G/(512(c-d)(c+d)) evaluated, G = -8R^2 Z - 5Ry + 256 Z (o-4) y (lane's G).
- The lane's H41 and H42 combinations vanish identically through u^8; at u^9, after R = qZ, y = -64Z^2/5,
  o = 4 - 5q(q-8)/2048: H41 -> 4Z^3/3 and 64Z^3/75, H42 -> 4Z^3/15 and 16Z^3/75, i.e. exactly
  8Z^3(c+d)/(5cd) and -8Z^3(c-d)/(5cd) at those points (q drops out).
- lower_tie.py review 10 reproduces lower_tie_bounded_review.txt byte for byte (8.0 s).
