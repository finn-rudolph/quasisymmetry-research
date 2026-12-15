module

public import QS.Lib.QuarticRigidityPlain
public import QS.Lib.QuarticRigidityParts

/-! Kept separately for the large longitudinal corrections. First
reduce the three components of each derivative, then take their dot
product. -/

@[expose] public section

namespace QS.Quartic.Tables

open QS.Cert PressureInput

noncomputable section

def GoodA (x : ℕ → ℝ → ℝ) (J : Set ℝ) (d : PressureData) (n : ℕ) (t : TTab) (a : OTab) : Prop :=
  ∀ {X : Pressure.Triple}, RepT x J B X t →
    Rep x J B (Pressure.axial (fun l => 1 / (2 * d.k l)) *
      Pressure.degreePart (Pressure.longResidual d X) n) a

def lonOf (n : ℕ) (I : Ins) (w l : TTab) : OTab :=
  subO (dotP n w l) (mulO n I.density I.longitudinal)

variable {x : ℕ → ℝ → ℝ} {J : Set ℝ} {d : PressureData}
  {n : ℕ} {I : Ins} {X : Pressure.Triple} {t : TTab}

theorem triple_check {s t : TTab} (hn : eqvO s.N t.N = true) (hl : eqvO s.L t.L = true)
    (ht : eqvO s.T t.T = true) : eqvT s t = true := by
  rw [eqvT, hn, hl, ht]; rfl

theorem goodA (hi : InsOk x J d n I) (hn : n ≤ B)
    {l w : TTab} {a : OTab} (hl : eqvT (xlP n I t) l = true)
    (hw : eqvT (wP n I t) w = true)
    (ha : eqvO (mulO B I.k2i (hcO n (lonOf n I w l))) a = true) :
    GoodA x J d n t a := by
  intro X hx
  have g := hi.env.guards
  have hd := repT_eqv g (rep_xlP hi (hx.mono hn)) hl
  have hv := repT_eqv g (rep_wP hi (hx.mono hn)) hw
  have he : Rep x J n (Pressure.longResidual d X) (lonOf n I w l) :=
    rep_sub (rep_dotP hv hd) (rep_mul hi.density hi.longitudinal)
  exact rep_eqv g (rep_mul (hi.k2i B) (rep_hc (n' := B) he le_rfl)) ha

theorem rep_beforeL (hi : InsOk x J d n I) (h : RepT x J B X t) (hn : n ≤ B) (h₂ : 2 ≤ n)
    {tt a b : OTab}
    (ht : Rep x J B (Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n) tt)
    (ha : GoodA x J d n ⟨t.N,t.L,subO t.T tt⟩ a)
    (hb : eqvO (mulO B I.k (intVO (Nat.factorial n)
      (hcO (n - 1) (jacP (n - 1) I ⟨addO t.N a, t.L, subO t.T tt⟩)))) b = true) :
    RepT x J B (Pressure.beforeFree d n X) ⟨addO t.N a, subO t.L b, subO t.T tt⟩ := by
  have g := hi.env.guards
  have hy : RepT x J B
      ⟨X.N, X.L, X.T - Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n⟩
      ⟨t.N, t.L, subO t.T tt⟩ := ⟨h.1, h.2.1, rep_sub h.2.2 ht⟩
  have hz : RepT x J B
      ⟨X.N + Pressure.axial (fun l => 1 / (2 * d.k l)) * Pressure.degreePart (Pressure.longResidual d
        ⟨X.N, X.L, X.T - Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n⟩) n,
        X.L, X.T - Pressure.scalar (1 / (n : ℝ)) * Pressure.degreePart (Pressure.euler d X) n⟩
      ⟨addO t.N a, t.L, subO t.T tt⟩ :=
    ⟨rep_add hy.1 (ha hy), hy.2.1, hy.2.2⟩
  exact ⟨hz.1, rep_sub hz.2.1 (rep_eqv g (rep_mul (hi.k B) (rep_intV (n := 63)
    (rep_hc (rep_jacP (hi.mono (k := n - 1) (by omega) (by omega)) (hz.mono (by omega))) le_rfl))) hb),
    hz.2.2⟩

end

end QS.Quartic.Tables
