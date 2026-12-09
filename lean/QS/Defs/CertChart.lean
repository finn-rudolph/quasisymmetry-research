module

public import QS.Defs.CertPoly
public import QS.Defs.TStarChart
public import QS.Defs.TStarTerms

/-! The chart values of the certificate variables (`swarm/M169/design.md`, the meaning): a certificate
polynomial in the variables 0-20 is evaluated in X91's `ChartRing` at fixed constants. -/

@[expose] public section

namespace QS.Cert

open TStar

noncomputable section

/-- The values of the certificate variables in the chart ring at constants `k`: 0-6 the coordinates
t, c, d, a, u, v, η, 7-20 the fourteen constants in X91's order (`QS.TStar.symbols`), every other
variable 0. -/
def chartVal (k : Constants ℂ) (j : ℕ) : ChartRing :=
  if h : j < 7 then coord (![Coord.t, .c, .d, .a, .u, .v, .eta] ⟨j, h⟩)
  else if h' : j < 21 then
    algebraMap ℂ ChartRing (![k.dl, k.hF, k.hFF, k.hFFF, k.hFFFF, k.omF, k.omG, k.lFF, k.lFG, k.lGG,
      k.mFFF, k.mFFG, k.mFGG, k.mGGG] ⟨j - 7, by omega⟩)
  else 0

/-- The values of X91's 24 letters in the chart ring at constants `k`, as `QS.TStar.specialize` followed
by the projection to the chart ring gives them. -/
def chartSymbols (k : Constants ℂ) : Fin 24 → ChartRing :=
  symbols (coord .t) (coord .c) (coord .d) (coord .a) (coord .u) (coord .v) (coord .eta)
    (proj (xi 0)) (proj (xi 1)) (proj (xi 2)) (algebraMap ℂ ChartRing) k

end

end QS.Cert
