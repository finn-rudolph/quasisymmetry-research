module

public import QS.Proofs.QuarticRigidityQuintic
public import QS.Lib.PressureQuarticKeyLemmas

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

variable {d : PressureData} {J : Set ℝ}
  {x : ℕ → ℝ → ℝ} {t y l : TTab} {tt c : OTab}

theorem rep_Y (h4 : RepT x J B (Pressure.shape d 4) t)
    (ht : Rep x J B (Pressure.scalar (1 / ((5 : ℕ) : ℝ)) *
      Pressure.degreePart (Pressure.euler d (Pressure.shape d 4)) 5) tt) :
    RepT x J B (Y d) ⟨t.N,t.L,subO t.T tt⟩ :=
  ⟨h4.1, h4.2.1, rep_sub h4.2.2 ht⟩

/-- At the fifth step Euler uses the pressure through degree four. -/
def start5 (x : TTab) : TTab :=
  let u := PuO 4 (input 2 4) x
  let v := PvO 4 (input 2 4) x
  let e := addO (shiftUO u) (shiftVO v)
  ⟨x.N, x.L, subO x.T (mulO B (cstO 5 [(1,0)]) (hcO 5 e))⟩

theorem start5_ok {A w l₀ : ℝ} (h : ConicInput d J (↑(2 : ℕ)) A w l₀) :
    RepT (vars d A w) J B (Y d) (start5 (four 2)) := by
  have hi := input_ok h (n := 4) (by decide) le_rfl
  have hx := (four_ok h).mono (m := 4+1) (by decide)
  have he : Rep (vars d A w) J 5 (Pressure.euler d (Pressure.shape d 4))
      (addO (shiftUO (PuO 4 (input 2 4) (four 2))) (shiftVO (PvO 4 (input 2 4) (four 2)))) :=
    rep_add (rep_shiftU (rep_Pu hi hx)) (rep_shiftV (rep_Pv hi hx))
  exact rep_Y (four_ok h) (rep_mul (rep_scalar_inv (by decide)) (rep_hc he le_rfl))

theorem rep_Z (hy : RepT x J B (Y d) y) (hn : Rep x J B (normal d) c) :
    RepT x J B (Z d) ⟨addO y.N c,y.L,y.T⟩ :=
  ⟨rep_add hy.1 hn, hy.2.1, hy.2.2⟩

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

theorem jac_eq (d : PressureData) (X : Pressure.Triple) :
    Pressure.jacResidual d X = Pressure.dot (minors (Pressure.Xu X) (Pressure.Xv X))
      (Pressure.Xl d X) - Pressure.density d.profiles := rfl

theorem before_eq (d : PressureData) :
    before5 d = ⟨(Z d).N, (Z d).L - Pressure.axial d.k *
      Pressure.integralV (Pressure.degreePart (Pressure.jacResidual d (Z d)) 4), (Z d).T⟩ := rfl

end

end QS.Quartic.Ellipse
