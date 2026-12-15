module

public import QS.Lib.QuarticRigidityJacobian

/-! Separate the three minors in the cubic homogeneous
Jacobian coefficient, as for the degree-five displacement. -/

@[expose] public section

namespace QS.Quartic.Tables

open PressureInput

noncomputable section

def minor3 (t : TTab) : TTab :=
  let a := XuO t
  let b := XvO t
  ⟨subO (mulO 3 a.L b.T) (mulO 3 a.T b.L),
    subO (mulO 3 a.T b.N) (mulO 3 a.N b.T),
    subO (mulO 3 a.N b.L) (mulO 3 a.L b.N)⟩

def col3 (a c : Pressure.Triple) : Pressure.Triple :=
  ⟨a.L*c.T-a.T*c.L, a.T*c.N-a.N*c.T, a.N*c.L-a.L*c.N⟩

theorem minor_eq (d : PressureData) (X : Pressure.Triple) :
    Pressure.jacResidual d X = Pressure.dot (col3 (Pressure.Xu X) (Pressure.Xv X))
      (Pressure.Xl d X) - Pressure.density d.profiles := rfl

theorem minorB {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData}
    {I : Ins} {t l m : TTab} {r b : OTab} (hi : InsOk x J d 4 I)
    (hl : eqvT (xlP 3 I (clip 3 t)) l = true)
    (hm : eqvT (minor3 t) m = true)
    (hr : eqvO (hcO 3 (subO (dotP 3 m l) I.density)) r = true)
    (hb : eqvO (mulO B I.k (intVO (Nat.factorial 4) r)) b = true) :
    GoodB x J d 4 t b := by
  intro X hx
  have g := hi.env.guards
  have hk := hi.mono (k := 3) (by decide) (by decide)
  have hd := repT_eqv g (rep_xlP hk (rep_clip (hx.mono (by decide)))) hl
  have hu := rep_Xu (hx.mono (m := 3+1) (by decide))
  have hv := rep_Xv (hx.mono (m := 3+1) (by decide))
  have hy : RepT x J 3 (col3 (Pressure.Xu X) (Pressure.Xv X)) m := repT_eqv (a := minor3 t) g
    ⟨rep_sub (rep_mul hu.2.1 hv.2.2) (rep_mul hu.2.2 hv.2.1),
      rep_sub (rep_mul hu.2.2 hv.1) (rep_mul hu.1 hv.2.2),
      rep_sub (rep_mul hu.1 hv.2.1) (rep_mul hu.2.1 hv.1)⟩ hm
  have he : Rep x J 3 (Pressure.jacResidual d X) (subO (dotP 3 m l) I.density) := by
    rw [minor_eq]
    exact rep_sub (rep_dotP hy hd) hk.density
  exact rep_eqv g (rep_mul (hi.k B) (rep_intV (n := 63)
    (rep_eqv g (rep_hc he le_rfl) hr))) hb

end

end QS.Quartic.Tables
