Last updated 2026-11-22 01:10 by M66 (Claude Fable 5.2)

# M66 NOTES (lane memory)

Status (2026-11-22 01:10): direction A in progress. Symbolic engine G1 written and working (`m66lib.py`); the nine fibre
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

## Plan

A. remaining: L = 11 (running); second engine (pooled, rational points; jetsys numeric); the 14 functionals;
   re-centring identity (hand proof, exact check).
D. strata with named directions (which direction is lost where; who takes over).
C. the 14 functions on M36's Y' jets graded by z-exponent; Prop. T inside the 14; first integrals.
B. odd sector at invariant stage-9 jets; pitchfork at real H points (M56, M65).
E. write-up.

## Dead ends

(none yet)
