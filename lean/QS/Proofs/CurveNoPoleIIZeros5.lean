module

public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Proofs.CurveNoPoleIIRowSound
import QS.Proofs.CurveNoPoleIIRow5
public import QS.Proofs.M152CurveIiAlt2SeriesR5H22Accept

public section
namespace QS.CurveNoPoleIIProof
open TStar Cert Cert.Data
variable {k : Constants ℂ} (c : Canonical k)

open M152CurveIiAlt2SeriesR5H22 (coeff0 coeff1 coeff2 coeff3 coeff4 coeff5 coeff6 coeff7)

private theorem scope : M155ClearingR5H22.source.num.all (fun t => t.2 < 256^38) = true := by
  decide +kernel

theorem r5_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesR5H22.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply stored_row_zeros c M155ClearingR5H22.cert.source (-6)
    [coeff0, coeff1, coeff2, coeff3, coeff4, coeff5, coeff6, coeff7] scope M152CurveIiAlt2SeriesR5H22Accept.proof
  exact factored_zero c (packed_row_zero c 5 (d := 32768) (by decide) (Upper.row5_value k))
    _ CurveNoPoleIIHorner5.expression scope row5_numerator row5_check

end QS.CurveNoPoleIIProof
