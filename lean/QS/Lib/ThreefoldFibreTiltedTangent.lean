module

public import QS.Lib.ThreefoldFibreTiltedCoordinates
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.Ring

/-! Both components of the specialized row vanish. Taking the second
component gives the antidiagonal obstruction c+d=0. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime] {P : InfinityPlace I}

namespace InfinityPlace.TiltCoordinates

private theorem jet_coord {R K E : Type*} [CommRing R] [Field K] [Field E] [Algebra ℂ E]
    (ι : R →+* K) (π : E →+* K) (δ : Derivation ℂ E E)
    (h A B : R) (a : E) (n : ℕ) (ha : ι A = ι h^n*π a)
    (hb : ι B = ι h^(n+1)*π (δ a)) :
    dualMap ι (tangentPair A (2*h*B)) = (dualMap ι (tangentPair h 0))^n * jetMap π δ (2*ι h^2) a := by
  change tangentPair (ι A) (ι (2*h*B)) = (tangentPair (ι h) (ι 0))^n*tangentPair (π a) _
  rw [map_zero,jet_scale,ha,map_mul,map_mul,map_ofNat,hb,pow_succ]
  congr 1
  ring

-- The specialization compares dual-number lifts over three nested fields.
set_option maxHeartbeats 1200000 in
theorem sums_zero (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (hrow : toFF I (row k 0) = 0)
    (z : P.TiltCoordinates) (hn : P.residue z.m ≠ 0) : positionParam I 1+positionParam I 2=0 := by
  let B := positionField I
  let F := IsLocalRing.ResidueField P.ring
  letI : Algebra ℚ P.ring := (P.baseMap.comp (algebraMap ℚ B)).toAlgebra
  letI : Algebra ℚ (IsLocalRing.ResidueField P.ring) := (P.residueBase.comp (algebraMap ℚ B)).toAlgebra
  letI : Algebra ℚ (DualNumber (IsLocalRing.ResidueField P.ring)) :=
    ((TrivSqZeroExt.inlHom _ _).comp (P.residueBase.comp (algebraMap ℚ B))).toAlgebra
  letI : Algebra ℚ (DualNumber P.ring) :=
    ((TrivSqZeroExt.inlHom _ _).comp (P.baseMap.comp (algebraMap ℚ B))).toAlgebra
  let π := incl I
  let ι := P.ring.subtype
  let ρ := P.residue
  have HH : ρ z.h = 0 := z.hh
  let J := jetMap π δ z.speed
  let b := fun j => baseAlphabet k I j
  let base (j : ℕ) := tangentPair (P.baseMap (b j)) (z.baseDot k δ hδ (b j))
  let v := planeVelocity I
  have field (i : TiltedRow) := (P.scaled_table k z.h z.hh z.a z.s z.m z.e z.ha z.hs z.hm z.he i)
  obtain ⟨a',ha⟩ := z.scaled_acceleration k δ hδ
  obtain ⟨s',hs,-⟩ := field .sumField
  obtain ⟨m',hm,-⟩ := field .diffField
  obtain ⟨e',he,-⟩ := field .etaField
  rw [raw_value k δ hδ] at hs hm he
  let H := tangentPair z.h 0
  let V (x dx : P.ring) := tangentPair x (2*z.h*dx)
  let X := tiltedPoint base (V z.a a') (V z.s s') (V z.m m') (V z.e e')
  let y := J ∘ rawPoint k I
  have hX (j : ℕ) : dualMap ι (X j) = dualMap ι H ^ tiltedWeights[j]?.getD 0 * y j := by
    change _ = _*J (tiltedPoint _ _ _ _ _ j)
    rw [map_tiltedPoint J]
    have HB : dualMap ι ∘ base = J ∘ (positionField I).val ∘ baseAlphabet k I := rfl
    rw [← HB]
    apply tilted_scale_letters
    · rw [← pow_one ((dualMap ι) H)]
      exact jet_coord ι π δ z.h z.a a' (v 0) 1 (by rw [pow_one]; exact z.ha) ha
    · rw [← pow_one ((dualMap ι) H)]
      exact jet_coord ι π δ z.h z.s s' (v 1+v 2) 1 (by rw [pow_one,map_add]; exact z.hs) hs
    · exact jet_coord ι π δ z.h z.m m' (v 1-v 2) 2 (by rw [map_sub]; exact z.hm) hm
    · exact jet_coord ι π δ z.h z.e e' _ 3 z.he he
  have hH : dualMap ρ H = 0 := TrivSqZeroExt.ext z.hh (map_zero _)
  obtain ⟨r,hr,hf⟩ := tilted_specialize (dualMap ι) (dualMap ρ) H hH y X hX .zeroRow
  have hzero : TiltedRow.zeroRow.value (rawPoint k I) = 0 := (raw_value k δ hδ .zeroRow).trans hrow
  have hr0 : r = 0 := dualMap_injective ι Subtype.val_injective (by
    rw [map_zero,hr,← map_tiltedValue J,hzero,map_zero,mul_zero])
  have face := hf rfl
  rw [hr0,map_zero,mul_zero,fourFace_eval] at face
  let q := P.residueBase ∘ positionParam I
  let f := P.residueBase.comp (algebraMap ℂ B)
  have hbase (j : Fin 3) : dualMap ρ (base j) = tangentPair (q j) (ρ (z.posDot k j)) := by
    fin_cases j <;> apply TrivSqZeroExt.ext
    all_goals first | rfl | exact congrArg ρ (z.baseDot_pos k δ hδ _)
  have hz (x dx : P.ring) : dualMap ρ (V x dx) = tangentPair (ρ x) 0 := by
    apply TrivSqZeroExt.ext
    · rfl
    · change ρ (2*z.h*dx) = 0
      rw [map_mul,map_mul,z.hh,mul_zero,zero_mul]
  have hc (j : ℕ) (x : ℂ) (hx : b j = algebraMap ℂ B x) :
      dualMap ρ (base j) = tangentPair (f x) 0 := by
    change tangentPair (ρ (P.baseMap (b j))) (ρ (z.baseDot k δ hδ (b j))) = _
    rw [hx,z.baseDot_const,map_zero]
    rfl
  have h0 : ρ (z.posDot k 0) = 0 := by
    change ρ (2*z.h*_ * _) = 0
    rw [map_mul,map_mul,map_mul,z.hh,mul_zero,zero_mul,zero_mul]
  have h1 : ρ (z.posDot k 1) = q 1*ρ z.m := by
    change ρ (_*(z.h*z.s+z.m+2*z.h^2*_)) = _
    simp only [map_mul,map_add,map_pow,HH,zero_mul,zero_add,zero_pow (by decide : 2 ≠ 0),mul_zero,add_zero]
    rfl
  have h2 : ρ (z.posDot k 2) = -(q 2*ρ z.m) := by
    change ρ (_*(z.h*z.s-z.m-2*z.h^2*_)) = _
    simp only [map_mul,map_sub,map_pow,HH,zero_mul,zero_sub,zero_pow (by decide : 2 ≠ 0),mul_zero,sub_zero,mul_neg]
    rfl
  have eq : 0 = tiltedFaceValue (dualMap ρ (base 0)) (dualMap ρ (base 1)) (dualMap ρ (base 2))
      (dualMap ρ (V z.a a')) (dualMap ρ (V z.s s')) (dualMap ρ (V z.m m')) (dualMap ρ (V z.e e'))
      (dualMap ρ (base 10)) (dualMap ρ (base 15)) := face
  rw [show dualMap ρ (base 0) = _ from hbase 0,show dualMap ρ (base 1) = _ from hbase 1,
      show dualMap ρ (base 2) = _ from hbase 2,h0,h1,h2,hz,hz,hz,hz,hc 10 k.dl rfl,hc 15 k.omF rfl] at eq
  have e := congrArg TrivSqZeroExt.snd eq
  rw [jet_face] at e
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  letI : CharZero F := charZero_of_injective_ringHom P.residueBase.injective
  have hp (j : Fin 3) : q j ≠ 0 := (map_ne_zero P.residueBase).mpr (position_nonzero j)
  have hcd : q 1+q 2 = 0 := (mul_eq_zero.mp e.symm).resolve_left
    (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero _ hn)) (pow_ne_zero _ (hp 0))) (hp 1)) (hp 2))
  exact (map_eq_zero P.residueBase).mp ((map_add ..).trans hcd)

end InfinityPlace.TiltCoordinates
end
end QS.ThreefoldFibreProof
