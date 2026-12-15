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

variable {d : PressureData} {J : Set ℝ} {a i j : ℕ} {A w l₀ : ℝ}

structure Before (d : PressureData) (J : Set ℝ) (A w : ℝ) (t y : TTab) : Prop where
  shape : RepT (vars d A w) J B (before5 d) t
  W : RepT (vars d A w) J 5 (Pressure.W d (before5 d)) y

theorem before_curl (h : ConicInput d J a A w l₀) {t y : TTab} {u v : OTab}
    (ht : Before d J A w t y)
    (hij : i+j+1 = 5) (hj : 2 ≤ j)
    (hu : eqvO (coeffO i (j+1) (puP 5 (fifth a) y t)) u = true)
    (hv : eqvO (coeffO (i+1) j (pvP 5 (fifth a) y t)) v = true) :
    Rep (vars d A w) J B (Pressure.axial fun l => ((5 : ℕ) + (1 : ℝ)) *
      Pressure.coeff (Pressure.terminal d (Pressure.shape d 5) 5) i j l) (curl i j u v) := by
  rw [before5_eq d hij hj]
  exact rep_curl (fifth_ok h) (ht.shape.mono (by decide)) ht.W hij hu hv

theorem rep_t5 (h : ConicInput d J a A w l₀) {t y : TTab} {e : OTab}
    (ht : Ready d J A w 4 t y)
    (he : eqvO (hcO 5 (addO (shiftUO (puP 4 (input a 4) y t))
      (shiftVO (pvP 4 (input a 4) y t)))) e = true) :
    Rep (vars d A w) J B (Pressure.scalar (1 / ((5 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 4)) 5)
      (mulO B (cstO 5 [(1,0)]) e) := by
  have hi := input_ok h (n := 4) (by decide) le_rfl
  have hx := ht.shape.mono (m := 4+1) (by decide)
  exact rep_mul (rep_scalar_inv (by decide)) (rep_eqv hi.env.guards (rep_hc (n' := B)
    (rep_add (rep_shiftU (rep_puP hi ht.W hx)) (rep_shiftV (rep_pvP hi ht.W hx))) le_rfl) he)

end

end QS.Quartic.Ellipse
