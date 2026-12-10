module

public import QS.Defs.TStarSystem
public import Mathlib.RingTheory.AlgebraicIndependent.Basic
public import Mathlib.RingTheory.Localization.FractionRing

@[expose] public section

namespace QS.TStar

def IsDStable (k : Constants ℂ) (I : Ideal ChartRing) : Prop :=
  ∀ f ∈ I, D k f ∈ I

def Moving (k : Constants ℂ) (I : Ideal ChartRing) : Prop :=
  ∃ i : Coord, D k (coord i) ∉ I

def ConstMod (I : Ideal ChartRing) (f : ChartRing) : Prop :=
  ∃ c : ℂ, f - algebraMap ℂ ChartRing c ∈ I

noncomputable def trdegMod (I : Ideal ChartRing) : Cardinal :=
  Algebra.trdeg ℂ (FractionRing (ChartRing ⧸ I))

end QS.TStar
