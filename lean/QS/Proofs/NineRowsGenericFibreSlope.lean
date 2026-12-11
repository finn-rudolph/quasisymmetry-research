module

public import QS.Proofs.NineRowsGenericFibreCentres
public import QS.Proofs.NineRowsGenericFibreBranchLength

public section
namespace QS.NineRowsGenericFibreProof
open TStar
noncomputable section

/-- M165 C3–C5, slope charts. The common affine point and the residual
four-jet would generate a finite algebra of generic dimension at least eight
and closed dimension at most seven. -/
theorem exclude_slope (k : Constants ℂ) (hd : k.dl=1) (hf : k.hF≠0) (d : Direction) (m : RadialModel k d)
    (b : SlopeCentre) (hb : m.y (match b with | .u => 1 | .v => 2)=1) : False := sorry

end
end QS.NineRowsGenericFibreProof
