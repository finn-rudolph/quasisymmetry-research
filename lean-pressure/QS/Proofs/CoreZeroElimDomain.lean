module

public import QS.Proofs.CoreZeroResponse
public import QS.Proofs.CoreZeroTubular
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Scalar rows in the two frozen variations and in the rigid error. Work on a neighborhood of the compact core so each finite calculation can shrink the tube. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

abbrev C := E3 → ℂ
abbrev F := E3 → C
abbrev Pair := (E3 → VF) × (E3 → VF)

def fixed {E : Type} (f : E3 → E) : E3 → E3 → E := fun _ => f
def liftR (f : RF) : C := fun x => ↑(f x)
def act (X : VF) (f : F) : F := fun z => D X (f z)
def unit (i : Fin 3) : VF := fun _ => EuclideanSpace.single i 1

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
  {b : Background} {W : Set E3} {X : VF}

def Sm (b : Background) (f : E3 → E) : Prop :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ContDiffAt ℝ ∞ f x

def Same (b : Background) {A : Type} (f g : E3 → E3 → A) : Prop :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, f z x = g z x

theorem core {P : E3 → Prop} (h : ∀ᶠ x in 𝓝ˢ b.Γ, P x) {x} (hx : x ∈ b.Γ) : P x :=
  (eventually_nhdsSet_iff_forall.mp h x hx).self_of_nhds

theorem near {P : E3 → Prop} (h : ∀ᶠ x in 𝓝ˢ b.Γ, P x) :
    ∀ᶠ x in 𝓝ˢ b.Γ, ∀ᶠ y in 𝓝 x, P y := by
  apply eventually_nhdsSet_iff_forall.mpr
  intro x hx
  exact eventually_eventually_nhds.mpr (eventually_nhdsSet_iff_forall.mp h x hx)

theorem domain {f : E3 → E} (o : IsOpen W) (a : b.Γ ⊆ W) (s : ContDiffOn ℝ ∞ f W) :
    Sm b f :=
  (show ∀ᶠ x in 𝓝ˢ b.Γ, x ∈ W from o.mem_nhdsSet.mpr a).mono
    fun _ h => s.contDiffAt (o.mem_nhds h)

theorem Sm.bound {f : E3 → E} (h : Sm b f) :
    ∀ᶠ M : ℝ in atTop, ∀ᶠ x in 𝓝ˢ b.Γ, ‖f x‖ ≤ M :=
  b.around_bound (f := fun x => ‖f x‖) fun _ hx => (core h hx).continuousAt.norm

theorem Sm.diff {f : E3 → E} (h : Sm b f) : Sm b (fderiv ℝ f) :=
  h.mono fun _ s => s.fderiv_right (by simp)

theorem Sm.dir {f : E3 → E} (h : Sm b f) (k : Sm b X) : Sm b (D X f) :=
  (h.diff.and k).mono fun _ s => s.1.clm_apply s.2

theorem Sm.coord {X : VF} (h : Sm b X) (i : Fin 3) : Sm b (fun x => X x i) :=
  h.mono fun _ s => contDiffAt_euclidean.mp s i

theorem Sm.cnst (a : E) : Sm b (fun _ => a) := Eventually.of_forall fun _ => contDiffAt_const
theorem Sm.unit (i) : Sm b (unit i) := Sm.cnst _

theorem Sm.complex {f : RF} (h : Sm b f) : Sm b (liftR f) :=
  h.mono fun x s => Complex.ofRealCLM.contDiff.contDiffAt.comp x s

theorem Sm.add {f g : E3 → E} (h : Sm b f) (k : Sm b g) : Sm b (f+g) :=
  (h.and k).mono fun _ s => s.1.add s.2

theorem Sm.sub {f g : E3 → E} (h : Sm b f) (k : Sm b g) : Sm b (f-g) :=
  (h.and k).mono fun _ s => s.1.sub s.2

theorem Sm.mul {f g : C} (h : Sm b f) (k : Sm b g) : Sm b (f*g) :=
  (h.and k).mono fun _ s => s.1.mul s.2

theorem Sm.inv {f : C} (h : Sm b f) (e : ∀ x ∈ b.Γ, f x ≠ 0) : Sm b (f⁻¹) := by
  apply eventually_nhdsSet_iff_forall.mpr
  intro x hx
  filter_upwards [eventually_nhdsSet_iff_forall.mp h x hx,
    (core h hx).continuousAt.eventually_ne (e x hx)] with y sy hy
  exact sy.inv hy

theorem smoothK (b : Background) : Sm b b.K :=
  domain b.fill.equilibrium.isOpen b.fill.axis.1 b.core.extended.action.generator_smooth
theorem smoothB (b : Background) : Sm b b.B :=
  domain b.fill.equilibrium.isOpen b.fill.axis.1 b.fill.equilibrium.field_smooth

def variations (b : Background) : Pair :=
  (fun z => varU b.B b.K (fitOrigin b.K z) (fitAxis b.K z),
   fun z => varV b.B (fitOrigin b.K z) (fitAxis b.K z))
def rigid (b : Background) : Pair := (fun z => b.K - fit b.K z, fun z => b.K - fit b.K z)

def atom (A : Pair) (l : List (Fin 3)) (k : Fin 3 ⊕ Fin 3) : F :=
  fun z => liftR (pds l (pairComp (A.1 z) (A.2 z) k))

/-- Smooth coefficients depend only on x. Neither the comparisons nor
the equalities require a choice of z depending on x. -/
inductive Order (b : Background) (A : Pair) (n : ℕ) : F → Prop
  | zero : Order b A n 0
  | jet (l : List (Fin 3)) (k : Fin 3 ⊕ Fin 3) (h : l.length ≤ n) :
      Order b A n (atom A l k)
  | sub {f g} (hf : Order b A n f) (hg : Order b A n g) : Order b A n (f-g)
  | mul {f a} (h : Order b A n f) (ha : Sm b a) : Order b A n (fixed a*f)
  | eq {f g} (h : Order b A n f) (e : Same b f g) : Order b A n g

abbrev Row (b : Background) := Order b (variations b)
abbrev Low (b : Background) := Row b 14
abbrev Error (b : Background) := Order b (rigid b)

end
end QS.CoreZero.Elim
