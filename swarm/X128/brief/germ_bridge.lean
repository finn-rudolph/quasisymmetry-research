module

public import QS.Statements.CurvePoleCells
public import QS.Defs.IsGerm
public import Mathlib.FieldTheory.IsAlgClosed.Basic
import QS.Proofs.PlaceCurve
import QS.Proofs.PlaceInduced
import QS.Proofs.SurfaceCoordinates
import QS.Lib.MovingDerivation
import Mathlib.Analysis.Complex.Polynomial.Basic

/-! X128 brief writer, first test: a germ form of `QS.CurvePoleCells` (the same conclusion with the
order of `ψ f` in place of `ν (toFF I f)`) implies the frozen statement, by the proved `PlaceCurve`
and `PlaceInduced`. Draft, not for `QS/`. -/

@[expose] public section

namespace QS

open TStar

/-- Draft germ form of `CurvePoleCells`: hypotheses as `GermCellII`, conclusion as `CurvePoleCells`. -/
def GermPoleCells : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ (K : Type*) [Field K] [Algebra ℂ K] [IsAlgClosed K]
      (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K), IsGerm k ψ V →
      let val : ChartRing → WithTop ℤ := fun f => (ψ f).orderTop
      let t : ChartRing := coord .t
      let x : ChartRing := xMean k
      let l : ChartRing := ell k
      let z : ChartRing := spin k
      (0 < val (x ^ 2 - algebraMap ℂ ChartRing k.hF) ∧
          (0 < val (l - x) ∨ 0 < val (l - 2 * x)) ∧ 0 ≤ val z) ∨
        (val x = 0 ∧ val l = 0 ∧ 2 • val z + val t = 0 ∧
          (0 < val (l - 2 * x) ∨ (0 < val (3 * l - 4 * x) ∧ 0 < val (t * z ^ 2 - 4)))) ∨
        (2 • val l + val t = 0 ∧ 0 < val (t * l ^ 2 + 1) ∧
          (val z = 0 ∨ val t < 2 • val z) ∧
          (val x = 0 ∨ (2 • val x = val t ∧ val t < 2 • val (x - algebraMap ℂ ChartRing (2 * k.hF) * t * l)))) ∨
        (2 • val x + val t = 0 ∧ val x < val (l + 2 * x) ∧
          ((0 ≤ val z ∧
              (0 < val (9 * t * x ^ 2 + 1) ∨ 0 < val (583 * t * x ^ 2 - 5))) ∨
            (2 • val z + val t = 0 ∧ 0 < val (57904 * t * x ^ 2 + 3711) ∧
              0 < val (14476 * t * z ^ 2 + 119795))))

end QS

end

namespace QS

open TStar

theorem curvePoleCells_of_germ (h : GermPoleCells.{0}) : CurvePoleCells := by
  intro k hk I hI hJ hst hm htr ν hν val t x l z ht
  obtain ⟨δ, hδ, -⟩ := PlaceInduced.proof k I hI hst (FunctionField I)
  obtain ⟨p, hp⟩ := hν.normalized
  obtain ⟨⟨φ, hinj, hc, -, hord, -, hder⟩, -⟩ :=
    PlaceCurve.proof k I hI hst hm htr (FunctionField I) δ hδ ν hν p hp
  have hext : ∀ f : ChartRing, toExt I (FunctionField I) f = toFF I f := fun _ => rfl
  let ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ :=
    { toRingHom := φ.comp (toFF I)
      commutes' := fun c => by
        change φ (toFF I (algebraMap ℂ ChartRing c)) = algebraMap ℂ (LaurentSeries ℂ) c
        rw [← hext, toExt_const, hc, HahnSeries.algebraMap_apply' ℤ, PowerSeries.algebraMap_apply,
          HahnSeries.ofPowerSeries_C]
        simp }
  have hψ : ∀ f : ChartRing, ψ f = φ (toFF I f) := fun _ => rfl
  have hordψ : ∀ f : ChartRing, (ψ f).orderTop = ν (toFF I f) := fun f => by
    rw [hψ, hord]
  have hgerm : IsGerm k ψ (φ (δ p)) := by
    refine ⟨fun f hf => ?_, fun f => ?_, ?_, ?_⟩
    · rw [hψ, ← hext, (toExt_eq_zero_iff I _ f).mpr (hJ hf), map_zero]
    · rw [hψ, hψ, ← hext, ← hδ f, hext, hder]
    · intro h0
      obtain ⟨y, hy⟩ := hm.exists_induced_ne_zero hδ
      apply hy
      apply hinj
      rw [hder, h0, zero_mul, map_zero]
    · rw [hordψ]
      exact ht
  have hfun : (fun f => (ψ f).orderTop) = (fun f => ν (toFF I f)) := funext hordψ
  have hc := h k hk ℂ ψ (φ (δ p)) hgerm
  rw [hfun] at hc
  exact hc

end QS

#print axioms QS.curvePoleCells_of_germ
