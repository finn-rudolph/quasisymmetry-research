module

public import QS.Defs.TStarSystem
public import QS.Data.CertA1Table

@[expose] public section

namespace QS

open TStar

/-- `lean/statements/CertA1.md`: M163's Theorem A, identity A1 (`swarm/M163/lane/result.md`, Theorem A), at every
choice of complex constants, in X91's chart ring: R4 = (4/t) R3 + t c R1 - τ₁ R0 with τ₁ = -2cd + cu - δ ω_G / 6.
R0, R1, R3 are X91's rows `row k j`; R4 is the row `R4_H13` of `swarm/M146/attach/rows/rows_chart.txt`, a table of
`QS/Data/CertA1Table.lean` specialized like X91's rows. The first certificate theorem (`swarm/M169/design.md`). -/
def CertA1 : Prop :=
  ∀ k : Constants ℂ,
    proj (specialize k Cert.A1.R4_H13) =
      4 * proj (xi 0) * row k 3 + coord .t * coord .c * row k 1 -
        (-2 * coord .c * coord .d + coord .c * coord .u - algebraMap ℂ ChartRing (k.dl * k.omG / 6)) * row k 0

end QS
