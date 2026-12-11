module

public import QS.Lib.TruncatedChartExpressions
public import QS.Lib.ValuationTaylor
import Mathlib.Tactic

/-! Reduction of integral chart expressions at a finite valuation cutoff. -/

@[expose] public section
namespace QS.TStar.ValuationCutoff
open ChartCalc Cert

variable {F : Type} [Field F] (v : AddValuation F (WithTop ℤ))

/-- The ideal of elements of the valuation ring strictly above an integer cutoff. -/
noncomputable def above (k : ℤ) : Ideal (valRing v) where
  carrier := {a | (k : WithTop ℤ) < v (a : F)}
  zero_mem' := by simp
  add_mem' := fun ha hb => v.map_lt_add ha hb
  smul_mem' r _ ha := by
    change _ < v ((r : F)*_)
    rw [v.map_mul]
    exact ha.trans_le (le_add_of_nonneg_left ((mem_valRing _ _).mp r.2))

theorem of_quotients [Algebra ℂ F] (vc : ∀ c : ℂ, c ≠ 0 → v (algebraMap ℂ F c) = 0)
    [CharZero F] (x : ℕ → F) (hx : ∀ i, 0 ≤ v (x i)) (k : ℤ) (drop : ℕ → Bool)
    (hd : ∀ m, drop m = true → (k : WithTop ℤ) < v (mono x m))
    (e : Expr) (chk : ∀ {A : Type} [CommRing A] [Algebra ℚ A] (y : ℕ → A),
      (∀ m, drop m = true → mono y m = 0) → e.inRing y = 0) : (k : WithTop ℤ) < v (e.inRing x) := by
  let O := valRing v
  let := ((valuationRingConstants v vc).comp (algebraMap ℚ ℂ)).toAlgebra
  let y : ℕ → O := fun i => ⟨x i,(mem_valRing _ _).mpr (hx i)⟩
  let I := above v k
  let f := Ideal.Quotient.mk I
  let g := O.subtype
  have mon {R S : Type} [CommRing R] [CommRing S] (σ : R →+* S) (u : ℕ → R) (m : ℕ) :
      σ (mono u m) = mono (σ ∘ u) m := by simp [mono,map_prod]
  have h := chk (f ∘ y) (fun m hm => by
    rw [← mon f y,Ideal.Quotient.eq_zero_iff_mem]
    change (k : WithTop ℤ) < v (g (mono y m))
    rw [mon]
    exact hd m hm)
  rw [← Expr.map_inRing,Ideal.Quotient.eq_zero_iff_mem] at h
  change (k : WithTop ℤ) < v (g (e.inRing y)) at h
  rw [Expr.map_inRing] at h
  exact h

theorem certify [Algebra ℂ F] (vc : ∀ c : ℂ, c ≠ 0 → v (algebraMap ℂ F c) = 0)
    [CharZero F] (x : ℕ → F) (hx : ∀ i, 0 ≤ v (x i)) (k : ℤ) (drop : ℕ → Bool)
    (hd : ∀ m, drop m = true → (k : WithTop ℤ) < v (mono x m))
    (e : Expr) (chk : Truncate.zero drop e) : (k : WithTop ℤ) < v (e.inRing x) :=
  of_quotients v vc x hx k drop hd e fun y hy => Truncate.zero_spec y hy e chk

def cost : ℕ → (ℕ → ℤ) → ℕ → ℤ
  | 0, _, _ => 0
  | n+1, price, m => digit m 0 * price 0 + cost n (fun i => price (i+1)) (m/256)

theorem mono_integral (x : ℕ → F) (hx : ∀ i, 0 ≤ v (x i)) (m : ℕ) : 0 ≤ v (mono x m) := by
  apply (mem_valRing _ _).mp
  exact (valRing v).prod_mem fun i _ => (valRing v).pow_mem ((mem_valRing _ _).mpr (hx i)) _

theorem mono_bound (n : ℕ) (x : ℕ → F) (hx : ∀ i, 0 ≤ v (x i)) (p : ℕ → ℤ)
    (hp : ∀ i < n, (p i : WithTop ℤ) ≤ v (x i)) (m : ℕ) :
    (cost n p m : WithTop ℤ) ≤ v (mono x m) := by
  induction n generalizing x p m with
  | zero => exact mono_integral v x hx m
  | succ n ih =>
    rw [cost,Expr.mono_uncons,v.map_mul,v.map_pow,WithTop.coe_add]
    apply add_le_add _ (ih (fun i => x (i+1)) (fun i => hx _) (fun i => p (i+1))
      (fun i hi => hp _ (by omega)) _)
    rw [← nsmul_eq_mul,WithTop.coe_nsmul]
    simpa only [digit_zero] using nsmul_le_nsmul_right (hp 0 (by omega)) (digit m 0)

end QS.TStar.ValuationCutoff
