module

public import QS.Statements.PlaceLeaf
import QS.Lib.ValuationTaylor
import QS.Lib.DifferentialTaylor
import QS.Lib.LaurentDerivative
import Mathlib.Algebra.CharP.Algebra

namespace QS

open TStar HahnSeries

private theorem successor_le_of_lt {s : ℤ} {w : WithTop ℤ} (h : (s : WithTop ℤ) < w) :
    ((s + 1 : ℤ) : WithTop ℤ) ≤ w := by
  cases w using WithTop.recTopCoe with
  | top => exact le_top
  | coe n => exact WithTop.coe_le_coe.mpr (WithTop.coe_lt_coe.mp h)

private theorem normalization_preserves {F : Type} [Field F] [Algebra ℂ F]
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)} {s : ℤ}
    (ht : IsTransversal ν δ s) {p : F} (hp : ν (δ p) = ((s + 1 : ℤ) : WithTop ℤ))
    (a : valRing ν) : (δ p)⁻¹ * δ (a : F) ∈ valRing ν := by
  apply (mem_valRing ν _).mpr
  rw [ν.map_mul, ν.map_inv, hp]
  have bound : ((s + 1 : ℤ) : WithTop ℤ) ≤ ν (δ (a : F)) := by
    by_cases ha : (a : F) = 0
    · simp [ha]
    obtain ⟨n, hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr ha)
    have hpos : 0 ≤ n := WithTop.coe_nonneg.mp (hn ▸ (mem_valRing ν _).mp a.property)
    by_cases hzero : n = 0
    · exact successor_le_of_lt (ht.2 a (by simpa [hzero] using hn.symm))
    rw [ht.1 a (by simpa [← hn] using hzero) (ν.ne_top_iff.mpr ha), ← hn, ← WithTop.coe_add]
    exact WithTop.coe_le_coe.mpr (by omega)
  calc
    0 = -(((s + 1 : ℤ) : WithTop ℤ)) + ((s + 1 : ℤ) : WithTop ℤ) := by norm_cast; simp
    _ ≤ _ := add_le_add le_rfl bound

private noncomputable def restrictedDerivation {F : Type} [Field F] [Algebra ℂ F]
    (θ : Derivation ℂ F F) (O : ValuationSubring F) (h : ∀ a : O, θ a ∈ O) :
    Derivation ℤ O O :=
  let d : O →+ O := {
    toFun := fun a => ⟨θ a, h a⟩
    map_zero' := Subtype.ext (map_zero θ)
    map_add' := fun a b => Subtype.ext (map_add θ (a : F) (b : F)) }
  Derivation.mk' d.toIntLinearMap fun a b => Subtype.ext (θ.leibniz (a : F) (b : F))

public theorem PlaceLeaf.proof : PlaceLeaf := by
  intro F _ _ δ ν hc s ht p hp
  let O := valRing ν
  let q : O := ⟨p, (mem_valRing ν p).mpr (hp ▸ by decide)⟩
  have hdp : ν (δ p) = ((s + 1 : ℤ) : WithTop ℤ) := by
    rw [ht.1 p (hp ▸ by decide) (hp ▸ by decide), hp, add_comm]
    rfl
  have hdp0 : δ p ≠ 0 := ν.ne_top_iff.mp (hdp ▸ WithTop.coe_ne_top)
  let θ : Derivation ℂ F F := (δ p)⁻¹ • δ
  let d := restrictedDerivation θ O (normalization_preserves ht hdp)
  have hd (a : O) : (d a : F) = (δ p)⁻¹ * δ (a : F) := rfl
  have hdq : d q = 1 := Subtype.ext (by rw [hd]; exact inv_mul_cancel₀ hdp0)
  let cO := valuationRingConstants ν hc
  let : CharZero (ResField ν) := charZero_of_injective_ringHom ((resMap ν).comp cO).injective
  obtain ⟨T, hT0, hTD⟩ := exists_differentialTaylor d (resMap ν)
  have hTq : T q = PowerSeries.X := by
    apply PowerSeries.derivative.ext
    · rw [hTD, hdq, map_one, PowerSeries.derivative_X]
    · rw [hT0, PowerSeries.constantCoeff_X]
      exact (residue_zero_iff_pos ν q).mpr (hp ▸ by decide)
  have horder := taylor_order_of_uniformizer ν hT0 q hp hTq
  obtain ⟨Ψ, hΨ, hord⟩ := exists_laurent_lift ν horder
  refine ⟨Ψ, Ψ.injective, ?_, ?_, hord, ?_, (hord _).trans hdp, ?_⟩
  · intro c
    let g := cO c
    refine ⟨g, rfl, ?_⟩
    have hdg : d g = 0 := Subtype.ext (by
      rw [hd]
      change (δ p)⁻¹ * δ (algebraMap ℂ F c) = 0
      rw [δ.map_algebraMap, mul_zero])
    have hg : T g = PowerSeries.C (resMap ν g) := by
      apply PowerSeries.derivative.ext
      · simp [hTD, hdg]
      · simp [hT0]
    change Ψ (g : F) = _
    rw [hΨ, hg, PowerSeries.coe_C, HahnSeries.C_apply]
  · change Ψ (q : F) = _
    rw [hΨ, hTq, PowerSeries.coe_X]
  · intro a
    rw [hΨ]
    simpa [PowerSeries.coeff_coe] using hT0 a
  · have hO (a : O) : Ψ (δ (a : F)) =
        Ψ (δ p) * laurentDerivation (ResField ν) (Ψ (a : F)) := by
      have hx : δ (a : F) = δ p * (d a : F) := by rw [hd, ← mul_assoc, mul_inv_cancel₀ hdp0, one_mul]
      rw [hx, map_mul, hΨ, hΨ, laurentDerivation_apply, laurentDerivative_ofPowerSeries, hTD]
    intro f
    obtain ⟨a, b, _, rfl⟩ := IsFractionRing.div_surjective O f
    change Ψ (δ ((a : F) / b)) =
      Ψ (δ p) * laurentDerivation (ResField ν) (Ψ ((a : F) / b))
    rw [δ.leibniz_div, smul_eq_mul, smul_eq_mul, smul_eq_mul, map_mul, map_sub, map_mul,
      map_mul, map_pow, map_inv₀, map_div₀, Derivation.leibniz_div, smul_eq_mul, smul_eq_mul,
      smul_eq_mul, hO, hO]
    ring

end QS
