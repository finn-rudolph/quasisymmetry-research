module

public import QS.Proofs.FlatFrontierFixedActive
public import QS.Proofs.FlatFrontierFixedTangent
import QS.Proofs.FlatFrontierFixedStrength
import QS.Proofs.FlatFrontierModeLocal

/-! E2b, closing the active-level hypothesis of the system with S.7. -/

public section

namespace QS.FlatFixed

open Set Filter Topology Meridian FlatCollar FrontierStrip
open scoped ContDiff

theorem feed_est {d : FlatCollar} (hv : d.Valid)
    (hC : FlatFrontierEstimates) (hj : IsodynamicJoinShear)
    (hjet : ∀ i, HasFluxStrengthJet d.B d.X d.t₀ i)
    {δ : ℝ} {P : Budget} (hp : Pays d δ P) {n : ℤ} (hn : n ≠ 0) :
    Est (cut P d.active) (chartX (feed d * d.fieldMode (d.frame.u d.departure) n)) := by
  let k := scale d * value d (fun x => -d.frame.L x / d.frame.ρ x)
  let H := value d d.Hcoef
  let u := d.fieldMode (d.frame.u d.departure) n
  have he : Near (feed d * u) (k * (H*u)) := by
    filter_upwards [Ioc_mem_nhdsGT hv.width] with ψ hψ
    intro m
    have hc : couple d (d.base (ψ,m)) = _ :=
      coupling hv (base_mem hv (y := (ψ,m)) (box_of hv le_rfl ⟨hψ.1.le,hψ.2⟩))
    simp only [feed,k,H,Pi.mul_apply,value,hc,Complex.ofReal_mul,mul_assoc]
  obtain ⟨-,hv',-⟩ := hC d hv hjet
  obtain ⟨hu,hxu⟩ := cost_mode ((small_u hv hv').modes hv) hn hp.delta
  obtain ⟨hh,hxh⟩ := cost_H hv hp.delta
    (FlatFrontierComponents.H_on_active hC hj d hv hjet)
  have hr := hv.regular
  have hk : SmoothPeriod d.ε d.L k := (reg_scale hv hv.width le_rfl).mul
    (reg_value hv le_rfl (hr.smooth_L.neg.div hr.smooth_rho (fun _ hx => (hr.rho_pos hx).ne')))
  have rH := reg_value hv le_rfl (H_smooth hv)
  have ru := field_period hv le_rfl (hr.smooth_u (smooth_v hv)) n
  have hx : Est (cut P d.active) (chartX (H*u)) :=
    ((product_cost hv hp hh hxu).add (product_cost hv hp hxh hu)).replace
      (xd.mul hv.width rH ru)
  exact ((hx.mul hk hv.width hv.length).add
    ((product_cost hv hp hh hu).mul (xd.regular hv.width hk) hv.width hv.length)).replace
      (he.x.trans (xd.mul hv.width hk (rH.mul ru)))

end QS.FlatFixed
