module

public import QS.Proofs.SurfaceFunctionField
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import QS.Lib.AlgebraicDerivative
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Algebra.CharP.IntermediateField

namespace QS.TStar

open scoped IntermediateField

/-- On an invariant prime with nonzero slope difference parameter, an algebraic slope and
algebraic logarithmic speed over the curvature field force dimension at most one. -/
public theorem trdeg_le_one_of_algebraic_t_speed (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [hI : I.IsPrime] (hD : IsDStable k I)
    (ha : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (coord .a)))
    (hs : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (D k (coord .t)))) : trdegMod I ≤ 1 := by
  let F := FunctionField I
  let t := toFF I (coord .t)
  let B := ℂ⟮t⟯
  let L := algebraicClosure B F
  let K := L.restrictScalars ℂ
  have hm (y : F) : y ∈ K ↔ IsAlgebraic B y := mem_algebraicClosure_iff
  have ht : t ∈ B := IntermediateField.mem_adjoin_simple_self ℂ t
  have hB (z : B) : (z : F) ∈ K := L.algebraMap_mem z
  obtain ⟨δ, hδ, _⟩ := PlaceInduced.proof k I hI hD F
  have he (f : ChartRing) : δ (toFF I f) = toFF I (D k f) := hδ f
  have hdt : δ t ∈ K := (he (coord .t)).symm ▸ (hm _).2 hs
  have hdB (b : B) : δ (b : F) ∈ K := by
    let u : Unit → F := fun _ => t
    have hu : Set.range u = {t} := by ext z; simp [u]
    have hb : (b : F) ∈ IntermediateField.adjoin ℂ (Set.range u) := hu.symm ▸ b.property
    exact derivative_mem_adjoin δ K u (fun _ => hB ⟨t, ht⟩) (fun _ => hdt) ⟨_, hb⟩
  have htop := differentialField_of_t_a k hdl I K (fun f hf => by
    rw [← he]
    exact derivative_mem_of_algebraic δ K.toSubfield hB hdB hf ((hm _).1 hf))
    (hB ⟨t, ht⟩) ((hm _).2 ha)
  let : Algebra.IsAlgebraic (Algebra.adjoin ℂ ({t} : Set F)) F :=
    ⟨fun f => IntermediateField.isAlgebraic_adjoin_iff.mp ((hm f).1 (htop ▸ IntermediateField.mem_top))⟩
  simpa [trdegMod] using Algebra.IsAlgebraic.trdeg_le_cardinalMk ℂ ({t} : Set F)

/-- The algebraic-centre reduction A0. If the centre and the position sum are algebraic
over the curvature parameter, the prime has dimension at most one. -/
public theorem trdeg_le_one_of_algebraic_centre_sum (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [hI : I.IsPrime] (hD : IsDStable k I)
    (hx : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (xMean k)))
    (hs : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (coord .c + coord .d))) :
    trdegMod I ≤ 1 := by
  let B := ℂ⟮toFF I (coord .t)⟯
  let K := (algebraicClosure B (FunctionField I)).restrictScalars ℂ
  have hm (y : FunctionField I) : y ∈ K ↔ IsAlgebraic B y := mem_algebraicClosure_iff
  have ht : toFF I (coord .t) ∈ K :=
    (algebraicClosure B _).algebraMap_mem (⟨_, IntermediateField.mem_adjoin_simple_self ℂ _⟩ : B)
  have hc (b : ℂ) : toFF I (algebraMap ℂ ChartRing b) ∈ K := K.algebraMap_mem b
  have ha := K.sub_mem ((hm _).2 hx) (K.mul_mem (hc (k.dl / 2)) ht)
  rw [xMean, map_add, map_mul, add_sub_cancel_right] at ha
  apply trdeg_le_one_of_algebraic_t_speed k hdl I hD ((hm _).1 ha) ((hm _).1 ?_)
  rw [D_coord_t, map_mul, map_sub, map_mul, map_ofNat, map_sub, map_mul]
  exact K.mul_mem ht (K.sub_mem (K.mul_mem (natCast_mem K 2) (K.sub_mem ((hm _).2 hs) ha))
    (K.mul_mem (hc k.dl) ht))

end QS.TStar
