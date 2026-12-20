STATUS 13:13 | now: Lemma T for the shear (theta form, explicit boundary term, polynomial certificate) | since last: lemmaT_closure proved (linearized (V) + rows -> two relations; boundary term r sin t/sqrt q); numerical check committed | next: lemmaT_shear, result.md

# M306 notes

Plan (J2_leanready §9 order, compressed into three layers):
1. Geometry (named sorry lemmas, exact statements): closure of the meridian (J1.6.4, t-form) and the
   transfer `shear_transfer` (L0, A, B, C, FV, 7.1-7.5, C.4 in t-form): shear = κ · CΦ, κ ≠ 0, rows (B).
2. C' (general strength -> unit) and the orientation lemma: proved, pure algebra under the integral.
3. Claim D (unit, P>0, A>0): named lemma, decomposed as far as time allows.

13:13 lemmaT_closure proved. Route: (V) in polynomial form (4K = Pm(2-v), P^2m^2(v^2+4v+4e^2) = 16,
4A^2 = P^2m^3v(1-e^2)) differentiated along the path (eventual equality + HasDerivAt.unique), then
`shape_lin` (cofactors from sympy, check/lt_poly.py) gives R1: m v e1 + e(2+v) m1 = 0 and R0.
Pointwise: De e1 + Dv v1 + (m1/2m) f = d/dt[r sin t/sqrt(1+v+e cos t)], r = 2e1 + 2e m1/m.
lemmaT_shear: in the half-angle variable the boundary term is
e1 [-(P^3 m^2 v^2/8) S/(sqrt v (U - alpha) W) + P/(2(e^2-1)) sqrt v S/W], alpha = A^2/m,
W = sqrt(v+U) (check/lt_shear.py); needs also R2: P m^2 (v^2-4e^2) e1 = 8e(v+2).
