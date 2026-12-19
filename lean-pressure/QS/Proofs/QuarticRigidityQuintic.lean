module

public import QS.Proofs.QuarticRigidityFifth
public import QS.Proofs.QuarticRigidityRecurrence
public import QS.Lib.QuarticRigidityJacobian
import QS.Lib.PressureQuarticU

/-! At the last step the three columns with v-degree at least two
are already fixed before the free displacement. Its u⁵ term can
affect the Pu and Pv entries only from u-degree four onwards. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert Tables PressureInput PressureQuartic

noncomputable section

def before5 (d : PressureData) := Pressure.beforeFree d 5 (Pressure.shape d 4)

theorem before5_eq (d : PressureData) {i j : ℕ} (h : i+j+1 = 5) (hj : 2 ≤ j) :
    (fun l => ((5 : ℕ) + (1 : ℝ)) * Pressure.coeff
      (Pressure.terminal d (Pressure.shape d 5) 5) i j l) =
    (fun l => ((5 : ℕ) + (1 : ℝ)) * Pressure.coeff
      (Pressure.terminal d (before5 d) 5) i j l) := by
  have hx := ueqT_advance d 5 (Pressure.shape d 4)
  have hu := ueq_Pu (d := d) (hx.mono (show 4+1 ≤ 5 by decide))
  have hv := ueq_Pv (d := d) (hx.mono (show 4+1 ≤ 5 by decide))
  funext l
  rw [curl_eq d _ (i := i) (j := j) (by omega), curl_eq d (before5 d) (i := i) (j := j) (by omega)]
  rw [show Pressure.shape d 5 = Pressure.advance d 5 (Pressure.shape d 4) by rfl]
  have huu := hu (key i (j+1)) (by rw [key_apply0]; omega)
  have hvv := hv (key (i+1) j) (by rw [key_apply0]; omega)
  change Pressure.coeff _ i (j+1) = Pressure.coeff _ i (j+1) at huu
  change Pressure.coeff _ (i+1) j = Pressure.coeff _ (i+1) j at hvv
  rw [huu, hvv]
  rfl

end

end QS.Quartic.Ellipse
