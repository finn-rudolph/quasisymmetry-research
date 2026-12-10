module

public import QS.Statements.PlaceRegular
import QS.Lib.DiscretePlace
import QS.Lib.PolynomialDerivationEval

namespace QS
open TStar MvPolynomial

public theorem PlaceRegular.proof : PlaceRegular := by
  intro _ _ _ _ F _ _ _ _ _ D _ ν hp hr τ hτ hτfin _
  obtain ⟨z, hz⟩ := hp.normalized
  have hs := (isDRegular_iff_hasShift_zero hz D).mp hr
  have hD (x : F) : ν x ≤ ν (D x) := by simpa using hs x
  refine ⟨fun _ f hf => hf.trans (hD f), ?_, ?_⟩
  · intro n g hg
    let b := τ ^ n
    have hb : b ≠ 0 := pow_ne_zero _ (ν.ne_top_iff.mp hτfin)
    have hv := (ν.ne_top_iff).mpr hb
    refine ⟨D (b * g) / b, ?_, ?_⟩
    · rw [ν.map_div]
      have H : ν b ≤ ν (D (b * g)) := by
        calc ν b ≤ ν b + ν g := le_add_of_nonneg_right hg
             _ = ν (b * g) := (ν.map_mul _ _).symm
             _ ≤ _ := hD _
      obtain ⟨m, hm⟩ := WithTop.ne_top_iff_exists.mp hv
      rw [← hm] at H ⊢
      cases hv' : ν (D (b * g)) using WithTop.recTopCoe with
      | top => simp
      | coe v =>
        rw [hv'] at H
        exact WithTop.coe_le_coe.mpr (sub_nonneg.mpr (WithTop.coe_le_coe.mp H))
    · change D (b * g) = b * (D (b * g) / b)
      rw [mul_comm b (_ / b), div_mul_cancel₀ _ hb]
  · intro C hC hconst r y hy Λ
    dsimp only
    let x : Option (Fin r × ℕ) → F := fun o => o.elim τ (fun ij => (⇑D)^[ij.2] (y ij.1))
    let v : Option (Fin r × ℕ) → MvPolynomial (Option (Fin r × ℕ)) C :=
      fun o => o.elim (X none * Λ) (fun ij => X (some (ij.1, ij.2 + 1)))
    intro ht
    have hx (i) : 0 ≤ ν (x i) := by
      cases i with
      | none => exact hτ.le
      | some ij =>
        obtain ⟨i,j⟩ := ij
        change 0 ≤ ν ((⇑D)^[j] (y i))
        induction j with
        | zero => exact hy i
        | succ j ih => simpa only [Function.iterate_succ_apply'] using hr.1 _ ih
    have hc (a : C) : 0 ≤ ν (a : F) := by
      by_cases ha : (a : F) = 0
      · simp [ha]
      · exact (hC a a.2 ha).ge
    have hev (P : MvPolynomial (Option (Fin r × ℕ)) C) : 0 ≤ ν (eval₂ C.subtype x P) := by
      induction P using MvPolynomial.induction_on with
      | C a => simpa using hc a
      | add p q ih jh => simpa [eval₂_add] using ν.map_le_add ih jh
      | mul_X p i ih => simpa [eval₂_mul] using add_nonneg ih (hx i)
    refine ⟨fun P => ⟨hev P, eval₂_mkDerivation C.subtype x v D (fun a => hconst a a.2) ?_ P⟩, ?_⟩
    · intro o
      cases o with
      | none => simpa [x, v, eval₂_mul] using ht
      | some ij => simp [x, v, Function.iterate_succ_apply']
    · intro Q P h
      change eval₂ C.subtype x _ = 0 at h
      rw [eval₂_add, eval₂_mul, eval₂_X, add_eq_zero_iff_eq_neg] at h
      change 0 < ν (eval₂ C.subtype x _)
      rw [h, ν.map_neg, ν.map_mul]
      exact add_pos_of_pos_of_nonneg hτ (hev P)

end QS
