module

public import QS.Defs.CertPoly
public import QS.Defs.TStarChart
public import QS.Defs.TStarTerms

@[expose] public section

namespace QS.Cert

open TStar

noncomputable section

def chartVal (k : Constants ℂ) (j : ℕ) : ChartRing :=
  if h : j < 7 then coord (![Coord.t, .c, .d, .a, .u, .v, .eta] ⟨j, h⟩)
  else if h' : j < 21 then
    algebraMap ℂ ChartRing (![k.dl, k.hF, k.hFF, k.hFFF, k.hFFFF, k.omF, k.omG, k.lFF, k.lFG, k.lGG,
      k.mFFF, k.mFFG, k.mFGG, k.mGGG] ⟨j - 7, by omega⟩)
  else 0

def chartSymbols (k : Constants ℂ) : Fin 24 → ChartRing :=
  symbols (coord .t) (coord .c) (coord .d) (coord .a) (coord .u) (coord .v) (coord .eta)
    (proj (xi 0)) (proj (xi 1)) (proj (xi 2)) (algebraMap ℂ ChartRing) k

end

end QS.Cert
