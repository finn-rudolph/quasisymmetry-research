module

public import QS.Lib.RowLeadingEvaluation
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open MvPolynomial

variable {A : Type*} [CommRing A] [Algebra ℚ A]

@[expose] def lowerSeedValue (v : Fin 24 → A) (j : Fin 4) : A :=
  tableLayerValue v (seedBound 1 (j.castLE (by decide))) (rowTable j)

@[expose] def upperBasisValue (v : Fin 24 → A) : Fin 6 → A :=
  ![lowerSeedValue v 0, lowerSeedValue v 1, lowerSeedValue v 2, lowerSeedValue v 3,
    (lowerSeedValue (fieldJet v) 1).snd, (lowerSeedValue (fieldJet v) 2).snd]

@[expose] def seedValue (v : Fin 24 → A) (b : Fin 8) : A :=
  if h : b.val < 4 then lowerSeedValue v ⟨b,h⟩ else
    ∑ j : Fin 6, tableLayerValue v (seedBound 1 b - basisBound 1 j)
      (UpperSeed.coefficients ⟨b.val-4, by omega⟩ j) * upperBasisValue v j

theorem rowLayerValue_seed (v : Fin 24 → A) (b : Fin 8) :
    rowLayerValue v (seedBound 1 b) (universalSeed b) = seedValue v b := by
  unfold universalSeed seedValue
  split_ifs with h
  · exact rowLayerValue_table _ _ _
  · let r := fun j : Fin 4 => (rowTable j).eval letter
    let basis := ![r 0, r 1, r 2, r 3, universalD (r 1), universalD (r 2)]
    have hb (j : Fin 6) : stateBound (basisBound 1 j) (basis j) := by
      fin_cases j
      · exact lowerSeed_weightBound 0 1
      · exact lowerSeed_weightBound 1 1
      · exact lowerSeed_weightBound 2 1
      · exact lowerSeed_weightBound 3 1
      · exact universalD_weightBound _ _ _ (lowerSeed_weightBound 1 1)
      · exact universalD_weightBound _ _ _ (lowerSeed_weightBound 2 1)
    have he (j : Fin 6) : rowLayerValue v (basisBound 1 j) (basis j) = upperBasisValue v j := by
      fin_cases j
      · exact rowLayerValue_table v _ (rowTable 0)
      · exact rowLayerValue_table v _ (rowTable 1)
      · exact rowLayerValue_table v _ (rowTable 2)
      · exact rowLayerValue_table v _ (rowTable 3)
      · exact (rowLayerValue_D v (lowerSeed_weightBound 1 1)).trans
          (congrArg TrivSqZeroExt.snd (rowLayerValue_table (fieldJet v) _ (rowTable 1)))
      · exact (rowLayerValue_D v (lowerSeed_weightBound 2 1)).trans
          (congrArg TrivSqZeroExt.snd (rowLayerValue_table (fieldJet v) _ (rowTable 2)))
    simp only [rowLayerValue, map_sum]
    apply Finset.sum_congr rfl
    intro j _
    let q : Fin 4 := ⟨b.val-4, by omega⟩
    have eqb : Fin.natAdd 4 q = b := Fin.ext (by dsimp [q]; omega)
    have hc := upperMultiplier_weightBound q j 1
    rw [eqb] at hc
    have hm := rowLayerValue_mul v hc (hb j)
    rw [sub_add_cancel, rowLayerValue_table, he] at hm
    exact hm

noncomputable abbrev charged (m : ℤ) (f : Universal) := universalD f + (m : Universal)*(letter 3-2*letter 1)*f

private theorem connection_homogeneous (m : ℤ) :
    ((m : Universal) * (letter 3-2*letter 1)).IsWeightedHomogeneous rowWeight 1 := by
  have ha : (letter 3).IsWeightedHomogeneous rowWeight 1 := isWeightedHomogeneous_X ℚ rowWeight 3
  have hc : (letter 1).IsWeightedHomogeneous rowWeight 1 := isWeightedHomogeneous_X ℚ rowWeight 1
  have h2 : ((2 : Universal)*letter 1).IsWeightedHomogeneous rowWeight 1 := by simpa only [map_ofNat] using hc.C_mul (2 : ℚ)
  simpa only [map_intCast] using (ha.sub h2).C_mul (m : ℚ)

theorem rowLayerValue_charged (v : Fin 24 → A) {p : Universal} {n : ℤ} (hp : stateBound n p) (m : ℤ) :
    rowLayerValue v (n+1) (charged m p) =
      (rowLayerValue (fieldJet v) n p).snd + m*(v 3 - 2*v 1)*rowLayerValue v n p := by
  have hh := connection_homogeneous m
  have hc : stateBound 1 ((m : Universal)*(letter 3-2*letter 1)) :=
    fun a ha => by rw [hh (MvPolynomial.mem_support_iff.mp ha), sub_self]; exact (allowedDepths 1).zero_mem
  change aeval v (weightedHomogeneousComponent rowWeight (n+1) (_ + _)) = _
  rw [map_add, map_add]
  change rowLayerValue v (n+1) (universalD p) + rowLayerValue v (n+1) (_*p) = _
  rw [rowLayerValue_D v hp, add_comm n 1, rowLayerValue_mul v hc hp]
  simp only [rowLayerValue, hh.weightedHomogeneousComponent_same, map_mul, map_sub, map_ofNat,
    map_intCast, letter, aeval_X]

@[expose] def seedValueOne (v : Fin 24 → A) (b : Fin 8) : A :=
  (seedValue (fieldJet v) b).snd + seedCharge b * (v 3-2*v 1) * seedValue v b

@[expose] def seedValueTwo (v : Fin 24 → A) (b : Fin 8) : A :=
  (seedValueOne (fieldJet v) b).snd + seedCharge b * (v 3-2*v 1) * seedValueOne v b

theorem rowLayerValue_one (v : Fin 24 → A) (b : Fin 8) :
    rowLayerValue v (seedBound 1 b+1) (charged (seedCharge b) (universalSeed b)) = seedValueOne v b := by
  rw [rowLayerValue_charged v (universalSeed_weightBound b 1), rowLayerValue_seed, rowLayerValue_seed]
  rfl

theorem rowLayerValue_two (v : Fin 24 → A) (b : Fin 8) :
    rowLayerValue v ((seedBound 1 b+1)+1)
      (charged (seedCharge b) (charged (seedCharge b) (universalSeed b))) = seedValueTwo v b := by
  have hb := charged_iterate_weightBound 1 (seedCharge b) _ _ (universalSeed_weightBound b 1) 1
  change stateBound (seedBound 1 b+1) (charged (seedCharge b) (universalSeed b)) at hb
  rw [rowLayerValue_charged v hb, rowLayerValue_one, rowLayerValue_one]
  rfl

end QS.TStar.Grading
