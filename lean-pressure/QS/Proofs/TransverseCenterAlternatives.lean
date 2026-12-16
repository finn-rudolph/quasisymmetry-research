module

public import QS.Proofs.TransverseCenterOrders
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The two coprimality tests after the fourth pressure slot.
We keep them homogeneous, including the case of vanishing
first angular coefficient. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle

noncomputable section

variable {K : Type} [Field K]

theorem conic [CharZero K] (b v : K)
    (s : b*(b^2-4*v)*(5*b^4-118*b^2*v+636*v^2) = 0)
    (e : (b^2-4*v)*(15*b^6-406*b^4*v+2172*b^2*v^2+720*v^3) = 0) :
    b^2-4*v = 0 := by
  by_contra hd
  have g := (mul_eq_zero.mp e).resolve_left hd
  have hb : b ≠ 0 := by
    intro h
    rw [h] at g hd
    have j : v^3 = 0 := by linear_combination g/720
    apply hd
    rw [eq_zero_of_pow_eq_zero j]
    ring
  have f := (mul_eq_zero.mp s).resolve_left (mul_ne_zero hb hd)
  apply pow_ne_zero 8 hb
  linear_combination ((67860*v^2+217881*v*b^2+3374*b^4)*f-(59943*v+512*b^2)*g)/9190

theorem isolated [CharZero K] (b v : K)
    (s : b*(983*b^6-156750*b^4*v+1441125*b^2*v^2-2025000*v^3) = 0)
    (e : b^2*(6998*b^6-977220*b^4*v+8452575*b^2*v^2-9801000*v^3) = 0) :
    b = 0 := by
  by_contra hb
  have f := (mul_eq_zero.mp s).resolve_left hb
  have g := (mul_eq_zero.mp e).resolve_left (pow_ne_zero _ hb)
  apply pow_ne_zero 10 hb
  linear_combination ((-356441051145762000*v^2+289840188943551750*v*b^2-22451102536030873*b^4)*f
    +(73644845278050000*v^2-48782156348027250*v*b^2+3543465850198375*b^4)*g)/2727740226769880091

variable {A : Type} [CommRing A] [Algebra ℂ A]
  {w : Chart A} {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
  [Algebra ℂ K] {p : Trace w D χ K}

theorem alternatives (q : p.Circle) :
    (p.slots.a = 0 ∧ 16*p.slots.v-p.slots.b^2 = 0) ∨
    (p.slots.b = 0 ∧ p.slots.a = p.slots.v) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  obtain ⟨_,_,_,z,_⟩ := q.init
  rcases mul_eq_zero.mp q.fourth with h|h
  · have d := conic _ _ (q.seventh.1 h) (q.eighth.1 h)
    exact .inl ⟨h,by linear_combination -4*d+(2*p.series w.deltaU 1-p.slots.b)*z⟩
  have e : p.slots.a = p.slots.v-2*p.series w.deltaU 1^2/15 := by linear_combination h/15
  have d := isolated _ _ (q.seventh.2 e) (q.eighth.2 e)
  rw [d] at e z
  exact .inr ⟨by linear_combination z,by linear_combination e⟩

end
end QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle
