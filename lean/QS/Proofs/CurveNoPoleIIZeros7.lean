module

public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Proofs.CurveNoPoleIIRowSound
import QS.Proofs.CurveNoPoleIIRow7
public import QS.Proofs.M152CurveIiAlt2SeriesR7H40Accept

public section
namespace QS.CurveNoPoleIIProof
open TStar Cert Cert.Data
variable {k : Constants ℂ} (c : Canonical k)

open M152CurveIiAlt2SeriesR7H40 (coeff0 coeff1 coeff2 coeff3 coeff4 coeff5 coeff6 coeff7)

private theorem scope : M155ClearingR7H40.source.num.all (fun t => t.2 < 256^38) = true := by
  decide +kernel

theorem r7_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesR7H40.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply stored_row_zeros c M155ClearingR7H40.cert.source (-10)
    [coeff0, coeff1, coeff2, coeff3, coeff4, coeff5, coeff6, coeff7] scope M152CurveIiAlt2SeriesR7H40Accept.proof
  exact factored_zero c (packed_row_zero c 7 (d := 196608) (by decide) (Upper.row7_value k))
    _ CurveNoPoleIIHorner7.expression scope row7_numerator row7_check

end QS.CurveNoPoleIIProof
