module

import QS.Statements.IsodynamicContinuation_of
import QS.Statements.TranslationDefect
import QS.Statements.FiniteOrderCommonLine
import QS.Statements.IsodynamicJoinGeometry
import QS.Statements.IsodynamicJoinShear
import QS.Statements.FlatFrontierEstimates
import QS.Proofs.JointBoozerAtlas
import QS.Proofs.JointBoozerFamily

namespace QS

-- The assembly takes exactly seven inputs and yields the frozen bridge.
example (h : IsodynamicContinuation_of) (ha : FamilyTranslation)
    (hb : RotationIsTranslation) (hc : SymmetryOfMatch) (vary : VaryingFrontier)
    (finite : FiniteOrderFrontier) (flat : FlatFrontier) : IsodynamicContinuation :=
  h ⟨JointBoozerAtlas.proof, ha, hb, hc, vary, finite, flat⟩

-- The atlas can start from B4's per-surface quasisymmetry alone on a regular band.
example {V B p s I} (band : IsRegularBand V B p s I)
    (qs : ∀ t ∈ I, IsQuasisymmetricOn (leaf V s t) B s) : HasJointAtlas V B s I := by
  refine (JointBoozerAtlas.proof V B p s I band ?_).1
  intro t ht
  obtain ⟨X, _, _, _, chart, _⟩ := qs t ht
  exact ⟨X, chart⟩

-- The three local outputs are identical. Check the endpoint of the match
-- with B4.1c, using just the shared setting.
example (vary : VaryingFrontier) (finite : FiniteOrderFrontier) (flat : FlatFrontier)
    (matchSymm : SymmetryOfMatch) {V B p s I X M N Φ Z o e t₀}
    (h : FrontierSetting V B p s I X M N Φ Z o e t₀) :
    ∃ E, IsBandInterval I E ∧ t₀ ∈ E ∧
      IsRotationSymmetry {x ∈ V | s x ∈ E} ∅ B s E o e := by
  have hc : FrontierSetting.Continues V s I Z o e t₀ := by
    by_cases h0 : HasFluxStrengthJet B X t₀ 0
    · by_cases hf : ∀ n, HasFluxStrengthJet B X t₀ n
      · exact flat _ _ _ _ _ _ _ _ _ _ _ _ _ h hf
      · exact finite _ _ _ _ _ _ _ _ _ _ _ _ _ h ⟨h0, not_forall.mp hf⟩
    · exact vary _ _ _ _ _ _ _ _ _ _ _ _ _ h h0
  obtain ⟨E, hE, ht, hm⟩ := hc
  exact ⟨E, hE, ht,
    (matchSymm _ _ _ _ _ h.band _ _ _ _ _ h.translation _ _ h.unit _ hE hm).1⟩

-- J2's explicitly evaluated row is definitionally the existing rowC of 01.
example (j2 : IsodynamicJoinShear) {d : FlatCollar} (h : d.Valid)
    (jet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) :
    let a := fun t => JointBoozer.rowC d.B d.s (d.X t) (1, 0)
    let b := fun t => JointBoozer.rowC d.B d.s (d.X t) (0, 1)
    a d.t₀ * deriv b d.t₀ - b d.t₀ * deriv a d.t₀ ≠ 0 :=
  j2 _ _ _ _ _ _ _ _ _ _ _ _ _ h.frontier h.below (jet 2)

end QS
