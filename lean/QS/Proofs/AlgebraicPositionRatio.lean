module

public import QS.Proofs.SurfaceParameters
import QS.Proofs.AlgebraicCentreReduction
import QS.Proofs.LogPoleReduction
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import QS.Lib.AlgebraicDerivative
import QS.Lib.DerivationParameters
import QS.Lib.CertChart
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Algebra.CharP.IntermediateField

namespace QS.TStar

open scoped IntermediateField

private theorem not_transcendental_of_stationary {F : Type} [Field F] [Algebra ℂ F]
    (D : Derivation ℂ F F) (z y : F) (ht : D z ≠ 0) (hf : D y = 0)
    (ha : IsAlgebraic ℂ⟮z⟯ y) (hy : Transcendental ℂ y) : False := by
  let d : Derivation ℤ F F := D.restrictScalars ℤ
  have ht' : d z ≠ 0 := ht
  have hz := transcendental_of_derivation_ne_zero (C := ℂ) (F := F) d
    (fun c : ℂ => D.map_algebraMap c) (fun _ : Fin 1 => y) (fun _ => hf) ht'
  have hr : Set.range (fun _ : Fin 1 => y) = {y} := by ext a; simp
  have hz' := IntermediateField.transcendental_adjoin_iff.mpr hz
  rw [hr] at hz'
  have hi := independent_pair_of_transcendental z y hy hz'
  have ho : AlgebraicIndependent ℂ (fun i : Option (Fin 1) => i.elim y (fun _ => z)) := by
    convert hi.comp (fun i : Option (Fin 1) => (finSuccEquiv 1).symm i |> Equiv.swap 0 1)
      ((Equiv.swap 0 1).injective.comp (finSuccEquiv 1).symm.injective) using 1
    funext i
    cases i with
    | none => rfl
    | some i => fin_cases i; rfl
  have hztrans := IntermediateField.transcendental_adjoin_iff.mpr (AlgebraicIndependent.option_iff.mp ho).2
  rw [show Set.range (fun _ : Fin 1 => z) = {z} by ext a; simp] at hztrans
  exact hztrans ha

-- Normalization and the two chart orientations involve several scalar-tower reductions.
set_option maxHeartbeats 500000 in
/-- The affine position-ratio relation at an algebraic centre. The slope and intercept
are algebraic over the curvature parameter, and a ratio ±1 gives a stationary metric slope. -/
public theorem algebraic_position_ratio (k : Constants ℂ) (hdl : k.dl ≠ 0) (I : Ideal ChartRing)
    [hI : I.IsPrime] (hD : IsDStable k I) (hdim : trdegMod I = 2)
    (hn₁ : ¬ ConstMod I (coord .a))
    (hn₂ : ¬ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * coord .t))
    (hx : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (xMean k))) :
    ∃ f g : FunctionField I, IsAlgebraic ℂ⟮toFF I (coord .t)⟯ f ∧
      IsAlgebraic ℂ⟮toFF I (coord .t)⟯ g ∧ f ≠ 1 ∧ f ≠ -1 ∧
      toFF I (coord .c - coord .d) = f * toFF I (coord .c + coord .d) + g := by
  let F := FunctionField I
  let π := toFF I
  let q := algebraMap ℂ F (k.dl / 2)
  let t := π (coord .t)
  let x := π (xMean k)
  let b := algebraMap ℂ F k.hF - x^2 - (q*t)^2
  let B := ℂ⟮t⟯
  let L := (algebraicClosure B F).restrictScalars ℂ
  let : CharZero F := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have hl : π (algebraMap ℂ ChartRing k.dl) = 2*q := by
    change algebraMap ℂ F k.dl = 2 * algebraMap ℂ F (k.dl / 2)
    rw [← map_ofNat (algebraMap ℂ F) 2, ← map_mul]
    congr 1
    ring
  have qn : q ≠ 0 := (map_ne_zero _).mpr (div_ne_zero hdl (by norm_num))
  have tn : t ≠ 0 := by
    have e := congrArg π coord_t_mul_curv
    rw [map_mul, map_one] at e
    exact left_ne_zero_of_mul (e ▸ one_ne_zero)
  have hs : ¬ IsAlgebraic B (π (coord .c + coord .d)) := by
    intro h
    have dim := trdeg_le_one_of_algebraic_centre_sum k hdl I hD hx h
    rw [hdim] at dim
    norm_num at dim
  have hm (y : F) : y ∈ L ↔ IsAlgebraic B y := mem_algebraicClosure_iff
  have hB (z : B) : (z : F) ∈ L := (algebraicClosure B F).algebraMap_mem z
  have tm : t ∈ L := hB ⟨_, IntermediateField.mem_adjoin_simple_self ℂ t⟩
  have xm : x ∈ L := (hm _).2 hx
  have qm : q ∈ L := L.algebraMap_mem _
  obtain ⟨δ, hi, _⟩ := PlaceInduced.proof k I hI hD F
  have he (a : ChartRing) : δ (π a) = π (D k a) := hi a
  have hfield : δ t = 2*t*(π (coord .c + coord .d) - x) := by
    change δ (π (coord .t)) = _
    rw [he, D_coord_t]
    simp only [x, xMean, t, map_mul, map_add, map_sub, map_ofNat]
    change π (coord .t) * (2 * (π (coord .c) + π (coord .d) - π (coord .a)) -
      π (algebraMap ℂ ChartRing k.dl) * π (coord .t)) = 2 * π (coord .t) *
      (π (coord .c) + π (coord .d) - (π (coord .a) + q * π (coord .t)))
    rw [hl]; ring
  have dt : δ t ≠ 0 := by
    rw [hfield]
    exact mul_ne_zero (mul_ne_zero (by norm_num) tn) (fun h => hs ((sub_eq_zero.mp h).symm ▸ hx))
  let d := (δ t)⁻¹ • δ
  have dt1 : d t = 1 := inv_mul_cancel₀ dt
  have zeroOfSlope (a : ChartRing) (h : π a ∈ L) (hn : ¬ ConstMod I a) : d (π a) ≠ 0 :=
    fun hh => not_transcendental_of_stationary d t (π a) (dt1 ▸ one_ne_zero) hh ((hm _).1 h)
      (transcendental_of_nonconstant I a hn)
  have hdB (b : B) : d (b : F) ∈ L := by
    let u : Unit → F := fun _ => t
    have hu : Set.range u = {t} := by ext z; simp [u]
    have hb : (b : F) ∈ IntermediateField.adjoin ℂ (Set.range u) := hu.symm ▸ b.property
    exact derivative_mem_adjoin d L u (fun _ => tm) (fun _ => dt1 ▸ L.one_mem) ⟨_, hb⟩
  let z := d x
  have zm : z ∈ L := derivative_mem_of_algebraic d L.toSubfield hB hdB xm hx
  have bm : b ∈ L := L.sub_mem (L.sub_mem (L.algebraMap_mem _) (pow_mem xm 2)) (pow_mem (L.mul_mem qm tm) 2)
  let f := -z/q
  let g := b/(2*q*t) + z*x/q
  have xe : x = π (coord .a) + q*t := by
    change π (xMean k) = _
    rw [xMean, map_add, map_mul]
    rfl
  have ah : π (coord .a) = x-q*t := by rw [xe, add_sub_cancel_right]
  have bh : π (coord .a + algebraMap ℂ ChartRing k.dl * coord .t) = x+q*t := by
    rw [map_add, map_mul, ah]
    rw [hl]
    change x - q*t + 2*q*t = x+q*t
    ring
  have dq : d q = 0 := d.map_algebraMap _
  refine ⟨f, g, (hm _).1 (L.div_mem (L.neg_mem zm) qm), (hm _).1
    (L.add_mem (L.div_mem bm (L.mul_mem (L.mul_mem (natCast_mem L 2) qm) tm)) (L.div_mem (L.mul_mem zm xm) qm)), ?_, ?_, ?_⟩
  · intro h
    have hh := (div_eq_iff qn).mp h
    have hz := zeroOfSlope _ (bh ▸ L.add_mem xm (L.mul_mem qm tm)) hn₂
    apply hz
    rw [bh, map_add, d.leibniz, dq, dt1, smul_eq_mul, smul_eq_mul, mul_one, mul_zero, add_zero]
    change z + q = 0
    linear_combination -hh
  · intro h
    have hh := (div_eq_iff qn).mp h
    have hz := zeroOfSlope _ (ah ▸ L.sub_mem xm (L.mul_mem qm tm)) hn₁
    apply hz
    rw [ah, map_sub, d.leibniz, dq, dt1, smul_eq_mul, smul_eq_mul, mul_one, mul_zero, add_zero]
    change z - q = 0
    linear_combination -hh
  · have hz : z * δ t = δ x := by
      change ((δ t)⁻¹ * δ x) * δ t = δ x
      field_simp
    have hpolar : b - δ x = 2*q*(t*π (coord .c - coord .d)) := by
      have e := congrArg π (centre_polar_term k)
      rw [map_sub, map_sub, map_sub, map_pow, map_pow, map_mul, map_mul, map_mul] at e
      rw [hl, ← he] at e
      exact e
    rw [hfield] at hz
    dsimp only [f, g]
    field_simp [qn, tn]
    linear_combination -hpolar + hz

end QS.TStar
