module

public import QS.Lib.QuarticRigiditySplit

/-! The lower arclength jet suffices for the Jacobian. A separate
checkpoint for the homogeneous residual avoids differentiating any
displacement term of degree m. -/

@[expose] public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput

noncomputable section

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData}
  {n : ℕ} {I : Ins} {X : Pressure.Triple} {t : TTab}

def clip (n : ℕ) (t : TTab) : TTab :=
  ⟨throughO n t.N, throughO n t.L, throughO n t.T⟩

def jacOf (n : ℕ) (I : Ins) (t l : TTab) : OTab :=
  subO (detP n (XuO t) (XvO t) l) I.density

def GoodB (x : ℕ → ℝ → ℝ) (J : Set ℝ) (d : PressureData) (n : ℕ) (t : TTab) (b : OTab) : Prop :=
  ∀ {X : Pressure.Triple}, RepT x J B X t →
    Rep x J B (Pressure.axial d.k *
      Pressure.integralV (Pressure.degreePart (Pressure.jacResidual d X) (n-1))) b

theorem truncate {f : Pressure.Poly} {s : OTab} (h : Rep x J n f s) :
    Rep x J n f (throughO n s) := by
  rcases s with _ | ⟨N,T⟩
  · trivial
  · change Rep x J n f (some (N, thT n T))
    simp only [Rep, TEq] at h ⊢
    intro l hl i j hij
    rw [coeff_tpoly_thT, ite_eq_left hij]
    exact h l hl i j hij

theorem rep_clip (h : RepT x J n X t) : RepT x J n X (clip n t) :=
  ⟨truncate h.1, truncate h.2.1, truncate h.2.2⟩

theorem goodB (hi : InsOk x J d n I) (hn : n ≤ B) (h₂ : 2 ≤ n)
    {l : TTab} {r b : OTab}
    (hl : eqvT (xlP (n-1) I (clip (n-1) t)) l = true)
    (hr : eqvO (hcO (n-1) (jacOf (n-1) I t l)) r = true)
    (hb : eqvO (mulO B I.k (intVO (Nat.factorial n) r)) b = true) :
    GoodB x J d n t b := by
  intro X hx
  have g := hi.env.guards
  have hk := hi.mono (k := n-1) (by omega) (by omega)
  have hd := repT_eqv g (rep_xlP hk (rep_clip (hx.mono (by omega)))) hl
  have hy := hx.mono (m := n-1+1) (by omega)
  have he : Rep x J (n-1) (Pressure.jacResidual d X) (jacOf (n-1) I t l) :=
    rep_sub (rep_detP (rep_Xu hy) (rep_Xv hy) hd) hk.density
  exact rep_eqv g (rep_mul (hi.k B) (rep_intV (n := 63)
    (rep_eqv g (rep_hc he le_rfl) hr))) hb

theorem rep_beforeAB (h : RepT x J B X t)
    {tt a b : OTab}
    (ht : Rep x J B (Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n) tt)
    (ha : GoodA x J d n ⟨t.N,t.L,subO t.T tt⟩ a)
    (hb : GoodB x J d n ⟨addO t.N a,t.L,subO t.T tt⟩ b) :
    RepT x J B (Pressure.beforeFree d n X) ⟨addO t.N a, subO t.L b, subO t.T tt⟩ := by
  have hy : RepT x J B
      ⟨X.N, X.L, X.T - Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n⟩
      ⟨t.N, t.L, subO t.T tt⟩ := ⟨h.1, h.2.1, rep_sub h.2.2 ht⟩
  have hz : RepT x J B
      ⟨X.N + Pressure.axial (fun l => 1 / (2 * d.k l)) * Pressure.degreePart (Pressure.longResidual d
        ⟨X.N, X.L, X.T - Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n⟩) n,
        X.L, X.T - Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n⟩
      ⟨addO t.N a, t.L, subO t.T tt⟩ :=
    ⟨rep_add hy.1 (ha hy), hy.2.1, hy.2.2⟩
  exact ⟨hz.1, rep_sub hz.2.1 (hb hz), hz.2.2⟩

end

end QS.Quartic.Tables
