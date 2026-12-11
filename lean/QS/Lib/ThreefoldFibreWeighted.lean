module

public import QS.Lib.LaurentTableOps
public import QS.Lib.ThreefoldFibreScaling
import QS.Lib.CertBranchEval
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.Ring

/-! Weighted specialization of a packed polynomial in an arbitrary
commutative ring. Using a dual-number ring specializes a polynomial and
its directional derivative at the same time. -/

public section
namespace QS.ThreefoldFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

@[expose] def packedWeight : List ℕ → ℕ → ℕ
  | [], _ => 0
  | w :: ws, m => w*(m%256) + packedWeight ws (m/256)

private theorem mono_shift {A : Type*} [CommMonoid A] (y : ℕ → A) (m : ℕ) :
    mono y m = mono (fun j => y (j+1)) (m/256)*y 0^(m%256) := by
  rw [mono_eq_prod y (Nat.le_succ m),Finset.prod_range_succ',digit_zero,
    mono_eq_prod (fun j => y (j+1)) (Nat.div_le_self m 256)]
  simp only [digit_succ]

theorem mono_scale_nat {A : Type*} [CommMonoid A] (h : A) (ws : List ℕ) (y : ℕ → A) (m : ℕ) :
    mono (fun j => h^ws[j]?.getD 0*y j) m = h^(packedWeight ws m)*mono y m := by
  induction ws generalizing y m with
  | nil => simp [packedWeight]
  | cons w ws ih =>
    rw [mono_shift (fun j => _),mono_shift y]
    simp only [List.getElem?_cons_succ,List.getElem?_cons_zero,Option.getD_some]
    rw [ih,packedWeight,pow_add,mul_pow,pow_mul]
    ac_rfl

@[expose] def packedBound (ws : List ℕ) (n : ℕ) (p : CPoly) : Bool :=
  p.all (fun t => decide (packedWeight ws t.2 ≤ n))

@[expose] def packedTop (ws : List ℕ) (n : ℕ) (p : CPoly) : CPoly :=
  p.filter (fun t => packedWeight ws t.2 == n)

private theorem map_mono' {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (v : ℕ → A) (m : ℕ) : f (mono v m) = mono (f ∘ v) m := by
  rw [mono_eq_prod v (le_refl m),mono_eq_prod (f ∘ v) (le_refl m),map_prod]
  simp only [map_pow,Function.comp_apply]

theorem packed_specialize {A R F : Type*} [CommRing A] [CommRing R] [CommRing F]
    (ι : R →+* A) (ρ : R →+* F) (h : R) (hh : ρ h = 0) (ws : List ℕ)
    (y : ℕ → A) (v : ℕ → R) (hv : ∀ j, ι (v j) = ι h^ws[j]?.getD 0*y j)
    (n : ℕ) (p : CPoly) (hp : packedBound ws n p = true) :
    ∃ z : R, ι z = ι h^n*eval y p ∧ ρ z = eval (ρ ∘ v) (packedTop ws n p) := by
  induction p with
  | nil => exact ⟨0,by simp,by simp [packedTop]⟩
  | cons t p ih =>
    obtain ⟨c,m⟩ := t
    obtain ⟨hc,hp⟩ := Bool.and_eq_true_iff.mp hp
    have hn : packedWeight ws m ≤ n := of_decide_eq_true hc
    obtain ⟨s,hs,hs'⟩ := ih hp
    let z := h^(n-packedWeight ws m)*(c*mono v m)
    refine ⟨z+s,?_,?_⟩
    · rw [map_add,hs,eval_cons,mul_add]
      congr 1
      have hmono : ι (mono v m) = ι h^(packedWeight ws m)*mono y m := by
        rw [map_mono' ι v m]
        exact (congrArg (fun u => mono u m) (funext hv)).trans (mono_scale_nat _ _ _ _)
      change ι (h^_*(c*mono v m)) = _
      rw [map_mul,map_pow,map_mul,map_intCast,hmono]
      conv_rhs => rw [← Nat.sub_add_cancel hn,pow_add]
      ring
    · rw [map_add,hs']
      unfold packedTop
      rw [List.filter_cons]
      by_cases he : packedWeight ws m = n
      · simp only [he,beq_self_eq_true,ite_true,eval_cons]
        congr 1
        simp only [z,he,Nat.sub_self,pow_zero,one_mul,map_mul,map_intCast,map_mono' ρ]
      · simp only [beq_iff_eq,he,if_false]
        have hlt : n-packedWeight ws m ≠ 0 := by omega
        simp only [z,map_mul,map_pow,hh,zero_pow hlt,zero_mul,zero_add]

/-- Evaluate a fully substituted term table with the checked Laurent
operations. The symbolic and actual algebras may be dual-number rings. -/
@[expose] def tableExpression {A : Type*} (o : TableOps A) (v : Fin 24 → A) (T : TermTable) : A :=
  o.mul (o.rat T.scale) (o.sum (T.chunks.map fun chunk => o.sum (chunk.map fun t =>
    o.mul (o.rat (t.1 : ℚ)) (o.product ((factors t.2).map v)))))

theorem tableExpression_rep {A B : Type*} [CommRing B] [Algebra ℚ B] {o : TableOps A}
    (r : o.Represents B) (v : Fin 24 → A) (x : Fin 24 → B) (hx : ∀ j,r.rel (v j) (x j)) (T : TermTable) :
    r.rel (tableExpression o v T) (T.eval x) := by
  apply r.mul (r.rat _)
  apply r.sum
  intro c _
  apply r.sum
  intro t _
  apply r.mul (by simpa only [map_intCast] using r.rat (t.1 : ℚ))
  exact r.product _ _ _ (fun j _ => hx j)

end
end QS.ThreefoldFibreProof
