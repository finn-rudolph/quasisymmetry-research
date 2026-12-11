module

public import QS.Proofs.LogPoleCoordinates
import Mathlib.Tactic

/-! Strict order comparisons for the three quadratic faces and their derivatives. -/

@[expose] public section
namespace QS.TStar.LogPole
variable {F : Type} [Field F]

abbrev Above (v : AddValuation F (WithTop ℤ)) (n : ℤ) (a : F) := (n : WithTop ℤ) < v a

namespace Above
variable {v : AddValuation F (WithTop ℤ)} {d e : ℤ} {a b : F}

theorem lower (h : Above v e a) (he : d ≤ e) : Above v d a := (WithTop.coe_le_coe.mpr he).trans_lt h
theorem add (ha : Above v d a) (hb : Above v d b) : Above v d (a+b) := v.map_lt_add ha hb
theorem sub (ha : Above v d a) (hb : Above v d b) : Above v d (a-b) := by
  rw [sub_eq_add_neg]; exact ha.add (by simpa [Above] using hb)
theorem mul (ha : Above v d a) (hb : (e : WithTop ℤ) ≤ v b) : Above v (d+e) (a*b) := by
  simp only [Above,WithTop.coe_add,v.map_mul]
  exact WithTop.add_lt_add_of_lt_of_le WithTop.coe_ne_top ha hb
theorem mul_left (ha : (d : WithTop ℤ) ≤ v a) (hb : Above v e b) : Above v (d+e) (a*b) := by
  rw [add_comm,mul_comm]; exact hb.mul ha

/-- Rational coefficients preserve a strict comparison, including when the coefficient vanishes. -/
theorem scale [Algebra ℂ F] (ha : Above v d a) (vc : ∀ c : ℂ, c ≠ 0 → v (algebraMap ℂ F c) = 0) (r : ℚ) :
    Above v d ((r:F)*a) := by
  have h : (r:F) = algebraMap ℂ F (r:ℂ) := by simp
  by_cases hr : r = 0
  · simp [hr,Above]
  rw [Above,v.map_mul,h,vc _ (by exact_mod_cast hr),zero_add]
  exact ha

theorem of_square (ha : Above v (2*d) (a^2)) : Above v d a := by
  rw [Above,v.map_pow] at ha
  cases eq : v a using WithTop.recTopCoe with
  | top => simp [Above,eq]
  | coe i =>
    rw [eq,← WithTop.coe_nsmul,WithTop.coe_lt_coe] at ha
    rw [Above,eq,WithTop.coe_lt_coe]
    simpa using ha

end Above

def quad (a b u s : F) := (32*a+28*b)*u+(28*a+64*b)*s
def first (a b h : F) := quad a b a b+8*h
def second (a b h : F) := -64*a^2-112*a*b-24*b^2-16*h
def fourth (a b h : F) := -14*a^2-(113/3)*a*b-44*b^2-(11/3)*h

variable [Algebra ℂ F] [CharZero F] {v : AddValuation F (WithTop ℤ)} (vc : ∀ c : ℂ, c ≠ 0 → v (algebraMap ℂ F c) = 0)

omit [CharZero F] in
include vc in
private theorem quad_high {d e : ℤ} {a b u s : F} (ha : Above v d a) (hb : Above v d b)
    (hu : Above v e u) (hs : Above v e s) : Above v (d+e) (quad a b u s) := by
  have A := (ha.scale vc 32).add (hb.scale vc 28)
  have B := (ha.scale vc 28).add (hb.scale vc 64)
  simpa [quad] using (A.mul hu.le).add (B.mul hs.le)

include vc in
theorem face_improvement {n : ℤ} {a b h : F} (ha : (n : WithTop ℤ) ≤ v a)
    (p : Above v (2*n) (first a b h)) (r : Above v (2*n) (second a b h))
    (s : Above v (2*n) (fourth a b h)) : Above v n a ∧ Above v n b ∧ Above v (2*n) h := by
  have b2 : Above v (2*n) (b^2) := by
    have hb := (r.add (p.scale vc 2)).scale vc (1/104)
    convert hb using 1
    norm_num [first,quad,second]
    ring
  have B := b2.of_square
  have ab : Above v (2*n) (a*b) := by simpa [two_mul] using Above.mul_left ha B
  have a2 : Above v (2*n) (a^2) := by
    have H := ((((s.scale vc 24).add (p.scale vc 11)).add (ab.scale vc 288)).add
      (b2.scale vc 352)).scale vc (1/16)
    convert H using 1
    norm_num [first,quad,fourth]
    ring
  refine ⟨a2.of_square,B,?_⟩
  have H := (((p.sub (a2.scale vc 32)).sub (ab.scale vc 56)).sub (b2.scale vc 64)).scale vc (1/8)
  convert H using 1
  norm_num [first,quad]
  ring

omit [CharZero F] in
private theorem diff_num (E : Derivation ℂ F F) (n : ℕ) [n.AtLeastTwo] : E ofNat(n) = 0 := E.map_natCast n

omit [CharZero F] in
private theorem quad_deriv (E : Derivation ℂ F F) (a b u s : F) :
    E (quad a b u s) = quad (E a) (E b) u s + quad a b (E u) (E s) := by
  simp [quad,E.leibniz,diff_num,smul_eq_mul]
  ring

include vc in
/-- Two derivatives of the first row control the two last orders. Only the
first jets of the vector field on a,b are required modulo order 4n. -/
theorem differential_improvement (E : Derivation ℂ F F) (reg : ∀ f, v f ≤ v (E f))
    {n : ℤ} (n0 : 0 ≤ n) {a b h z : F} (Eh : E h = z)
    (ha : Above v n a) (hb : Above v n b) (hh : Above v (2*n) h)
    (p : Above v (4*n) (first a b h)) (ea : Above v (4*n) (E a-(h-2*a^2)))
    (eb : Above v (4*n) (E b-(-4*a*b-3*b^2))) : Above v (3*n) z ∧ Above v (4*n) (E z) := by
  have der {d : ℤ} {u : F} (h : Above v d u) : Above v d (E u) := h.trans_le (reg u)
  have prod {i j k : ℤ} {f g : F} (hf : Above v i f) (hg : Above v j g) (e : k=i+j) :
      Above v k (f*g) := e ▸ hf.mul hg.le
  have a2 := prod ha ha (show 2*n=n+n by ring)
  have b2 := prod hb hb (show 2*n=n+n by ring)
  have ab := prod ha hb (show 2*n=n+n by ring)
  have da : Above v (2*n) (E a) := by
    have H := (ea.lower (by omega : 2*n ≤ 4*n)).add (hh.sub (a2.scale vc 2))
    convert H using 1
    push_cast
    ring
  have db : Above v (2*n) (E b) := by
    have H := (eb.lower (by omega : 2*n ≤ 4*n)).sub ((ab.scale vc 4).add (b2.scale vc 3))
    convert H using 1
    push_cast
    ring
  have dp : E (first a b h) = 2*quad a b (E a) (E b) + 8*z := by
    simp [first,map_add,E.leibniz,diff_num,smul_eq_mul,Eh,quad]; ring
  have Z : Above v (3*n) z := by
    have H := (((der p).lower (by omega : 3*n≤4*n)).sub
      ((quad_high vc ha hb da db).lower (by omega : 3*n≤n+2*n) |>.scale vc 2)).scale vc (1/8)
    rw [dp] at H
    convert H using 1
    norm_num
    ring
  have dda : Above v (3*n) (E (E a)) := by
    have H := (((der ea).lower (by omega : 3*n≤4*n)).add Z).sub
      ((prod ha da (show 3*n=n+2*n by ring)).scale vc 4)
    simp [map_sub,E.leibniz,E.leibniz_pow,diff_num,smul_eq_mul,nsmul_eq_mul,Eh] at H
    convert H using 1
    apply congrArg v
    ring
  have ddb : Above v (3*n) (E (E b)) := by
    have H := ((((der eb).lower (by omega : 3*n≤4*n)).sub
      ((prod hb da (show 3*n=n+2*n by ring)).scale vc 4)).sub
      ((prod ha db (show 3*n=n+2*n by ring)).scale vc 4)).sub
      ((prod hb db (show 3*n=n+2*n by ring)).scale vc 6)
    simp [map_sub,E.leibniz,E.leibniz_pow,diff_num,smul_eq_mul,nsmul_eq_mul] at H
    convert H using 1
    apply congrArg v
    ring
  refine ⟨Z,?_⟩
  have dp2 := der (der p)
  rw [dp,map_add,E.leibniz 2,E.leibniz 8,quad_deriv] at dp2
  simp only [smul_eq_mul,diff_num,mul_zero,add_zero] at dp2
  have H := (dp2.sub ((((quad_high vc da db da db).lower (by omega : 4*n≤2*n+2*n)).add
    ((quad_high vc ha hb dda ddb).lower (by omega : 4*n≤n+3*n))).scale vc 2)).scale vc (1/8)
  convert H using 1
  norm_num
  ring

end QS.TStar.LogPole
