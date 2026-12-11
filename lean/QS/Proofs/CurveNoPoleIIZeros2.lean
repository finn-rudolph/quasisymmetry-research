module

public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Proofs.CurveNoPoleIIRowSound
import QS.Proofs.CurveNoPoleIIRow2
public import QS.Proofs.M152CurveIiAlt2SeriesR2W21Accept

public section
namespace QS.CurveNoPoleIIProof
open TStar Cert Cert.Data
variable {k : Constants ℂ} (c : Canonical k)

open M152CurveIiAlt2SeriesR2W21 (coeff0 coeff1 coeff2 coeff3 coeff4 coeff5 coeff6 coeff7)

private theorem scope : M155ClearingR2W21.source.num.all (fun t => t.2 < 256^38) = true := by
  decide +kernel

theorem r2_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesR2W21.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply stored_row_zeros c M155ClearingR2W21.cert.source (-7)
    [coeff0, coeff1, coeff2, coeff3, coeff4, coeff5, coeff6, coeff7] scope M152CurveIiAlt2SeriesR2W21Accept.proof
  exact factored_zero c (packed_row_zero c 2 (d := 1024) (by decide) (Upper.row2_value k))
    _ CurveNoPoleIIHorner2.expression scope row2_numerator row2_check

end QS.CurveNoPoleIIProof
