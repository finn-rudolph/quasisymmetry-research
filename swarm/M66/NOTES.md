Last updated 2026-11-22 01:41 by M66 (Claude Fable 5.2)

# M66 NOTES (lane memory)

Status: A, C, D, E done and written (result.md); B answered by a hand argument; optional follow-ups below.
columns of stage 10 (and 9) at a GENERAL axis-type jet are identified in complex form (exact, one engine so far);
L = 11 running. Next: second engine cross-check, functionals, re-centring identity (proof + check), then D, C, B, E.

## Conventions

Normal form (M36): chi = z - P x^2/2 + P y^2/2 + h x y + x z + ..., u = (u11 x + u12 y + z, u21 x - u11 y, 1 - x) + ...
(h = -T). zeta = x + i y; Z = the axis coordinate in polynomials Phi(x, y, Z). Complex 2-jet quantities:
    sigma = u11 + i s2 (strain; s2 = (u12 + u21)/2),   eta = -P + i h (Hess_perp chi),   W0 = 4 (h - u12),
    nu = -i (sigma + 2 eta),   mu = sigma + eta,   lambda = eta + 2 sigma.
Invariant jets: sigma = i s, eta = i h, W0 = 2 g, lambda = i (h + 2 s).
Symbol kernel at level n (M63): s(psi), g(f), kk(k); G(c) = g(Re(c zeta^n)), SH(c) = s(Re(c zeta^n)), SB = s(x^n),
K(c) = kk(Re(c zeta^(n-1))) + stream compensation, X(c) = g(Re(nu c zeta^(n-1))) - s(Re(sigma c zeta^(n-1))) + compensation.

## Done

1. (exact, engine G1, all of (P, h, u11, u12, u21) and the general 3-jet and 4-jet symbolic; `a3_structure.py`,
   `runs/a3_L9.txt`, `runs/a3_L10.txt`; n = L - 2) Columns of the nine fibre directions on the z-type rows of
   Phi_(L-4), L = 9, 10:
     G(c)  -> 8 n(n-1)(n-2) Re(sigma c zeta^(n-3)) Z
     SH(c) -> 8 n(n-1)(n-2) Re(nu c zeta^(n-3)) Z
     SB    -> -(W0/2) n(n-1)(n-2) x^(n-3) Z
     K(c)  -> -8 (n-1)(n-2)(n-3) Re(eta c zeta^(n-4)) Z^2 + Z-part
     X(c)  -> (8/3)(n-1)(n-2)(n-3)(n-4) Re(-i sigma eta c zeta^(n-5)) Z^3 + Z^2-part + Z-part
     F(c) := G(nu c) - SH(sigma c): zero on every z-type row (the two invisible directions of level n).
   So the pivots are W0 (real), the complex strain sigma (with nu), the complex Hess_perp chi eta, and the product
   sigma eta: M65's N3 prediction holds. Over R the ranks drop only on S = 0, eta = 0, W0 = 0.
2. (exact, same files) Shear law for the next-to-leading terms: with l = Re(conj(lambda) zeta) = lam_r x + lam_i y,
   lambda = eta + 2 sigma, and p~_j the coefficients of a column in the sheared variable Z' = Z - 2 l:
   K: d_y Lap_2 p~_1 = 0;  X: Lap_2 p~_2 = 0.  I.e. to the top two orders in Z the image is
   Re(c zeta^j (Z - 2 l)^k), k = 1, 2, 3 (plus x^(n-3) Z). In the invariant sector lambda = i (h + 2s): this is the
   common origin of M63's / X39's factors 2(h+2s), 12(h+2s) (ledger U7). The Z-part of X (third order) does not
   follow the shear law (3-jet enters: t0, t1, t2, t4..t7; no 4-jet): 156 / 148 terms, stored in
   `runs/a3_xres_L10.pkl`.

3. (exact; `runs/a3_L11.txt`) Items 1-2 hold at L = 11 as well (constants 4032, 2688, 4480).
4. (exact at 5 random rational general 4-jets, L = 9, 10, 10, 10, 11; `a4_crosscheck.py`, `runs/a4_crosscheck.txt`)
   SECOND ENGINE: the span of G1's nine columns equals the z-type image of the pooled engine (rank 7 = 7 = 7 together;
   control: one changed entry gives 8), and the 11 functionals with 2-jet coefficients kill the pooled image
   (control lambda + 1 fails): all coefficients with Z^>=4; Lap_2 p_3; Lap_2 p_2 + 12 (lam_r d_x + lam_i d_y) p_3.
5. (exact, G1 symbolic, L = 9, 10, 11; `a5_omega.py`, `a5b_div.py`, `a5c_allL.py`, `a5d_mdep.py`, logs in runs/)
   Third-order term of X(c). With m = L - 7, c'' = c5 (-i sigma eta c) the Z^3 coordinate (p_3 = Re(c'' zeta^m)):
       R := d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3)
          = Re( m [ (m-3) A1 + A0 ] c'' zeta^(m-1) ) + 24 m (m-1) r^2 Re( i E_C c'' zeta^(m-3) ),
       E_C = (eta - sigma)(5 eta + 4 sigma),   A1 = -12 (u12 - u21)(5 eta + 4 sigma),
       A0 = (3-jet-dependent complex number)/(-i sigma eta): the general Omega (51 + 50 terms; runs/a5d_A0A1.pkl);
   complex-linear in c'' (one complex alpha serves both X(1), X(i)); affine in m (second difference zero); at m = 2
   the r^2 term is the anti-linear Re(i E_C c'' conj(zeta)). This is X39's canonical form (CF) complexified:
   H -> lambda/i, E -> E_C, 6E - beta -> 3 (5h+4s)(u12 - u21), alpha -> A0; so the all-stage general image is
   conjecturally X39's CF with complex structure constants (verified here at three stages only).
6. Stage-10 functionals at a general jet (from 1, 2, 5): for p = sum p_k Z^k in P_6(x, y, Z), l = lam_r x + lam_i y:
     p_6 (1), p_5 (2), p_4 (3)                                   constant coefficients
     Lap_2 p_3 (2)                                                constant
     Lap_2 p_2 + 12 (lam . grad) p_3 (3)                          2-jet (linear in lambda)
     Lap_2 d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3) - 576 Re(i E_C c''(p_3))   (1)   2-jet (polynomial)
     harmonic part of d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3) - Re(3 A0 c''(p_3) zeta^2)  (2)   3-jet, rational in sigma eta
   = 14.  Invariant sector: 3 + 1 + 1 = 5 (M63's l1..l5); odd sector 5 + 3 + 1 = 9.
7. (exact identities at random rational polynomial pairs, `a6_recentring.py`, `runs/a6_recentring.txt`; hand proof
   in result.md) GENERAL RE-CENTRING IDENTITY: (T) d_z Phi_6(y) = D Phi_5(y)[d_z y] for every polynomial pair with
   chi_9 harmonic; (E) D Phi_5(y)[a.y] = a.Phi_5(y) for rotations, dilation, scaling. Hence on every stage-9 jet in
   axis-type normal form (any 2-jet): c [Phi_6]_(a,b,c) = [D Phi_5(y)[xi(y)]]_(a,b,c-1) for all 21 z-type monomials,
   xi(y) = d_z y + a(y).y. With the z-free rows always filled (first generation, all 2-jets): stage 10 <=> xi(y) is
   tangent to N_9 for some fibre point. M63's proof never used the symmetry.

8. (exact, `a7_T10.py`, `runs/a7_T10.txt`) First generation on the WHOLE level-n kernel, n = 6..9, general 2-jet:
   T(s(psi)) = 2 d_y Lap_2 psi, T(g) = 0, T(kk(Re(c zeta^(n-1)))) = 8(n-1)(n-2) Re(mu c zeta^(n-3)); z-free; stream
   onto P_(n-3)(x, y). So the 7 z-free rows of stage 10 never obstruct (K28's open part), at any 2-jet.
9. (numerical on exact data, `c1_graded.py`, `runs/c1_cert.txt`, `runs/c1_samples.txt`) Graded residuals
   r_6 <= ... <= r_1 (rows with z-exponent >= c modulo the projected image) at 43 real stage-9 jets of M36
   (2 certified, 41 float64): at all 21 general jets with strain and at the 4 non-invariant jets over symmetric-type
   2-jets EVERY graded piece is non-zero, already r_6 = |[Z^6]Phi_6| (3e-8 .. 1e-3 of |b|; float noise 1e-13 at the
   10 jets with S = 0, which extend). At the 8 invariant jets [Z^6] = 0 (odd-type functional), first non-zero piece
   r_5 = [x Z^5] (M63's l1). Signs of the six constant functionals [Z^6], [xZ^5], [yZ^5], [x^2Z^4], [xyZ^4], [y^2Z^4]
   on the 21 general jets: 9+/12-, 8/13, 13/8, 12/9, 7/14, 12/9: no definiteness.
10. (exact, interval arithmetic; `c2_cert10.py`, `runs/c2_cert10_a.txt`, `runs/c2_cert10_ell.txt`) CERTIFIED: the
   6-jets of M36's two certified real stage-9 jets (Theorems 4, 4') do not extend to stage 10. On the Krawczyk box:
   [z^6]Phi_6 = -0.0011614248... (jet a), all six coefficients with z-exponent >= 4 exclude 0 (both jets);
   rank B = 440 on the box (||M0^-1|| R1 max|dB/dx| <= 2.3e-30, 1.9e-27), so the fibre is the 23 named directions,
   whose columns have no coefficient with z-exponent >= 4 (items 1, 8). First exact stage-10 statement on Y'
   (K5: "float evidence only"). Unrefereed. Note: B has kernel 21, not 23, at the stored point (not an exact
   solution of levels <= 3); the block must be built at an exact solution next to it.

11. (exact, `a9_m63check.py`) G1 on invariant jets reproduces M63's refereed formulas: l1..l4 kill X(-i),
   [x^3z^3] = 2240 h s, l5o = Omega identically (invariant 3-jet symbolic).
12. (exact at points, `runs/d1_strata.txt`) Strata, L = 8..11: cokernel 14 at stage 10 everywhere tested; fibre 10
   on W0 = 0, 11 on eta = 0 (filtration 7, 4, 2 kept), filtration 7, 2, 0 on S = 0 (coker 4 at L = 8).
13. (hand proofs, result.md Sec. 6) E: Theorem G needs (AXG'_10), which contains no invariant jet; G* with weight
   exp(a x~) has a hypothesis (A^a_L) without invariant jets (A_a = a g s E there); for arcs "no curve of stage-10
   jets" suffices (Prop. Z).
14. result.md written (first full version, 2026-11-22 01:41).

## Plan

A. remaining: L = 11 (running); second engine (pooled, rational points; jetsys numeric); the 14 functionals;
   re-centring identity (hand proof, exact check).
D. strata with named directions (which direction is lost where; who takes over).
C. the 14 functions on M36's Y' jets graded by z-exponent; Prop. T inside the 14; first integrals.
B. odd sector at invariant stage-9 jets; pitchfork at real H points (M56, M65).
E. write-up.

## Dead ends

(none yet)
