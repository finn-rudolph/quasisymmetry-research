module

public import QS.Lib.ClockCurveExclusionCircle
public import QS.Lib.ClockCurveExclusionAngular

/-! The outstanding final projections in the quadratic and complex
charts. These are purely algebraic over ℂ(X). The three equations
are the exact original packed Q₂ and reduced C,M, with D implemented
by a quotient rule. No Taylor curve or analytic premise occurs here. -/

public section

namespace QS.ClockCurve.Rational

open Curve

/-- O, complex side. The calculation in angular.py uses only Q and C.
Use the sum and difference of ±k coefficients, divided by g−t for
the latter, for 1 ≤ k ≤ 5. -/
theorem complex_elimination (P : Parameters) (g t S H D R : ℂ)
    (hn : P.n ≠ 0) (hg : g ≠ 0) (ht : t ≠ 0) (hd : t ≠ g) (hh : H ≠ 0)
    (hr : R*(g*t) = S) (he : P.n^4 = 4*(S^2-g*t)*(H-1)^2)
    (hB : Complex.I*P.b11 = -3*(g-t)/2)
    (hΔ : P.b02-P.b20 = -1/2-3*g-Complex.I*P.b11)
    (hC : 6*(P.c30-Complex.I*P.c21-P.c12) = 58*g^2+8*g+1)
    (hC' : 6*(P.c30+Complex.I*P.c21-P.c12) = 58*t^2+8*t+1)
    (hb : 2*P.b02 = D-3*(g+t)/2-P.pp)
    (hW : 36*(P.n*P.I₂) = -17*(g+t)-55+12*S+45*D+6*R)
    (hp : 18*P.pp = -17*g*t+2-6*S-9*D+36*(P.n*P.I₂)+6*R*(g+t))
    (h : Equations P (Complex.I*P.n)
      (jets P.n (Complex.I*P.n) (complexData P.n g t S H D))) : False := sorry

/-- O, real side, including K. Use the three polynomials from pull.py
of degrees 2,5,8, the Z=0 exception and six minors in real.py.
L=2(1-v), D=D₀. The final four univariate resultants have common
factor m⁵⁹(4m+1)⁶¹. -/
theorem real_elimination (P : Parameters) (g L D a v m b d : ℂ)
    (hn : P.n ≠ 0) (hg : g ≠ 0) (ha : a ≠ 0) (hm : m ≠ 0)
    (hv : v ≠ 0) (hv' : v-1 ≠ 0) (hv'' : 24*v-7 ≠ 0) (h₄ : 4*m+1 ≠ 0)
    (hL : v = 1-L/2) (hμ : a = P.n^2/(16*g)) (hq : a^2 = m^2*v*(v-1))
    (hB : P.b11 = 0) (hc : P.c21 = 0)
    (hΔ : P.b02-P.b20 = -1/2-3*g)
    (hC : 6*(P.c30-P.c12) = 58*g^2+8*g+1)
    (hD : D = 2*P.b02+P.pp)
    (hp : 6*(2*g-1)*(g+1)*L + (45*g+9)*D + 106*g^2 - 34*g + 4 -
      36*(g+1)*(P.n*P.I₂) + 18*P.pp = 0)
    (hb : b = -8*g*((2*g+1)*L-2*D-9*g-1)/P.n)
    (hd : d = 8*g*(-(2*g-1)*D-6*g^2+4*g)/P.n)
    (h : Equations P (-Complex.I*P.n*(-1))
      (jets P.n (-Complex.I*P.n*(-1)) (orbitData a v m b d))) : False := sorry

end QS.ClockCurve.Rational
