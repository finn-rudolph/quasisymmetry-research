module

public import QS.Defs.CertChart
public import QS.Defs.TStarSystem
public import QS.Data.CertWitness
public import Mathlib.RingTheory.Derivation.Basic

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertDerivSound` (`lean/statements/CertSound.md`, Witnesses): at all complex constants `k`,
the components of the accepted derivation step (`QS.CertDeriv_witness_accept`) meet its two hypotheses for
`δ = 512 • D k` (X91's derivation over ℤ) at `x = chartVal k`: the accepted step is a step of X91's `D`. -/
def CertDeriv_witness_chart : Prop :=
  ∀ k : TStar.Constants ℂ,
    (∀ c ∈ Witness.d30_comps, eval (chartVal k) c.2 =
      mono (chartVal k) (dropVar Witness.d30_B c.1) *
        ((512 : ℤ) • (TStar.D k).restrictScalars ℤ) (chartVal k c.1)) ∧
    (∀ j, j ∉ Witness.d30_comps.map Prod.fst →
      ((512 : ℤ) • (TStar.D k).restrictScalars ℤ) (chartVal k j) = 0)

end QS
