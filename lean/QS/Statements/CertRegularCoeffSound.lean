module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place TStar

/-- M152's congruence charts, clause R(iii). Extracting the first surviving coefficient
gives a congruence modulo T, hence a residue equation for a vanishing residual. -/
def CertRegularCoeffSound : Prop :=
  ∀ (ps : Pairs) (ds : List (Option Cert.Place.Poly)) (c : SeriesCert),
    ∀ (F : Type) [Field F] [Algebra ℂ F] (ν : AddValuation F (WithTop ℤ))
      (δ : Derivation ℂ F F), IsPlace ν → IsDRegular ν δ →
    ∀ T : F, T ≠ 0 → 0 < ν T → ν T ≤ ν (δ T) →
    ∀ (x args : ℕ → F),
      (∀ j < c.arity, j ∉ ps.map Prod.snd → 0 ≤ ν (x j)) →
      (∀ ij ∈ ps, x ij.1 * x ij.2 = 1) →
      (∀ j p, ds[j]? = some (some p) → δ (x j) = p.value x) →
      (∀ i w, c.inputs[i]? = some w → args i = w.specialize x T) →
      c.speed.value x args T δ = δ T →
      let f := c.residual.value x args T δ
      (checkSeries (.regular ps ds) c = true → ∀ p, c.expected.head? = some p →
        ν T ≤ ν (T ^ (-c.first) * f - p.value x) ∧ (f = 0 → 0 < ν (p.value x))) ∧
      (checkField (.regular ps ds) c none = true → f = 0)

end QS
