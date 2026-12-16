module

public import QS.Proofs.TransverseEndFastProfile
public import QS.Proofs.TransverseEndActive
public import QS.Proofs.TransverseEndBounded
public import QS.Proofs.TransverseEndQuadratic
public import QS.Proofs.TransverseInvDecay
public import QS.Proofs.TransverseInvPath
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! A fast end with e ≠ 2 would force KX to be everywhere regular and zero at infinity. At a zero of K the second branch forbids this. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField

noncomputable section

variable {F E : Type*} [Field F] [Field E] [Algebra ℝ F] [CharZero F] [CharZero E]
variable {o : F → ℚ} {K x y : F} {a b : ℚ} {A B : E}
variable {z : Jet F} {s : Scale o z.K E} {J I : F}
variable {k c : ℚ} {Y X P T L : E}

theorem ZeroFace.nonzero (w : ZeroFace z s J I L X Y T) (h : Correct z) : z.K*z.X ≠ 0 := by
  intro eq
  have x := w.tilt.vanishes ((mul_eq_zero.mp eq).resolve_left (left_ne_zero_of_mul_eq_one h.unit))
  rcases w.branches with r|r
  · exact w.toSignAt.ne (r.symm.trans x)
  have e := (mul_eq_zero.mp (r.symm.trans x)).resolve_right w.toSignAt.ne
  have n : T-1 ≠ 0 := by
    intro a
    exact one_ne_zero (α := E) (by linear_combination e-2*a)
  have m : T-1+1 ≠ 0 := by
    intro a
    exact one_ne_zero (α := E) (by linear_combination 2*a-e)
  apply ZeroFace.right (z := z) (s := s) (J := J) (I := I) (L := L) _ h n m
  rw [sub_add_cancel,show L*(T-1) = Y by rw [w.speed,r];ring,
    show L*(2*(T-1)+1) = X by rw [r];ring]
  exact w

theorem PlaceData.fastOnly {u : F} {θ σ : ℚ} (p : PlaceData z o J u θ σ) (h : Correct z)
    (e : 8*z.c.higher 2 2 = 9*z.c.e-14) (n : z.c.e ≠ 2) (hk : o z.K < 0) :
    OrdGe o z.X (-3*o z.K/2) := by
  by_cases x : OrdGe o z.X 0
  · by_cases y : OrdGe o (z.p-z.X) 0
    · obtain ⟨v,w⟩ := p.boundedLimit h hk x y
      exact (n (by linarith [p.decay h.C hk v w])).elim
    exact (p.fastProfile h hk x y).2.2.2.2.2.1
  obtain ⟨E,f,c,s,Y,_,k,m,d⟩ := p.infinityScale hk
  have w := d.linear h k m x p.imag
  obtain ⟨T,t⟩ := w.of_first h le_rfl
  exfalso
  rcases w.roots h t with ⟨_,y,_,a,⟨rfl,b⟩|⟨rfl,b⟩⟩|⟨_,_,a,b⟩ <;> linarith

variable [CharZero LField] {w : Jet LField} {v : LField → ℚ} {j : LField}

/-- Conditional only on the ordinary test, the early zero and linear
restrictions, and the bounded test. No assumption on the high lift. -/
theorem Path.fastCoefficient (h : Path w) (hv : Over v) (hk : v w.K < 0) (hj : j^2 = -1)
    (e : 8*w.c.higher 2 2 = 9*w.c.e-14)
    (ordinary : ∀ {o u θ σ}, PlaceData w o j u θ σ → o w.K = 0 → OrdGe o w.X 0) :
    w.c.e = 2 := by
  by_contra n
  have pole : ∀ o : LField → ℚ, Over o → o w.K < 0 → OrdGe o (w.K*w.X) (-o w.K/2) := by
    intro o ho a
    obtain ⟨u,θ,σ,p⟩ := h.at_end hj ho a.ne
    exact (ho.ge_mul (OrdGe.of_eq (rfl : o w.K = o w.K))
      (p.fastOnly h.toCorrect e n a)).mono (by linarith)
  have reg : Regular (w.K*w.X) := by
    intro o ho
    rcases lt_trichotomy (o w.K) 0 with a|a|a
    · exact (pole o ho a).mono (by linarith)
    · have x : OrdGe o w.X 0 := by
        by_cases g : w.X = 0
        · exact Or.inl g
        by_cases t : o w.X = 0
        · exact OrdGe.of_eq t
        have s : insert j w.states ⊆ w.curve j := IntermediateField.subset_adjoin ℝ _
        obtain ⟨u,θ,σ,p⟩ := h.place hj ho ⟨w.X,s (by simp [Jet.states]),g,t⟩
        exact ordinary p a
      simpa using ho.ge_mul (OrdGe.of_eq a) x
    obtain ⟨u,θ,σ,p⟩ := h.at_end hj ho a.ne'
    obtain ⟨E,f,c,s,Y,_,k,m,d⟩ := p.zeroScale a
    obtain ⟨X,x⟩ := d.zeroTilt h.toCorrect k m hj
    exact ((k.mul x).change (show -(2:ℚ)+2=0 by norm_num)).zero_ge
  have real : w.K*w.X ∈ realSeries := by
    obtain ⟨r,_,rfl⟩ := h.origin
    exact ⟨r.K*r.X,by rw [map_mul];rfl⟩
  have d := reg.killed h.der
  rw [h.real.2] at d
  obtain ⟨r,eq⟩ := real_of_killed real d
  have a := pole v hv hk
  rw [eq] at a
  rw [hv.real_zero (by linarith : 0 < -v w.K/2) a,map_zero] at eq
  have hr : w.D w.r ≠ 0 := by
    intro i
    have ex := congrArg w.D h.unit
    rw [h.der.mul,i,mul_zero,add_zero,h.der.one] at ex
    exact mul_ne_zero h.changeK (right_ne_zero_of_mul_eq_one h.unit) ex
  obtain ⟨o,ho,b⟩ := moving_pole h.der hr
  rw [ho.recip h.toRates] at b
  have k : 0 < o w.K := by linarith
  obtain ⟨u,θ,σ,p⟩ := h.at_end hj ho k.ne'
  obtain ⟨E,f,c,s,Y,_,t,m,g⟩ := p.zeroScale k
  obtain ⟨_,I,L,X,U,T,q⟩ := g.restrictZero h.toCorrect t m hj
  exact q.nonzero h.toCorrect eq

end

end QS.RankTransverse.V
