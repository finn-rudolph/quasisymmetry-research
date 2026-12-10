module

public import QS.Statements.PlaceShiftTX
import QS.Proofs.PlaceShift
import QS.Proofs.PlaceGraded
import QS.Proofs.SurfaceCoordinates
import QS.Lib.GradedResidueParameter
import QS.Lib.ValuationTaylor
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis

namespace QS

open TStar

private theorem no_two_residues (I : Ideal ChartRing) [I.IsPrime] (hdim : trdegMod I = 2)
    (F : Type) [Field F] [Algebra ℂ F] [Algebra (FunctionField I) F]
    [IsScalarTower ℂ (FunctionField I) F] [Module.Finite (FunctionField I) F]
    {ν : AddValuation F (WithTop ℤ)} (hν : IsPlace ν) :
    ¬ ∃ f : Fin 2 → F, ResidueIndep ν f := by
  obtain ⟨r, hr, _, hn⟩ := hν.divisorial
  rw [← trdeg_add_eq ℂ (FunctionField I), trdeg_eq_zero (R := FunctionField I), add_zero] at hr
  change trdegMod I = _ at hr
  rw [hdim] at hr
  have h : (2 : ℕ) = r + 1 := by exact_mod_cast hr
  have h1 : r = 1 := by omega
  subst r
  exact hn

public theorem PlaceShiftTX.proof : PlaceShiftTX := by
  intro k I hI hJ hD hm hdim F _ _ _ _ _ δ hi ν hν v ht hx
  let π := toExt I F
  let t := π (coord .t)
  let x := π (xMean k)
  have mov : ∃ f : F, δ f ≠ 0 := by
    obtain ⟨j, hj⟩ := hm
    exact ⟨π (coord j), hi _ ▸ fun hz => hj ((toExt_eq_zero_iff I F _).mp hz)⟩
  obtain ⟨s, hex, cases⟩ := (PlaceShift.proof k I hI hD F δ hi ν hν).2.1 mov
  have hlog : ν (δ t) = ν t + v (ell k) := by
    have he : -(coord .t * ell k) = D k (coord .t) := by
      rw [ell]
      calc
        -(coord .t * -((D k) (coord .t) * curv)) = (D k) (coord .t) * (coord .t * curv) := by ring
        _ = _ := by rw [coord_t_mul_curv, mul_one]
    change ν (δ (toExt I F (coord .t))) = _
    rw [hi, ← he, map_neg, map_mul, ν.map_neg, ν.map_mul]
  have tfin : ν t ≠ ⊤ := ν.ne_top_iff.mpr (fun hz => by
    have h := congrArg π coord_t_mul_curv
    rw [map_mul, show π (coord .t) = 0 from hz, zero_mul, map_one] at h
    exact zero_ne_one h)
  have hsl : (s : WithTop ℤ) ≤ v (ell k) :=
    (WithTop.add_le_add_iff_left tfin).mp (hlog ▸ hex.1 t)
  have hx0 : ν x = 0 := by
    simpa [x, π] using hx.2 (MvPolynomial.X (0 : Fin 1)) (MvPolynomial.X_ne_zero 0)
  have hdx : ν (δ x) = v (D k (xMean k)) := congrArg ν (hi _)
  let gx : valRing ν := ⟨x, (mem_valRing ν x).mpr hx0.ge⟩
  refine ⟨s, ?_⟩
  rcases cases with trans | ⟨a, ha, hda⟩
  · have hl : v (ell k) = (s : WithTop ℤ) :=
      WithTop.add_left_cancel tfin (hlog.symm.trans (trans.1 t ht.ne' tfin))
    have hlt : (s : WithTop ℤ) < v (D k (xMean k)) := hdx ▸ trans.2 x hx0
    rw [show min (v (ell k)) (v (D k (xMean k))) = s by rw [hl, min_eq_left hlt.le]]
    exact ⟨rfl, hex, fun _ => trans, fun h => False.elim ((hl ▸ hlt).not_ge h)⟩
  · let ga : valRing ν := ⟨a, (mem_valRing ν _).mpr ha.ge⟩
    have residue (p : F) (hp : ν p = 1) :
        ∃ (d : Derivation ℤ (ResField ν) (ResField ν)) (φ : ResField ν),
          IsGraded ν δ s p d φ ∧ d (resMap ν gx) ≠ 0 := by
      obtain ⟨d, φ, hg⟩ := (PlaceGraded.proof k I hI hD F δ hi ν hν s p hp).1 hex.1
      have hdga : d (resMap ν ga) ≠ 0 := by
        rw [ne_eq, graded_residue_eq_zero_iff hg hex.1 hp]
        exact (le_of_eq hda).not_gt
      exact ⟨d, φ, hg, graded_moves_residue_parameter hν.trivial_on_const
        (no_two_residues I hdim F hν) hg hex.1 hp gx ga hx hdga⟩
    obtain ⟨p, hp⟩ := hν.normalized
    obtain ⟨d, φ, hg, hgx⟩ := residue p hp
    have hval : ν (δ x) = (s : WithTop ℤ) := by
      apply le_antisymm (le_of_not_gt (fun h => hgx ((graded_residue_eq_zero_iff hg hex.1 hp gx).mpr h)))
      simpa [hx0] using hex.1 x
    have hdxs := hdx.symm.trans hval
    refine ⟨by rw [hdxs, min_eq_right hsl], hex, fun h => False.elim (hsl.not_gt (hdxs ▸ h)), ?_⟩
    intro _ p hp
    obtain ⟨d, φ, hg, hxg⟩ := residue p hp
    exact ⟨gx, d, φ, rfl, hg, hxg⟩

end QS
