module

public import QS.Defs.CertPlaceMeaning

@[expose] public section

namespace QS

open Cert.Place TStar

/-- Kind 10 at a regular place (`lean/statements/CertPlaceSound.md`, Statement 2; `swarm/M152/lemma.md`,
clause R (iii); M152/1 congruence charts).
At a `δ`-regular place `ν` and for `T ≠ 0` with `ν T > 0`, `ν (δ T) ≥ ν T`: if the letters take values of
nonnegative valuation (except the inverse letters), satisfy the inverse pairs and the declared derivatives, and the
inputs and `δ T` are the values of the exact windows and of the speed expression, then a passing certificate with
expected coefficient `E` at order `m` gives `T ^ (-m) f ≡ E(x)` modulo `T` times the valuation ring, so `E(x)` has
positive valuation when the residual `f` vanishes; a passing field check gives `f = 0`. -/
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
