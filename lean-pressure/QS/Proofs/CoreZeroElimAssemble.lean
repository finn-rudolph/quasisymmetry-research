module

public import QS.Proofs.CoreZeroElimGradient
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Use one open tube for the identities, the differentiated estimates and all frozen rotations. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

def spinP (b : Background) (e : Form) (P Q : C) (x : E3) :=
  e x (b.K x) = P x * ↑(fderiv ℝ b.Ψ x (normal b.B x)) +
    Q x * ↑(fderiv ℝ b.Ψ x (binormal b.B x))

structure Geometry (b : Background) (e α : Form) : Prop where
  n : Sm b (normal b.B)
  l : Sm b (binormal b.B)
  shearNat : Regular b (shear b.B)
  shearSm : Small b (shear b.B)
  zero : Vanishes b (shear b.B)
  normal : Equivariant b e
  dual : Equivariant b α
  dual_unit : UnitAt b (applyTo α b.K)
  angle : Small b (applyTo e b.K)
  spin : ∃ P Q, Sm b P ∧ Sm b Q ∧ ∀ᶠ x in 𝓝ˢ b.Γ, spinP b e P Q x
  testN : ∀ᶠ x in 𝓝ˢ b.Γ, e x (CoreZero.normal b.B x) = 1
  testL : ∀ᶠ x in 𝓝ˢ b.Γ, e x (binormal b.B x) = Complex.I

variable {b : Background} {W : Set E3} {a h d : C} {u v y r t : F} {e α γ : Form}

def data (b : Background) (a h d : C) (e α γ : Form) : Coeff where
  Ω := omegaForm (shear b.B) a h d e α γ
  A := applyTo (drift (shear b.B) a α γ) b.K
  S := remainder (shear b.B) b.amplitude (omegaForm (shear b.B) a h d e α γ)

def offset (b : Background) (a : C) (α γ : Form) : C :=
  applyTo (drift (shear b.B) a α γ) (binormal b.B) -
    (fun _ => Complex.I) * applyTo (drift (shear b.B) a α γ) (normal b.B)

theorem equation (s : Sm b (shear b.B)) (q : Smooth b b.amplitude) (Ω : Form)
    (o : Sm b Ω) :
    ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, AmplitudeAt (shear b.B) (b.amplitude z)
      Ω (remainder (shear b.B) b.amplitude Ω z) x := by
  filter_upwards [s,q,o,remainder_sm s q o] with x sx qx ox hx z
  refine ⟨sx,qx z,ox,hx z,Eventually.of_forall fun y v => ?_⟩
  simp only [remainder,sub_apply,smul_apply,smul_eq_mul]
  ring

theorem Geometry.assemble (g : Geometry b e α) (hw : b.Ready W) (tr : Transport b)
    (q : Smooth b b.amplitude) (p : Links b (shear b.B) b.amplitude r t a h d)
    (m : Equivariant b γ) (j : GradientRow b e α γ b.amplitude r t) :
    ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Elimination V w := by
  let Ω := omegaForm (shear b.B) a h d e α γ
  let w := data b a h d e α γ
  let f := leading (shear b.B) a h d
  have s := g.shearNat
  have B := (p.v.mul p.u).add (s.mul p.lower)
  have β := ((g.dual.times p.u).add (m.times s)).sm
  have O : Equivariant b Ω := p.omega s g.normal g.dual m
  have eq := equation s.sm q Ω O.sm
  have rem := p.discard s q g.normal g.dual m j g.shearSm g.angle
  obtain ⟨M,mp,bound⟩ := O.bounds g.l
  obtain ⟨D,dp,R⟩ := ((eventually_gt_atTop (0:ℝ)).and
    (rem.bounds tr g.n g.l w rfl)).exists
  obtain ⟨P,Q,sp,sq,k⟩ := g.spin
  have mask : ∀ᶠ x in 𝓝ˢ b.Γ, x ∈ W := hw.open_fit.mem_nhdsSet.mpr hw.around
  have all := mask.and (eq.and ((β.applyTo (smoothK b)).and
    ((B.sm.mul sp).and ((B.sm.mul sq).and (k.and
    (g.testN.and (g.testL.and (bound.and R))))))))
  obtain ⟨V,op,inc,sub⟩ := mem_nhdsSet_iff_exists.mp all
  refine ⟨V,fun _ hx => (sub hx).1,op,inc,w,?_⟩
  refine ⟨fun z _ _ hx => (sub hx).2.1 z,?_,?_,?_,?_,?_,?_⟩
  · refine ⟨fun _ hx => (sub hx).2.2.1.contDiffWithinAt,f*P,f*Q,
      fun _ hx => (sub hx).2.2.2.1.contDiffWithinAt,
      fun _ hx => (sub hx).2.2.2.2.1.contDiffWithinAt,?_⟩
    intro x hx
    have h := (sub hx).2.2.2.2.2.1
    unfold spinP at h
    simp only [CoreZero.spin,w,data,omegaForm,times,applyTo,f,Pi.add_apply,Pi.mul_apply,
      add_apply,smul_apply,smul_eq_mul,h]
    ring
  · intro x hx
    simp only [w,data,applyTo,drift,times,Pi.add_apply,add_apply,smul_apply,smul_eq_mul,
      g.zero x hx,zero_mul,add_zero]
    exact mul_ne_zero (p.first x hx) (g.dual_unit x hx)
  · intro x hx
    simp only [w,data,omegaForm,times,leading,Pi.add_apply,Pi.mul_apply,add_apply,
      smul_apply,smul_eq_mul,g.zero x hx,zero_mul,add_zero,core g.testN hx,mul_one]
    exact mul_ne_zero (p.second x hx) (p.first x hx)
  · have o : Sm b (offset b a α γ) :=
      (β.applyTo g.l).sub ((Sm.cnst _).mul (β.applyTo g.n))
    refine ⟨_,fun _ hx => (core o hx).continuousAt,?_⟩
    intro x hx
    have h := (sub hx).2.2.2.2.2.2
    simp only [w,data,offset,applyTo,omegaForm,times,Pi.sub_apply,Pi.mul_apply,
      Pi.add_apply,add_apply,smul_apply,smul_eq_mul,h.1,h.2.1]
    ring
  · exact ⟨M,mp,fun z _ _ hx => (sub hx).2.2.2.2.2.2.2.2.1 z⟩
  exact ⟨D,dp.le,fun z _ _ hx => (sub hx).2.2.2.2.2.2.2.2.2 z⟩

theorem Geometry.finish (g : Geometry b e α) (hw : b.Ready W) (tr : Transport b)
    (q : Smooth b b.amplitude) (i : First b (shear b.B) b.amplitude u v y)
    (j : Last b (shear b.B) b.amplitude u v y r t a h)
    (k : Gradient b (shear b.B) e α b.amplitude u v y r t) :
    ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Elimination V w := by
  obtain ⟨a',d,p⟩ := j.solve g.shearNat g.zero i
  obtain ⟨γ,m,r⟩ := k.reduce i p g.shearNat g.zero
  exact g.assemble hw tr q p m r

end
end QS.CoreZero.Elim
