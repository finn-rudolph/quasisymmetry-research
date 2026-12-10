module

public import QS.Statements.PlaceLeading
import QS.Lib.GradedDerivation
import QS.Lib.WeightedPlaceEvaluation
import QS.Lib.WeightedPolynomialDerivation
import QS.Lib.PolynomialDerivationEval

namespace QS
open TStar MvPolynomial

public theorem PlaceLeading.proof : PlaceLeading := by
  intro _ _ _ _ F _ _ _ _ _ D _ ν _ s hs z hz d φ hgr r y w l hl C hc hconst ρ hρ v σ hv hb
  dsimp only
  let η := fun i => resMap ν (l i)
  let top := fun i => weightedHomogeneousComponent w (w i + σ) (v i)
  let ev := eval₂ C.subtype y
  let ev₀ := eval₂ ρ η
  let c := integralCoefficients C hc
  have hρ' : (resMap ν).comp c = ρ := RingHom.ext fun a => (hρ a (c a) rfl).symm
  have evalTop (P : MvPolynomial (Fin r) C) (N : ℤ)
      (hN : ∀ m, N < m → weightedHomogeneousComponent w m P = 0) :
      ∃ H : ((-N : ℤ) : WithTop ℤ) ≤ ν (ev P),
        resMap ν (normalizedAt hz (-N) (ev P) H) = ev₀ (weightedHomogeneousComponent w N P) := by
    obtain ⟨g, hg, hg'⟩ := weighted_evaluation_residue hz c y w l hl P N hN
    change (g : F) = z ^ N * ev P at hg
    have Hint := (mem_valRing _ _).mp g.2
    rw [hg] at Hint
    refine ⟨by simpa using (val_uniformizer_mul_le hz 0 N (ev P)).mp Hint, ?_⟩
    rw [hρ'] at hg'
    refine Eq.trans ?_ hg'
    apply congrArg (resMap ν) (Subtype.ext ?_)
    simpa [normalizedAt] using hg.symm
  constructor
  · intro i
    obtain ⟨H, hdtop⟩ : ∃ H : ((-(w i+σ) : ℤ) : WithTop ℤ) ≤ ν (D (y i)),
        resMap ν (normalizedAt hz (-(w i+σ)) (D (y i)) H) = ev₀ (top i) := by
      rw [hv i]
      exact evalTop (v i) (w i+σ) (hb i)
    have hli : ((-w i : ℤ) : WithTop ℤ) ≤ ν (y i) := by
      have h := (mem_valRing _ _).mp (l i).2
      rw [hl] at h
      simpa using (val_uniformizer_mul_le hz 0 (w i) (y i)).mp h
    have hli' : normalizedAt hz (-w i) (y i) hli = l i := Subtype.ext (by simp [normalizedAt, hl])
    have hder := hgr.coeff_of_le hz hs (-w i) (y i) hli
    rw [hli'] at hder
    have hbound : (((-w i+s : ℤ)) : WithTop ℤ) ≤ ν (D (y i)) :=
      by rw [WithTop.coe_add]; exact (add_le_add hli le_rfl).trans (hs (y i))
    refine ⟨?_, ?_, ?_⟩
    · intro hgt
      change ev₀ (top i) = 0
      rw [← hdtop, normalizedAt_residue_zero_iff]
      exact (WithTop.coe_lt_coe.mpr (show -(w i + σ) < -w i+s by omega)).trans_le hbound
    · rintro rfl
      have he : -(w i + σ) = -w i + -σ := by omega
      change ev₀ (top i) = _
      rw [← hdtop]
      convert hder using 1
      · apply congrArg (resMap ν) (Subtype.ext ?_)
        change z ^ _ * _ = z ^ _ * _
        rw [he]
      · simp [neg_smul, sub_eq_add_neg]
    · intro hlt
      have hzero : resMap ν (normalizedAt hz (-w i+s) (D (y i)) hbound) = 0 :=
        (normalizedAt_residue_zero_iff ..).mpr
          ((WithTop.coe_lt_coe.mpr (show -w i+s < -(w i+σ) by omega)).trans_le H)
      rw [hzero, neg_smul] at hder
      exact sub_eq_zero.mp (by simpa [sub_eq_add_neg, η] using hder.symm)
  · intro G hG N hN j
    change ev G = 0 at hG
    change ev₀ ((⇑(mkDerivation C top))^[j] (weightedHomogeneousComponent w N G)) = 0
    induction j generalizing G N with
    | zero =>
      obtain ⟨H, he⟩ := evalTop G N hN
      rw [Function.iterate_zero_apply, ← he, normalizedAt_residue_zero_iff, hG, ν.map_zero]
      exact WithTop.coe_lt_top _
    | succ j ih =>
      let P := mkDerivation C v G
      have hP : ev P = 0 := by
        rw [show ev P = D (ev G) from eval₂_mkDerivation C.subtype y v D (fun (a : C) => hconst a a.2) hv G, hG, map_zero]
      have hwt := fun m (hm : m ∈ G.support) => weight_le_of_components_zero w G N hN hm
      have htP : weightedHomogeneousComponent w (N+σ) P =
          mkDerivation C top (weightedHomogeneousComponent w N G) := by
        simpa [P, top, add_comm σ] using weightedComponent_deriv_of_bound w v σ hb G N hwt (N+σ) le_rfl
      rw [Function.iterate_succ_apply, ← htP]
      exact ih P (N+σ) (deriv_weight_bound w v σ hb G N hwt) hP

end QS
