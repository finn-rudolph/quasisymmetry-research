module

public import QS.Proofs.QuarticRigidityQuintic
public import QS.Lib.QuarticRigidityGrade
public import QS.Lib.QuarticRigidityEntries

/-! Degree-five corrections. In the Jacobian the minors involve
the updated normal displacement. Its degree is five, so the
arclength derivative needed through degree four is unchanged. -/

@[expose] public section

namespace QS.Quartic.Ellipse

open QS.Cert Tables PressureInput PressureQuartic

noncomputable section

def Y (d : PressureData) : Pressure.Triple :=
  let x := Pressure.shape d 4
  ⟨x.N, x.L, x.T - Pressure.scalar (1 / ((5 : ℕ) : ℝ)) * Pressure.degreePart (Pressure.euler d x) 5⟩

def normal (d : PressureData) : Pressure.Poly :=
  Pressure.axial (fun l => 1 / (2 * d.k l)) * Pressure.degreePart (Pressure.longResidual d (Y d)) 5

def Z (d : PressureData) : Pressure.Triple :=
  ⟨(Y d).N + normal d,(Y d).L,(Y d).T⟩

def minors (a b : Pressure.Triple) : Pressure.Triple :=
  ⟨a.L * b.T - a.T * b.L, a.T * b.N - a.N * b.T, a.N * b.L - a.L * b.N⟩

def mTab (t : TTab) : TTab :=
  let a := XuO t
  let b := XvO t
  ⟨subO (mulO 4 a.L b.T) (mulO 4 a.T b.L),
    subO (mulO 4 a.T b.N) (mulO 4 a.N b.T),
    subO (mulO 4 a.N b.L) (mulO 4 a.L b.N)⟩

variable {d : PressureData} {J : Set ℝ} {a : ℕ} {A w l₀ : ℝ}
  {x : ℕ → ℝ → ℝ} {t y zt m l r : TTab} {tt b c e : OTab}

theorem rep_Y (h4 : RepT x J B (Pressure.shape d 4) t)
    (ht : Rep x J B (Pressure.scalar (1 / ((5 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 4)) 5) tt) :
    RepT x J B (Y d) ⟨t.N,t.L,subO t.T tt⟩ :=
  ⟨h4.1, h4.2.1, rep_sub h4.2.2 ht⟩

theorem rep_Z (hy : RepT x J B (Y d) y) (hn : Rep x J B (normal d) c) :
    RepT x J B (Z d) ⟨addO y.N c,y.L,y.T⟩ :=
  ⟨rep_add hy.1 hn, hy.2.1, hy.2.2⟩

theorem rep_normal (h : ConicInput d J a A w l₀)
    (hl : RepT (vars d A w) J 5 (Pressure.Xl d (Y d)) l)
    (hw : RepT (vars d A w) J 5 (Pressure.W d (Y d)) r)
    (he : eqvO (hcO 5 (lonOf 5 (fifth a) r l)) e = true)
    (ha : eqvO (mulO B (fifth a).k2i e) c = true) :
    Rep (vars d A w) J B (normal d) c := by
  have hi := fifth_ok h
  have hg := hi.env.guards
  have hr : Rep (vars d A w) J 5 (Pressure.longResidual d (Y d)) (lonOf 5 (fifth a) r l) :=
    rep_sub (rep_dotP hw hl) (rep_mul hi.density hi.longitudinal)
  exact rep_eqv hg (rep_mul (hi.k2i B) (rep_eqv hg (rep_hc (n' := B) hr le_rfl) he)) ha

theorem rep_change {f g : Pressure.Poly} {n : ℕ} (hf : Rep x J n f c) (hd : DegEq n f g) :
    Rep x J n g c := by
  rcases c with _ | ⟨N,T⟩
  · simp [Rep]
  · simp only [Rep, TEq] at hf ⊢
    intro l hl i j hij
    rw [MvPolynomial.coeff_C_mul, coeff_evl, ← hd (key i j) (by simpa only [key_apply0, key_apply1] using hij),
      ← coeff_evl, ← MvPolynomial.coeff_C_mul]
    exact hf l hl i j hij

theorem rep_Zl (hl : RepT x J 5 (Pressure.Xl d (Y d)) l) :
    RepT x J 4 (Pressure.Xl d (Z d)) (clip 4 l) := by
  have hz : LowZero 5 (normal d) := (lowZero_hc _ _).mul_left _
  have hn : DegEq 4 (Y d).N (Z d).N := (DegEq.add_zero (fun e h => by
    simpa only [key_eq] using hz (e 0) (e 1) (by omega))).symm
  have hu := hl.mono (m := 4) (by decide)
  exact rep_clip ⟨rep_change hu.1 ((hn.D.add (DegEq.refl _ _)).sub (DegEq.refl _ _)),
    rep_change hu.2.1 ((DegEq.refl _ _).add ((DegEq.refl _ _).mul hn)),
    rep_change hu.2.2 ((DegEq.refl _ _).sub ((DegEq.refl _ _).mul hn))⟩

theorem rep_minors (g : Guards x J) (hz : RepT x J B (Z d) zt)
    (hm : eqvT (mTab zt) m = true) :
    RepT x J 4 (minors (Pressure.Xu (Z d)) (Pressure.Xv (Z d))) m := by
  have hx := hz.mono (m := 4+1) (by decide)
  have hu := rep_Xu hx
  have hv := rep_Xv hx
  exact repT_eqv (a := mTab zt) g
    ⟨rep_sub (rep_mul hu.2.1 hv.2.2) (rep_mul hu.2.2 hv.2.1),
      rep_sub (rep_mul hu.2.2 hv.1) (rep_mul hu.1 hv.2.2),
      rep_sub (rep_mul hu.1 hv.2.1) (rep_mul hu.2.1 hv.1)⟩ hm

theorem jac_eq (d : PressureData) (X : Pressure.Triple) :
    Pressure.jacResidual d X = Pressure.dot (minors (Pressure.Xu X) (Pressure.Xv X))
      (Pressure.Xl d X) - Pressure.density d.profiles := rfl

theorem before_eq (d : PressureData) :
    before5 d = ⟨(Z d).N, (Z d).L - Pressure.axial d.k *
      Pressure.integralV (Pressure.degreePart (Pressure.jacResidual d (Z d)) 4), (Z d).T⟩ := rfl

theorem rep_before5 {I : Ins} (hi : InsOk (vars d A w) J d 5 I)
    (hz : RepT (vars d A w) J B (Z d) zt)
    (hl : RepT (vars d A w) J 5 (Pressure.Xl d (Y d)) l)
    (hm : eqvT (mTab zt) m = true)
    (he : eqvO (hcO 4 (subO (dotP 4 m (clip 4 l)) I.density)) e = true)
    (hb : eqvO (mulO B I.k (intVO (Nat.factorial 5) e)) b = true) :
    RepT (vars d A w) J B (before5 d) ⟨zt.N,subO zt.L b,zt.T⟩ := by
  have hg := hi.env.guards
  have hr : Rep (vars d A w) J 4 (Pressure.jacResidual d (Z d))
      (subO (dotP 4 m (clip 4 l)) I.density) := by
    rw [jac_eq]
    exact rep_sub (rep_dotP (rep_minors hg hz hm) (rep_Zl hl)) (hi.density.mono (by decide))
  rw [before_eq]
  exact ⟨hz.1, rep_sub hz.2.1 (rep_eqv hg (rep_mul (hi.k B) (rep_intV (n := 63)
    (rep_eqv hg (rep_hc hr le_rfl) he))) hb), hz.2.2⟩

end

end QS.Quartic.Ellipse
