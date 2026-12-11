module

public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Proofs.CurveNoPoleIIRowSound
import QS.Proofs.CurveNoPoleIIRow0
public import QS.Proofs.M152CurveIiAlt2SeriesR0XiAccept

public section
namespace QS.CurveNoPoleIIProof
open TStar Cert Cert.Data
variable {k : Constants ℂ} (c : Canonical k)

open M152CurveIiAlt2SeriesR0Xi (coeff0 coeff1 coeff2 coeff3 coeff4 coeff5 coeff6 coeff7)

private theorem scope : M155ClearingR0Xi.source.num.all (fun t => t.2 < 256^38) = true := by
  decide +kernel

theorem r0_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesR0Xi.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply stored_row_zeros c M155ClearingR0Xi.cert.source (-2)
    [coeff0, coeff1, coeff2, coeff3, coeff4, coeff5, coeff6, coeff7] scope M152CurveIiAlt2SeriesR0XiAccept.proof
  exact row_zero c (packed_row_zero c 0 (d := 64) (by decide) (Upper.row0_value k))
    _ scope row0_check

end QS.CurveNoPoleIIProof
