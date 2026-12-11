module

public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Proofs.CurveNoPoleIIRowSound
import QS.Proofs.CurveNoPoleIIRow1
public import QS.Proofs.M152CurveIiAlt2SeriesR1W12Accept

public section
namespace QS.CurveNoPoleIIProof
open TStar Cert Cert.Data
variable {k : Constants ℂ} (c : Canonical k)

open M152CurveIiAlt2SeriesR1W12 (coeff0 coeff1 coeff2 coeff3 coeff4 coeff5 coeff6 coeff7)

private theorem scope : M155ClearingR1W12.source.num.all (fun t => t.2 < 256^38) = true := by
  decide +kernel

theorem r1_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesR1W12.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply stored_row_zeros c M155ClearingR1W12.cert.source (-5)
    [coeff0, coeff1, coeff2, coeff3, coeff4, coeff5, coeff6, coeff7] scope M152CurveIiAlt2SeriesR1W12Accept.proof
  exact factored_zero c (packed_row_zero c 1 (d := 1024) (by decide) (Upper.row1_value k))
    _ CurveNoPoleIIHorner1.expression scope row1_numerator row1_check

end QS.CurveNoPoleIIProof
