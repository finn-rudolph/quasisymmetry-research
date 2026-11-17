# M34 NOTES (Lemma F at a crossing with W = 0)

**Status (17 Nov, round 1):** indicial analysis of M25's (L13) at an axis-type point with a SIMPLE zero of g done at the
linear level: factors again universal. Proof write-up (remainders, starting order), higher-order zeros, (AX0) tests: to do.

## Set-up facts (hand, checked against M27's table)

- Where g(x0) = 0 but g is not identically 0 on l: all line functions (k, h, a, g, s) are real-analytic at x0 if u is
  continuous / C^1 (a = -G_par/G_perp is a bounded quotient of analytic functions of x; s from (E0)), and (L13) holds on the
  whole interval (polynomial identities valid where kg != 0, extended by continuity). So Lemma-F-type analysis of (L13) is
  legitimate at a zero of g. What (L13) does NOT contain at x0: the regularity conditions "numerator of gamma_(n+4) vanishes
  where V00 = -2gk(a+i) vanishes" (n = 1, 3, ...): extra pointwise conditions, automatically in the (chi, u) jets.
- In M27's adapted variables (m, a, s), background m_s = 1 + pX (k0 = 1), s = 0, a = a_1 X + a_2 X^2 + ...:
  g0 = 2 a_1 + 4 h0, so g(x0) = 0 <=> a_1 = -2 h0;  then g_1 = -4 (a_2 + h0 + h0^3), k_1 = 1 + 3 h0^2, h_1 = -2 (h0 + a_2).
  In general g_(i-1) is affine in a_i: a zero of order M of g fixes a_1..a_M as polynomials in h0.
- Nestedness (psi - psi(Gamma) of one sign off the axis) forces the order of the zero of a at x0 to be ODD. Hence
  g0 = 0, h0 = 0 => a_1 = a_2 = 0 => g_1 = 0. So a SIMPLE zero of g at the crossing has h0 != 0 (rank Q = 1, psi_xx = 2 h0).

## Round 1: simple zero of g, linear level (EXACT over Q, j symbolic; `f0_fuchs.py --M 1`, `f1_explore.py`)

Perturbation of the symmetric family with the same a(x): N = m - m_s = sum n_r X^(j+2+r), s = sum sig_r X^(j+r).
E := a_2 + h0 + h0^3 = -g_1/4. Lowest coefficients of the linearised equations:

    gen 0:  R1[X^(j-1)] = 64 h0 j sig0;   T11_re[X^(j-1)] = -64 E j (j-1) [(64 h0^2 - 1) sig0 + 2 h0 (j+1)(j+2) nr0]
            => sig0 = 0, nr0 = 0                                  (pivots h0 j, h0 E j (j-1)(j+1)(j+2))
    gen 1:  R1[X^j], T11_im[X^j], D11_im[X^(j-1)] all say  2 sig1 = -(j+2) ni0;  T11_re[X^j], D11_re[X^j]: nr1 = h0 ni0
            (rank 2 on (ni0, sig1, nr1): ONE mode survives; in second-jet terms it is delta r = 0, delta t = delta h)
    gen 2:  after R1[X^(j+1)] (solve sig2, pivot 64 h0 (j+2)):
            T11_im[X^(j+1)] = -32 (j+1)(j+2)(j+3) E^2 ni0,   D11_im[X^j] = 32 j (j+1)(j+2)(j+3) E^2 ni0,
            D11_re[X^(j+1)] = -128 h0 j (j+1)(j+2)(j+3) E^2 ni0   (the last also uses T11_re[X^(j+1)] for nr2)
            => ni0 = 0.

So the indicial factors are universal again ((j+1)(j+2)(j+3) g_1^2 / 16): NO resonance at a simple zero of g; the
non-degeneracy conditions are h0 != 0 and g_1 != 0. Sanity: `--M 0` reproduces M27's table (iv).

## Next
1. Remainder orders and the starting order j0 for the simple zero (nonlinear check as M27 fx3/fx4).
2. M = 2, 3 (higher-order zero), and h0 = 0 (then a ~ a_3 X^3, M >= 2).
3. (AX0) in the (chi, u) jet model at second jets (0, h, 1, h, 2s - h): slices mod p, stages 9-11.
4. g identically 0 near x0: what remains of (R*), (S0).
