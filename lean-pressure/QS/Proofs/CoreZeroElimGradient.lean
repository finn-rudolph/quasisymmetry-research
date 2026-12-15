module

public import QS.Proofs.CoreZeroElimThree
public import QS.Proofs.CoreZeroElimForms
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Eliminate the two degree-seventeen slots from the full differential. Only the error along the complex normal can enter without a shear factor. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {l a h d : C} {χ u v y r t : F} {e α Ω γ : Form}

def applyTo (Ω : Form) (X : VF) : C := fun x => Ω x (X x)

theorem Sm.applyTo {X : VF} (p : Sm b Ω) (q : Sm b X) : Sm b (applyTo Ω X) :=
  (p.and q).mono fun _ i => i.1.clm_apply i.2

def Weighted (Ω : Form) (f : F) (X : VF) := fixed (applyTo Ω X)*f

/-- Differential in the moving plane. α is the negative dual of B.
All slots have been divided by the same 16!, including r and t. -/
structure Gradient (b : Background) (l : C) (e α : Form) (χ u v y r t : F) where
  g₁ : Form
  g₂ : Form
  g₃ : Form
  g₄ : Form
  g₅ : Form
  h₁ : Equivariant b g₁
  h₂ : Equivariant b g₂
  h₃ : Equivariant b g₃
  h₄ : Equivariant b g₄
  h₅ : Equivariant b g₅
  row : ∀ {X}, Sm b X → Cong b (act X χ)
    (Weighted e t X + Weighted α r X + Weighted g₁ (fixed l*r) X +
     Weighted g₂ χ X + Weighted g₃ u X + Weighted g₄ v X + Weighted g₅ y X)

def GradientRow (b : Background) (e α γ : Form) (χ r t : F) :=
  ∀ {X}, Sm b X → Cong b (act X χ)
    (Weighted e t X + Weighted α r X + Weighted γ χ X)

theorem Gradient.reduce (q : Gradient b l e α χ u v y r t)
    (i : First b l χ u v y) (p : Links b l χ r t a h d)
    (s : Regular b l) (z : Vanishes b l) :
    ∃ γ, Equivariant b γ ∧ GradientRow b e α γ χ r t := by
  obtain ⟨f,g,k⟩ := i.solve s z
  have B := (base b).extend χ
  have sub {f} (m : Span b (fixed l*χ) f) : Span b χ f :=
    B.use (fun w => B.low w) (B.mul ((base b).generator _) s) m
  obtain ⟨c,hc,ic⟩ := sub f
  obtain ⟨o,ho,io⟩ := sub g
  obtain ⟨m,hm,im⟩ := sub k
  refine ⟨_,((((q.h₁.times p.u).add q.h₂).add (q.h₃.times hc)).add
    (q.h₄.times ho)).add (q.h₅.times hm),?_⟩
  intro X sx
  have U : Cong b u (fixed c*χ) := ic
  have V : Cong b v (fixed o*χ) := io
  have Y : Cong b y (fixed m*χ) := im
  have w := (((((Cong.refl (b := b) (Weighted e t X + Weighted α r X)).add
    (p.u_row.mul (q.h₁.sm.applyTo sx))).add (Cong.refl (Weighted q.g₂ χ X))).add
    (U.mul (q.h₃.sm.applyTo sx))).add (V.mul (q.h₄.sm.applyTo sx))).add (Y.mul (q.h₅.sm.applyTo sx))
  apply (q.row sx).trans (w.eq _)
  funext z x
  simp only [Weighted,fixed,applyTo,times,Pi.add_apply,Pi.mul_apply,add_apply,smul_apply,smul_eq_mul]
  ring

def leading (l a h d : C) := h*a+l*d
def drift (l a : C) (α γ : Form) := times a α + times l γ
def omegaForm (l a h d : C) (e α γ : Form) :=
  times (leading l a h d) e + times l (drift l a α γ)

/-- S is defined by the cleared identity, so its differentiated estimates
must apply to the actual residual, with the fit fixed at z. -/
def remainder (l : C) (χ : F) (Ω : Form) : Forms :=
  fun z x => (l x*l x) • fderiv ℝ (χ z) x - (χ z x) • Ω x

theorem remainder_sm (p : Sm b l) (q : Smooth b χ) (s : Sm b Ω) :
    FormsSm b (remainder l χ Ω) := by
  filter_upwards [p,q,s] with x hx qx sx z
  exact ((hx.mul hx).smul ((qx z).fderiv_right (m := ∞) (by simp))).sub ((qx z).smul sx)

theorem Links.omega (p : Links b l χ r t a h d) (s : Regular b l)
    (E : Equivariant b e) (A : Equivariant b α) (G : Equivariant b γ) :
    Equivariant b (omegaForm l a h d e α γ) :=
  (E.times ((p.v.mul p.u).add (s.mul p.lower))).add
    (((A.times p.u).add (G.times s)).times s)

theorem Links.factor (p : Links b l χ r t a h d) (s : Sm b l)
    (E : Sm b e) (A : Sm b α) (g : GradientRow b e α γ χ r t) {X} (sx : Sm b X) :
    ∃ f k, Low b f ∧ Low b k ∧
      slot (remainder l χ (omegaForm l a h d e α γ)) X =
        fixed (applyTo e X)*f + fixed l*k := by
  have u : Low b (fixed l*r-fixed a*χ) := p.u_row
  have v : Low b (fixed l*t-(fixed h*r+fixed d*χ)) := p.v_row
  have w := ((v.mul (E.applyTo sx)).add (u.mul (A.applyTo sx))).add
    (Order.mul (g sx) s)
  refine ⟨_,_,u.mul p.v.sm,w,?_⟩
  funext z x
  simp only [slot,remainder,omegaForm,drift,leading,times,Weighted,act,D,fixed,applyTo,
    Pi.sub_apply,Pi.mul_apply,Pi.add_apply,sub_apply,add_apply,smul_apply,smul_eq_mul]
  ring

theorem Links.discard (p : Links b l χ r t a h d) (s : Regular b l) (q : Smooth b χ)
    (E : Equivariant b e) (A : Equivariant b α) (G : Equivariant b γ)
    (g : GradientRow b e α γ χ r t) (small : Small b l) (k : Small b (applyTo e b.K)) :
    Discard b (remainder l χ (omegaForm l a h d e α γ)) := by
  refine ⟨remainder_sm s.sm q (p.omega s E A G).sm,?_,?_⟩
  · intro X sx
    obtain ⟨f,v,hf,hv,eq⟩ := p.factor s.sm E.sm A.sm g sx
    rw [eq]
    exact (hf.mul (E.sm.applyTo sx)).add (hv.mul s.sm)
  obtain ⟨f,v,hf,hv,eq⟩ := p.factor s.sm E.sm A.sm g (smoothK b)
  rw [eq]
  exact (k.discount hf).add (small.discount hv)

end
end QS.CoreZero.Elim
