module

public import QS.Defs.TStarGradings
import QS.Lib.CollisionLineFactorsJets
import QS.Lib.CollisionFirstCoefficients
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! Inputs on the two lines of M165 Lemma 12, prior to taking the norm. -/

public section
namespace QS.TStar.Grading

/-- X89's pivot solve on the two formal lines (M165 Lemma 10). -/
theorem linePivot_unique (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0) (C D : ℂ)
    (h : (C = 3 ∧ D = 5) ∨ (C = 2 ∧ D = 3)) :
    ∃! p, IsPivotCorrection PowerSeries.C k ![1,C,D] PowerSeries.X p := by
  apply collisionFormalPivot k hk hh
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> intro j <;> fin_cases j <;> norm_num

/-- The two factor jets of V2 and V3; the product and its order are deduced separately. -/
theorem lineFactor_coefficients (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0) (C D : ℂ)
    (h : (C = 3 ∧ D = 5) ∨ (C = 2 ∧ D = 3)) (p : FirstCorrection (PowerSeries ℂ))
    (hp : IsPivotCorrection PowerSeries.C k ![1,C,D] PowerSeries.X p) :
    let q : Fin 3 → ℂ := ![1,C,D]
    let r := lineLayer k q p 1
    let v := r.re + splitRoot PowerSeries.C k q PowerSeries.X * r.im
    let g := profileG k
    let K := profileK k
    (∀ i < 5, PowerSeries.coeff i r.re = 0 ∧ PowerSeries.coeff i v = 0) ∧
    PowerSeries.coeff 5 r.re = -(9/4)*K ∧ PowerSeries.coeff 5 v = -(9/4)*K ∧
    (K = 0 → PowerSeries.coeff 6 r.re =
        (if C = 3 then -g*(43*g+42)/600 else -g*(22*g+15)/160) ∧
      PowerSeries.coeff 6 v = (if C = 3 then -g*(47*g-6)/200 else -g*(164*g-15)/480)) :=
  LineFactorProof.line_jets k hk hh C D h p hp

/-- The full double-root axis identity, M165 Lemma 12(d), including the common imaginary part. -/
theorem lineFactor_axis (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0) (C D : ℂ)
    (h : (C = 3 ∧ D = 5) ∨ (C = 2 ∧ D = 3)) (p : FirstCorrection (PowerSeries ℂ))
    (hp : IsPivotCorrection PowerSeries.C k ![1,C,D] PowerSeries.X p)
    (hg : profileG k = 0) (hK : profileK k = 0) :
    let q : Fin 3 → ℂ := ![1,C,D]
    (∀ i : Fin 9, (lineLayer k q p i).re = 0) ∧ p.s0 = 0 ∧
    (∃ β : PowerSeries ℂ, ∀ i : Fin 9, ∃ c : ℚ, (lineLayer k q p i).im = PowerSeries.C (c : ℂ)*β) ∧
    (C = 3 → (∀ n < 3, PowerSeries.coeff n (lineLayer k q p 1).im = 0) ∧
      PowerSeries.coeff 3 (lineLayer k q p 1).im = 18) := by
  have hCD : C ≠ 0 ∧ D ≠ 0 := by
    rcases h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> norm_num
  obtain ⟨hr,hs,hi⟩ := LineFactorProof.axis_series k hk hh C D hCD.1 hCD.2 p hp hg hK
  refine ⟨hr,hs,⟨LineFactorProof.axisFactor k C D,fun i => ⟨collisionC (nineIndex i),hi i⟩⟩,?_⟩
  intro h3
  obtain ⟨rfl,rfl⟩ : C = 3 ∧ D = 5 := h.resolve_right (fun hh => by rw [hh.1] at h3; norm_num at h3)
  rw [hi]
  exact LineFactorProof.axis_factor_order k

end QS.TStar.Grading
