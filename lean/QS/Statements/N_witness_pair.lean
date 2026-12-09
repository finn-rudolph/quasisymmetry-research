module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

/-- Witness for (N), `lean/statements/N.md`, Witnesses: the hypotheses of (N) other than ellipticity can be met.
There are a closed embedded C¹ curve and a C^∞ pair along it. -/
def N_witness_pair : Prop :=
  ∃ (γ : ℝ → E3) (L : ℝ) (N : Set E3) (B u : E3 → E3), IsClosedCurve γ L ∧ IsPair ∞ γ N B u

end QS
