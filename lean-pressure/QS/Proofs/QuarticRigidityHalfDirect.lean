module

public import QS.Proofs.QuarticRigidityHalfLong5Part0

/-! A symbolic fifth-degree shape for the half-speed calculation.
Leave the longitudinal and Jacobian operations unevaluated here. This
lets the two final checks be stated as closed Boolean computations. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half

open QS.Cert PressureInput Tables

noncomputable section

def rawZ5 : TTab := ⟨addO y5.N (mulO B (fifth 2).k2i long5rOp),y5.L,y5.T⟩

def rawJac : OTab := subO (dotP 4 (mTab rawZ5) (clip 4 ar)) (fifth 2).density

def rawBf5 : TTab :=
  ⟨rawZ5.N, subO rawZ5.L (mulO B (fifth 2).k (intVO (Nat.factorial 5) (hcO 4 rawJac))), rawZ5.T⟩

theorem raw_before_rep {d : PressureData} {J : Set ℝ} {A ω l₀ : ℝ}
    (h : ConicInput d J (↑(2 : ℕ)) A ω l₀) :
    RepT (vars d A ω) J B (before5 d) rawBf5 := by
  have hi := fifth_ok h
  have hg := hi.env.guards
  have hy : RepT (vars d A ω) J B (Y d) y5 :=
    Ellipse.rep_Y (stage4 h).shape (t5_rep h)
  have hl : RepT (vars d A ω) J 5 (Pressure.Xl d (Y d)) ar :=
    repT_eqv hg (rep_xlP hi (hy.mono (by decide)))
      (triple_check arN_check arL_check arT_check)
  have hw : RepT (vars d A ω) J 5 (Pressure.W d (Y d)) wi :=
    repT_eqv hg (rep_wP hi (hy.mono (by decide)))
      (triple_check wiN_check wiL_check wiT_check)
  have hr : Rep (vars d A ω) J 5 (Pressure.longResidual d (Y d)) (lonOf 5 (fifth 2) wi ar) :=
    rep_sub (rep_dotP hw hl) (rep_mul hi.density hi.longitudinal)
  have hz : RepT (vars d A ω) J B (Z d) rawZ5 :=
    Ellipse.rep_Z hy (rep_mul (hi.k2i B) (rep_hc (n' := B) hr le_rfl))
  have hm : RepT (vars d A ω) J 4 (minors (Pressure.Xu (Z d)) (Pressure.Xv (Z d))) (mTab rawZ5) := by
    have hx := hz.mono (m := 4+1) (by decide)
    have hu := rep_Xu hx
    have hv := rep_Xv hx
    exact ⟨rep_sub (rep_mul hu.2.1 hv.2.2) (rep_mul hu.2.2 hv.2.1),
      rep_sub (rep_mul hu.2.2 hv.1) (rep_mul hu.1 hv.2.2),
      rep_sub (rep_mul hu.1 hv.2.1) (rep_mul hu.2.1 hv.1)⟩
  have hj : Rep (vars d A ω) J 4 (Pressure.jacResidual d (Z d)) rawJac := by
    rw [jac_eq]
    exact rep_sub (rep_dotP hm (rep_Zl hl)) (hi.density.mono (by decide))
  rw [before_eq]
  exact ⟨hz.1, rep_sub hz.2.1 (rep_mul (hi.k B) (rep_intV (L := Nat.factorial 5)
    (n := 63) (rep_hc hj le_rfl))), hz.2.2⟩

end

end QS.Quartic.Ellipse.Half
