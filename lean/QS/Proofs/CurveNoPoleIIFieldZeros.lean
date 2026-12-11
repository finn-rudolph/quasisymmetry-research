module

public import QS.Proofs.CurveNoPoleIICoeff
public import QS.Proofs.M152CurveIiAlt2SeriesDaAccept
public import QS.Proofs.M152CurveIiAlt2SeriesDvAccept
public import QS.Proofs.M152CurveIiAlt2SeriesDeAccept

public section
namespace QS.CurveNoPoleIIProof
open TStar Cert.Data
variable {k : Constants ℂ} (c : Canonical k)

theorem da_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesDa.cert := by
  apply coeff_zero c _ rfl rfl M152CurveIiAlt2SeriesDaAccept.proof
  exact field_residual c (chart_a_value c) (chart_D_a_value c)

theorem dv_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesDv.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply coeff_zero c _ rfl rfl M152CurveIiAlt2SeriesDvAccept.proof
  exact field_residual c (chart_v_value c) (chart_D_v_value c)

theorem de_zeros : WindowZeros (letters c) M152CurveIiAlt2SeriesDe.cert := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply coeff_zero c _ rfl rfl M152CurveIiAlt2SeriesDeAccept.proof
  exact field_residual c (chart_e_value c) (chart_D_e_value c)

end QS.CurveNoPoleIIProof
