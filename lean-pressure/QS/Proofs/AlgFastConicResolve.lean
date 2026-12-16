module

public import QS.Proofs.AlgFastConicAngular
public import QS.Proofs.AlgFastConicPatch
public import QS.Proofs.AlgFastConicDescent

/-! Classify at the differential prime by the ten Lie equations.
Only its angular case needs a further blowup. Specialize back to
the residue field of the *given* place and classify the stationary
system there. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch ActiveClock Pressure IndependentClock

noncomputable section

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : ParticularAlg.Chart d J s}
  {v : Place (polar h).k (polar h).G} {e : Germ}

def Classified {L : Type} [Field L] (y : ℕ → L) :=
  Shapes (y 4) (y 5) (y 12) (y 40) (y 41) (y 42)

theorem Patch.resolve (q : Patch h v e) :
    ∃ (L : Type) (_ : Field L) (_ : Algebra ℂ L) (π : (algebra h e).toSubring →+* L)
      (y : ℕ → L), Centre v.V π ∧ View π (polar h) e y ∧
        (∃ i ∈ Slice.weights, y i = 1) ∧ Classified y := by
  obtain ⟨F,_,_,p,r,m,y,hr,l,hz,hy,g⟩ := q.specialize
  let := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  obtain ⟨L,_,_,π,c⟩ := at_centre v (A := algebra h e)
    (fun z hm => (v.V.valuation_le_one_iff _).mp (q.bounded_all z hm))
  let := charZero_of_injective_algebraMap (algebraMap ℂ L).injective
  have h₁ {T : Type} [Field T] (f : (algebra h e).toSubring →+* T) :
      ∃ i ∈ Slice.weights, (f ∘ y) i = 1 := by
    obtain ⟨i,hi,hu⟩ := hy
    exact ⟨i,hi,by rw [Function.comp_apply,hu,map_one]⟩
  have w := View.of_lift l (p.down c _ hz)
  rw [hr] at w
  refine ⟨L,inferInstance,inferInstance,π,π ∘ y,c,w,h₁ π,?_⟩
  by_cases hf : Shell.Free ℂ (p.φ ∘ y)
  · rcases Shell.ten_jets _ (h₁ p.φ) (fun n _ => Shell.Lie.zero g n) with ha|hv|ha|hi
    · exact (hf (fun i hi => (ha i hi).tower_top ℂ)).elim
    · exact .inl (p.vertical c hv)
    · have hslow : ∀ i ∈ slow, state h i ∈ algebra h e := by
        intro i hi
        have hg : ∀ i ∈ slow, i ∈ quad ∧ Shell.order i = 0 := by decide +kernel
        have hh := l i (hg i hi).1
        rw [Shell.point,(hg i hi).2,pow_zero,one_mul] at hh
        exact hh ▸ (y i).property
      exact (exclude_cone p l hz hslow hf (h₁ p.φ) ha).elim
    exact .inr (.inl (p.isotropic c hi))
  have ha := not_not.mp (show ¬¬∀ i ∈ Slice.coords, IsAlgebraic ℂ ((p.φ ∘ y) i) from hf)
  exact Fixed.classify (p.stationary c (still g (fun i hi => p.kill _ (ha i hi))))

end

end QS.Conic20
