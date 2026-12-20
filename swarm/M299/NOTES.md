STATUS 11:30 | now: independent validation (V2: Laurent engine mod p on the raw rows), then write the proof | since last: THEOREM in sight: on the stratum Riccati+Q2+C32 force u constant. Proof = (T1) Q2 allows poles of w only over e^{i phi} in {0,inf}, w = ±i/(l-l0)+..; (T2) there C32 has the unremovable coefficient 12 i A (A^2-1) l^-5 (exact, sympy); (T3) Res_v(g1,g2) != 0 so a non-conic solution is algebraic and must have a pole. V1 passed | next: V2, write proof.md, result.md

# M299 notes

Start 11:00 EST, deadline 15:00 EST (20 Dec 2026).

## Conventions
- w := u/2 - n (so G = w^2 e^2; w = 0 is G = 0; conic: w = omega - n constant).
- Stratum coordinates: K and S := -K sigma = e sin(phi) on the conic S^2 = -K^2 + 2AK - 1. D K = -S u, D S = (K-A) u.
  (p, Y) = w (a, b), a = -S/K, b = A - 1/K, x = n S / K.  e never appears, only e^2 = A^2 - 1.
- M_B = Rot(alpha) M_0 Rot(-beta), phi = 2 beta, alpha' = I_2 + w A (Lemma 1 of M277 on the stratum).

## Done
1. `rows.py`: the three rows on the stratum as polynomials in (S, K, 1/K, A, n, w_0..w_5, constants):
   Q2 42 terms, C32 365, Q3 1154. Only even powers of k occur. Pivots: (8/3) e^2 w for w'' in Q2,
   (K/3n) e^2 w for w'''' in C32, -(2S/3n) e^2 w for w^(5) in Q3.
   The c-constants enter only through span(1, K, S) in C32 and span(1, K, S, p, Y) in Q3 (printed by rows.py).
   V1 (`check_rows.py`): equal to p4lib's raw rows at 6 random points mod 1000003. PASS.
2. `pole.py`: Laurent expansion of the rows at a pole of w (z = e^{i phi} -> infinity): w = i/l + a0 + a1 l + ...,
   xi := K + iS - A = 8 e^2 l^-2 exp(2i int (n + a0 + ...)).  Q2[l^-4], Q2[l^-3] vanish identically (balance and
   resonance r = 1); resonances r = -1, 1, 2 (hand); Q2[l^-2] is the compatibility condition at r = 2.
3. `lowest.py` (exact, sympy over Q(i)): C32[l^-5] - ((A^2-1)/n) Q2[l^-1] = 12 i A (A^2-1) modulo Q2[l^-2];
   Q3[l^-6] - (6i(1-A^2)/n) Q2[l^-1] = 72 A (A^2-1) modulo Q2[l^-2].  So no formal pole solution exists.
   `polesys.py`, `polesub.py`: the same seen by msolve (unit ideal mod 65521 for every subsystem that contains Q2
   and the c-free coefficients of C32 or of Q3).
4. `reduce.py`, `show_g.py`: g1 (C32 reduced by the Q2 flow) has 193 terms and is QUADRATIC in v = w';
   g2 has 1305 terms, degree 4 in v.  The top-weight parts (w -> 1, v -> 2) of C32 and Q3 reduce to zero
   (the homogeneous system is compatible); the actual tops are  g1 ~ -6 e^2 w v^2 / K  (weight 5) and
   g2 ~ (weight 6, v^0 coefficient -16 (A^4-1) (3 - 5AK + 2K^2) w^6 / K^3).  So Res_v(g1, g2) has top part
   (6 e^2 w/K)^4 (16 (A^4-1)(3-5AK+2K^2) w^6/K^3)^2 != 0: a non-conic solution is algebraic.

## Next
- V2: independent Laurent engine mod p on the raw rows (check 12 i A (A^2-1)).
- proof.md, result.md.  Two-row version (Q2 + C32 only): algebraicity from Res_v(g1, X g1) with weights (1, 3/2).
