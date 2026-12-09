module

public import QS.Defs.CertChart
public import QS.Defs.CertTable

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertTableSound` (`lean/statements/CertSound.md`, Witnesses): at all complex constants `k`,
the chart values `chartVal k` and X91's letters at the chart `chartSymbols k` meet its two hypotheses under
X91's alphabet `x91Alph`, so the statement applies in `ChartRing`. -/
def CertTable_witness_chart : Prop :=
  ∀ k : TStar.Constants ℂ,
    (∀ (l : Fin 24) (j : ℕ), x91Alph[(l : ℕ)]? = some (j, false) → chartSymbols k l = chartVal k j) ∧
    (∀ (l : Fin 24) (j : ℕ), x91Alph[(l : ℕ)]? = some (j, true) → chartVal k j * chartSymbols k l = 1)

end QS
