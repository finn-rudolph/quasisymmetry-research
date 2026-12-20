module

public import QS.Statements.FlatFrontier
public import QS.Statements.FamilyTranslation
public import QS.Statements.SymmetryOfMatch
public import QS.Statements.TranslationDefect
public import QS.Statements.IsodynamicJoinGeometry
public import QS.Statements.IsodynamicJoinShear
public import QS.Statements.FlatFrontierEstimates
public import QS.Proofs.FlatFrontierSum
import QS.Proofs.FlatFrontierReverse
import QS.Proofs.FlatFrontierReduce
import QS.Proofs.FrontierBand
import QS.Proofs.FamilyTranslation
import QS.Proofs.SymmetryOfMatch
import QS.Proofs.TranslationDefect
import QS.Proofs.IsodynamicJoinGeometry
import QS.Proofs.IsodynamicJoinShear
import QS.Proofs.FlatFrontierEstimates
import QS.Lib.FrenetCross

/-! Lane M310, B4.5 (`statements/FlatFrontier.md`, M280 proofs/B4.5). Assembly.

The route of M280 proofs/B4.5 §2, "Σ":
1. Label reversal (normalization (i)): `FlatReverse`, proved.
2. The collar of §1 (normalizations (ii), (iii), the objects and the product chart; choice 1 of
   §4): `exists_flatCollar`, open.
3. C (`QS.FlatFrontierEstimates`, frozen): C.1 and the mean C.5.
4. E1 with E2a: `flat_highModes`, open. E2b: `flat_fixedModes`, open. They carry R, S, O, G.
5. Σ: `FlatCollar.exists_departure_eq_zero` (FlatFrontierSum), proved.
6. B4.5.0: `FlatCollar.continues_of_F_eq_zero` (FlatFrontierReduce).
-/

public section

namespace QS.FlatFrontierProof

open Set

/-- **The collar** (M280 proofs/B4.5 §1 and §4, choice 1). With the known side below, there is a
normalized rotational collar on a band interval around `t₀`: after the sign change (ii)
`(M, N, Φ_v, Z, e) ↦ (-M, -N, Φ_{-v}, -Z, -e)` the speed is positive, the primitive vanishes on
the join, and the product chart `χ` with `ψ ∘ χ = ψ`, `X = ∂_ψ`, `R = ∂_φ` exists on
`[-ε, ε] × ℝ²`. Uses B4.1a, B4.1c, B4.1d and J1 (`w(t₀) ≠ 0`). -/
theorem exists_flatCollar (_h41a : FamilyTranslation) (_h41c : SymmetryOfMatch)
    (_h41d : TranslationDefect) (_hJ1 : IsodynamicJoinGeometry)
    {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
    {Φ : ℝ → E3 → E3} {Z : E3 → E3} {o e : E3} {t₀ : ℝ}
    (_h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (_hbelow : MatchesRotationOn V s (I ∩ Iio t₀) Z o e)
    (_hjet : ∀ n, HasFluxStrengthJet B X t₀ n) :
    ∃ d : FlatCollar, d.Valid ∧ IsBandInterval I d.I ∧ d.V = {x ∈ V | s x ∈ d.I} ∧
      d.B = B ∧ d.s = s ∧ d.X = X ∧ d.o = o ∧ d.t₀ = t₀ ∧
      ((d.Z = Z ∧ d.e = e) ∨ (d.Z = -Z ∧ d.e = -e)) := sorry

/-- **E1 with E2a** (M280 proofs/B4.5 §2; B4.5_E1b, B4.5_O4, B4.5_expansions; the rows R of
M288). The high azimuthal modes of the departure are of order `F_τ^{1+η}` with arbitrary decay
in `n`. Uses J1, J2 and C. -/
theorem flat_highModes (_hJ1 : IsodynamicJoinGeometry) (_hJ2 : IsodynamicJoinShear)
    (_hC : FlatFrontierEstimates) (d : FlatCollar) (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) : d.HighModes := sorry

/-- **E2b** (M280 proofs/B4.5 §2 and B4.5_E2b). Each fixed nonzero mode of the departure is
`O(τ^M F_τ^{3/2})` for every `M`. Uses J1, J2 and C. -/
theorem flat_fixedModes (_hJ1 : IsodynamicJoinGeometry) (_hJ2 : IsodynamicJoinShear)
    (_hC : FlatFrontierEstimates) (d : FlatCollar) (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) : d.FixedModes := sorry

theorem matches_neg {V : Set E3} {s : E3 → ℝ} {D : Set ℝ} {Z : E3 → E3} {o e : E3}
    (h : MatchesRotationOn V s D (-Z) o (-e)) : MatchesRotationOn V s D Z o e := by
  intro t ht x hx
  have := h t ht hx
  simp only [Pi.neg_apply, rotationField, cross_neg_left'] at this
  simpa [rotationField] using this

/-- B4.5 with the known side below. -/
theorem continues_of_below (h41a : FamilyTranslation) (h41c : SymmetryOfMatch)
    (h41d : TranslationDefect) (hJ1 : IsodynamicJoinGeometry) (hJ2 : IsodynamicJoinShear)
    (hC : FlatFrontierEstimates)
    {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {X : ℝ → ℝ × ℝ → E3} {M N : ℤ}
    {Φ : ℝ → E3 → E3} {Z : E3 → E3} {o e : E3} {t₀ : ℝ}
    (h : FrontierSetting V B p s I X M N Φ Z o e t₀)
    (hbelow : MatchesRotationOn V s (I ∩ Iio t₀) Z o e)
    (hjet : ∀ n, HasFluxStrengthJet B X t₀ n) :
    FrontierSetting.Continues V s I Z o e t₀ := by
  obtain ⟨d, hv, hI, hV, hB, hs, hX, ho, ht, hZe⟩ :=
    exists_flatCollar h41a h41c h41d hJ1 h hbelow hjet
  have hjet' : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n := by
    rw [hB, hX, ht]; exact hjet
  obtain ⟨hC1, -, -, -, -, -, -, hmean⟩ := hC d hv hjet'
  have hzero := d.exists_departure_eq_zero hv hC1 hmean
    (flat_highModes hJ1 hJ2 hC d hv hjet') (flat_fixedModes hJ1 hJ2 hC d hv hjet')
  obtain ⟨E, hE, htE, hm⟩ := FlatCollar.continues_of_F_eq_zero hv hzero
  refine ⟨E, FrontierBand.isBandInterval_trans hI hE, ht ▸ htE, ?_⟩
  have hm' : MatchesRotationOn V s E d.Z o d.e := by
    intro t htE' x hx
    have hx' : x ∈ leaf d.V d.s t := by
      rw [hV, hs, FrontierBand.leaf_sep (hE.1 htE')]
      exact hx
    have := hm t htE' hx'
    rwa [ho] at this
  rcases hZe with ⟨hZ, he⟩ | ⟨hZ, he⟩
  · rw [hZ, he] at hm'; exact hm'
  · rw [hZ, he] at hm'; exact matches_neg hm'

/-- B4.5 from its companions. -/
theorem flatFrontier_of (h41a : FamilyTranslation) (h41c : SymmetryOfMatch)
    (h41d : TranslationDefect) (hJ1 : IsodynamicJoinGeometry) (hJ2 : IsodynamicJoinShear)
    (hC : FlatFrontierEstimates) : FlatFrontier := by
  intro V B p s I X M N Φ Z o e t₀ h hjet
  rcases h.known with hb | ha
  · exact continues_of_below h41a h41c h41d hJ1 hJ2 hC h hb hjet
  · have hb' : MatchesRotationOn V (fun y => -s y) (Neg.neg ⁻¹' I ∩ Iio (-t₀)) Z o e := by
      rw [FlatReverse.preimage_inter_Iio, FlatReverse.matches_neg_iff]; exact ha
    exact FlatReverse.continues_of_neg (continues_of_below h41a h41c h41d hJ1 hJ2 hC
      (FlatReverse.frontierSetting_neg h) hb' fun n => FlatReverse.fluxJet_neg (hjet n))

end QS.FlatFrontierProof

end

public theorem QS.FlatFrontier.proof : QS.FlatFrontier :=
  QS.FlatFrontierProof.flatFrontier_of QS.FamilyTranslation.proof QS.SymmetryOfMatch.proof
    QS.TranslationDefect.proof QS.IsodynamicJoinGeometry.proof QS.IsodynamicJoinShear.proof
    QS.FlatFrontierEstimates.proof
