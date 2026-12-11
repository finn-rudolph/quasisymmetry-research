module

public import QS.Proofs.CurveNoPoleISupport
public import QS.Lib.DualNumberDerivative
import QS.Lib.PowerSeriesRamification
import Mathlib.Tactic

/-! Coefficient extraction at the first index outside an arbitrary additive
submonoid. The two coefficients give a ring map on the subalgebra of integral
Laurent series whose earlier support is in the monoid. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open HahnSeries LaurentSeries LaurentSubstitution
noncomputable section

def Sparse (S : AddSubmonoid ℕ) (d : ℕ) (P : PowerSeries ℂ) :=
  ∀ j < d, j ∉ S → PowerSeries.coeff j P = 0

namespace Sparse
open PowerSeries
variable {S : AddSubmonoid ℕ} {d : ℕ} {P Q : PowerSeries ℂ}

theorem const (c : ℂ) : Sparse S d (PowerSeries.C c) := by
  intro j _ hj
  simp [coeff_C,show j ≠ 0 from fun h => hj (h ▸ S.zero_mem)]

theorem mul (hp : Sparse S d P) (hq : Sparse S d Q) : Sparse S d (P*Q) := by
  intro j hj hn
  rw [PowerSeries.coeff_mul]
  apply Finset.sum_eq_zero
  rintro ⟨a,b⟩ hab
  obtain rfl := Finset.HasAntidiagonal.mem_antidiagonal.mp hab
  by_cases ha : a ∈ S
  · exact mul_eq_zero_of_right _ (hq b (by omega) (fun hb => hn (S.add_mem ha hb)))
  · exact mul_eq_zero_of_left (hp a (by omega) ha) _

theorem coeff_mul (hp : Sparse S d P) (hq : Sparse S d Q) (hd : d ∉ S) :
    coeff d (P*Q) = coeff 0 P*coeff d Q + coeff d P*coeff 0 Q := by
  have h0 : d ≠ 0 := fun h => hd (h ▸ S.zero_mem)
  rw [PowerSeries.coeff_mul,Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,
    Finset.sum_range_succ,Nat.sub_self]
  congr 1
  rw [Finset.sum_eq_single 0]
  · simp
  · intro j hj h0
    have hjd := Finset.mem_range.mp hj
    by_cases hs : j ∈ S
    · apply mul_eq_zero_of_right
      apply hq _ (by omega)
      intro H
      exact hd (by simpa [Nat.add_sub_of_le hjd.le] using S.add_mem hs H)
    · exact mul_eq_zero_of_left (hp j hjd hs) _
  · simp [Nat.pos_of_ne_zero h0]

end Sparse

def sparseAlgebra (S : AddSubmonoid ℕ) (d : ℕ) : Subalgebra ℚ Series where
  carrier := {f : Series | ∃ P : PowerSeries ℂ, ofPowerSeries ℤ ℂ P = f ∧ Sparse S d P}
  mul_mem' := by
    rintro _ _ ⟨P,rfl,hp⟩ ⟨Q,rfl,hq⟩
    exact ⟨P*Q,map_mul ..,hp.mul hq⟩
  add_mem' := by
    rintro _ _ ⟨P,rfl,hp⟩ ⟨Q,rfl,hq⟩
    exact ⟨P+Q,map_add ..,fun j hj hs => by simp [hp j hj hs,hq j hj hs]⟩
  algebraMap_mem' := by
    intro q
    exact ⟨PowerSeries.C (q:ℂ),by rw [ofPowerSeries_C,← RingHom.map_rat_algebraMap (C : ℂ →+* Series)]; rfl,Sparse.const _⟩

theorem sparse_const (S : AddSubmonoid ℕ) (d : ℕ) (c : ℂ) : C c ∈ sparseAlgebra S d :=
  ⟨PowerSeries.C c,ofPowerSeries_C c,Sparse.const c⟩

theorem sparse_of_coeff {S : AddSubmonoid ℕ} {d : ℕ} {f : Series} (hb : 0 ≤ f.orderTop)
    (h : ∀ j < d, j ∉ S → f.coeff (j : ℤ) = 0) : f ∈ sparseAlgebra S d := by
  obtain ⟨P,hP,_⟩ := regularLead_of_order f hb
  exact ⟨P,hP,fun j hj hs => (ofPowerSeries_apply_coeff (Γ := ℤ) P j).symm.trans (hP ▸ h j hj hs)⟩

theorem sparse_parameter {S : AddSubmonoid ℕ} {d t : ℕ} (ht : t ∈ S) :
    parameter ^ t ∈ sparseAlgebra S d := by
  refine ⟨PowerSeries.X^t,by rw [map_pow,ofPowerSeries_X]; rfl,?_⟩
  intro j _ hj
  simp [PowerSeries.coeff_X_pow,show j ≠ t from fun he => hj (he ▸ ht)]

def sample {S : AddSubmonoid ℕ} {d : ℕ} (hd : d ∉ S) : sparseAlgebra S d →+* DualNumber ℂ where
  toFun f := tangentPair (f.1.coeff 0) (f.1.coeff (d:ℤ))
  map_zero' := by ext <;> simp [tangentPair]
  map_one' := by
    have hn : (d : ℤ) ≠ 0 := by exact_mod_cast (show d ≠ 0 from fun e => hd (e ▸ S.zero_mem))
    have hd0 : d ≠ 0 := fun he => hd (he ▸ S.zero_mem)
    ext <;> simp [tangentPair,coeff_one,hd0,hn]
  map_add' a b := by apply TrivSqZeroExt.ext <;> rfl
  map_mul' a b := by
    obtain ⟨P,hP,hp⟩ := a.2
    obtain ⟨Q,hQ,hq⟩ := b.2
    change tangentPair ((a.1*b.1).coeff 0) ((a.1*b.1).coeff (d : ℤ)) = _
    rw [← hP,← hQ,← map_mul]
    simp only [show (0:ℤ) = ((0:ℕ):ℤ) from rfl,ofPowerSeries_apply_coeff]
    apply TrivSqZeroExt.ext
    · change PowerSeries.coeff 0 (P*Q) = PowerSeries.coeff 0 P * PowerSeries.coeff 0 Q
      simp [PowerSeries.coeff_zero_eq_constantCoeff_apply]
    · exact hp.coeff_mul hq hd

theorem sample_const {S d} (hd : d ∉ S) (c : ℂ) :
    sample hd ⟨C c,sparse_const S d c⟩ = tangentPair c 0 := by
  have hn : (d : ℤ) ≠ 0 := by exact_mod_cast (show d ≠ 0 from fun e => hd (e ▸ S.zero_mem))
  simp [sample,HahnSeries.C_apply,coeff_single,show d ≠ 0 from fun e => hd (e ▸ S.zero_mem)]

theorem sample_parameter {S d t} (hd : d ∉ S) (ht : t ∈ S) (htp : 0 < t) :
    sample hd ⟨parameter^t,sparse_parameter ht⟩ = 0 := by
  have hn : d ≠ t := fun he => hd (he ▸ ht)
  have hp (j : ℕ) : (parameter^t).coeff (j : ℤ) = if j=t then 1 else 0 := by
    rw [show parameter^t = ofPowerSeries ℤ ℂ (PowerSeries.X^t) by rw [map_pow,ofPowerSeries_X]; rfl,
      ofPowerSeries_apply_coeff,PowerSeries.coeff_X_pow]
  change tangentPair ((parameter^t).coeff ((0:ℕ):ℤ)) ((parameter^t).coeff (d : ℤ)) = 0
  rw [hp,hp,if_neg hn,if_neg htp.ne]
  rfl

/-- θ is normalized by the number of parameter ticks per chart uniformizer. -/
abbrev FieldDerivation (F : Type) [Field F] [Algebra ℂ F] := Derivation ℂ F F

def fieldDerivation {F : Type} [Field F] [Algebra ℂ F] (f : F → F)
    (ha : ∀ a b, f (a+b) = f a + f b) (hm : ∀ a b, f (a*b) = a*f b+b*f a)
    (hc : ∀ c, f (algebraMap ℂ F c) = 0) : FieldDerivation F where
  toFun := f
  map_add' := ha
  map_smul' c a := by simp [Algebra.smul_def,hm,hc]
  map_one_eq_zero' := by simpa using hc 1
  leibniz' := by simpa [smul_eq_mul] using hm

def theta (t : ℕ) : FieldDerivation Series := fieldDerivation
  (fun f => (parameter/(t:Series))*derivative ℂ f)
  (fun a b => by rw [map_add,mul_add])
  (fun a b => by rw [laurentDerivative_mul]; ring)
  (fun c => by
    rw [← laurentDerivation_apply,Derivation.map_algebraMap,mul_zero])

theorem theta_apply (t : ℕ) (f : Series) : theta t f = parameter * derivative ℂ f / (t:Series) := by
  change parameter / (t:Series) * derivative ℂ f = _
  ring

theorem theta_integral (t : ℕ) (P : PowerSeries ℂ) :
    theta t (ofPowerSeries ℤ ℂ P) = ofPowerSeries ℤ ℂ
      (PowerSeries.C ((t:ℂ)⁻¹)*(PowerSeries.X*PowerSeries.derivative P)) := by
  rw [theta_apply,map_mul,map_mul,ofPowerSeries_C,ofPowerSeries_X,← derivative_ofPowerSeries,map_inv₀,map_natCast]
  change parameter * _ / _ = _ * (parameter * _)
  ring

theorem theta_sparse {S d} (t : ℕ) {f : Series} (hf : f ∈ sparseAlgebra S d) :
    theta t f ∈ sparseAlgebra S d := by
  obtain ⟨P,rfl,hp⟩ := hf
  exact ⟨_,(theta_integral t P).symm,(Sparse.const _).mul
    (fun j hj hn => by rw [PowerSeries.coeff_euler,hp j hj hn,mul_zero])⟩

theorem theta_coeff {S d} (t : ℕ) {f : Series} (hf : f ∈ sparseAlgebra S d) (j : ℕ) :
    (theta t f).coeff (j : ℤ) = (j:ℂ)/(t:ℂ) * f.coeff (j : ℤ) := by
  obtain ⟨P,rfl,_⟩ := hf
  rw [theta_integral,ofPowerSeries_apply_coeff,ofPowerSeries_apply_coeff,
    PowerSeries.coeff_C_mul,PowerSeries.coeff_euler]
  ring

end
end QS.CurveNoPoleIProof
