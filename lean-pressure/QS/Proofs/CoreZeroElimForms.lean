module

public import QS.Proofs.CoreZeroElimNatural
public import QS.Proofs.CoreZeroElimLag
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Calculus.FDeriv.CompCLM

/-! Cartesian differentiation of the lower one-form. The angular test slot moves, while the other argument is constant in the differentiated mixed equation. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

abbrev Forms := E3 → Form

variable {b : Background} {S : Forms} {X Y : VF} {w : Weight}

def slot (S : Forms) (X : VF) : F := fun z x => S z x (X x)
def mix (b : Background) (S : Forms) : Forms :=
  fun z x => (fderiv ℝ (S z) x).flip (b.K x) - fderiv ℝ (S z) x (b.K x)
def rate (b : Background) (Ω : Form) : Form :=
  fun x => fderiv ℝ Ω x (b.K x) + (Ω x).comp (fderiv ℝ b.K x)

def FormsSm (b : Background) (S : Forms) : Prop :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ContDiffAt ℝ ∞ (S z) x

theorem FormsSm.mixed (s : FormsSm b S) : FormsSm b (mix b S) := by
  filter_upwards [s,smoothK b] with x hx kx z
  have d := (hx z).fderiv_right (m := ∞) (by simp)
  have e : ContDiffAt ℝ ∞ (fun y => (fderiv ℝ (S z) y).flip) x :=
    (ContinuousLinearMap.flipₗᵢ ℝ E3 E3 ℂ).toContinuousLinearEquiv.toContinuousLinearMap.contDiff.contDiffAt.comp x d
  exact (e.clm_apply kx).sub (d.clm_apply kx)

theorem Equivariant.rate_sm {Ω : Form} (p : Equivariant b Ω) :
    FormsSm b (fixed (rate b Ω)) := by
  filter_upwards [p.sm,smoothK b] with x hx kx z
  exact (((hx.fderiv_right (m := ∞) (by simp)).clm_apply kx).add
    (hx.clm_comp (kx.fderiv_right (m := ∞) (by simp))))

theorem d_slot {x u v : E3} {Ω : Form} (p : ContDiffAt ℝ ∞ Ω x) :
    fderiv ℝ (fun y => Ω y u) x v = fderiv ℝ Ω x v u := by
  rw [fderiv_clm_apply (p.differentiableAt (by simp)) (differentiableAt_const u)]
  simp

theorem FormsSm.bound_dir (p : FormsSm b S)
    (h : ∀ i, Bound b (act X (slot S (unit i))) w) :
    Bound b (fun z => D X (S z)) w := by
  apply Bound.linear
  intro i
  apply (h i).eq
  filter_upwards [p] with x hx z
  exact d_slot (hx z)

theorem bound_eval {M : E3 →L[ℝ] ℂ} {A : ℝ}
    (q : ‖M‖ ≤ A) {u} (hu : ‖u‖ ≤ 1) : ‖M u‖ ≤ A :=
  (M.le_opNorm _).trans ((mul_le_of_le_one_right (norm_nonneg _) hu).trans q)

/-- Exact lower-row content before taking absolute values. -/
structure Discard (b : Background) (S : Forms) : Prop where
  sm : FormsSm b S
  any : ∀ {X}, Sm b X → Low b (slot S X)
  flow : Discount b (slot S b.K)

namespace Discard

theorem slot_rate (h : Discard b S) (p : Sm b X) (q : Sm b Y) :
    Row b 15 (fun z x => fderiv ℝ (S z) x (X x) (Y x)) := by
  apply (((h.any q).dir (input _) p).sub ((h.any (q.dir p)).up (by decide))).eq
  filter_upwards [h.sm,q] with x hx qx z
  simp only [act,slot,Pi.sub_apply,D,fderiv_clm_apply ((hx z).differentiableAt (by simp))
    (qx.differentiableAt (by simp)),add_apply,ContinuousLinearMap.comp_apply,
    ContinuousLinearMap.flip_apply]
  ring

theorem mixed (h : Discard b S) (t : Transport b) (u : E3) :
    Lag b 14 (slot (mix b S) (fun _ => u)) := by
  have s := (smoothK b).dir (Sm.cnst u)
  have d := h.flow.2.2 (Sm.cnst u)
  apply ((d.sub (.row (h.any s))).sub (t (h.any (Sm.cnst u)))).eq
  filter_upwards [h.sm,smoothK b] with x hx kx z
  change fderiv ℝ (fun y => S z y (b.K y)) x u - S z x (fderiv ℝ b.K x u) -
    fderiv ℝ (fun y => S z y u) x (b.K x) = extD (S z) x u (b.K x)
  rw [d_slot (hx z),fderiv_clm_apply ((hx z).differentiableAt (by simp))
    (kx.differentiableAt (by simp))]
  simp only [add_apply,ContinuousLinearMap.comp_apply,ContinuousLinearMap.flip_apply,extD]
  ring

theorem mixed_bounds (h : Discard b S) (t : Transport b) (s : Sm b X) :
    Bound b (mix b S) (cost b 14) ∧
    Bound b (fun z => D X (mix b S z)) (cost b 15) :=
  ⟨Bound.linear (fun i => (h.mixed t (unit i 0)).bound),
    h.sm.mixed.bound_dir (fun i => ((h.mixed t (unit i 0)).dir s).bound)⟩

theorem bounds (h : Discard b S) (t : Transport b)
    (n : Sm b (normal b.B)) (l : Sm b (binormal b.B)) (w : Coeff) (e : w.S = S) :
    ∀ᶠ M : ℝ in atTop, ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, b.Remainder w z x M := by
  subst S
  have s : Bound b w.S (b.jets 14) := Bound.linear fun i => (h.any (Sm.unit i)).jets
  have d : Bound b (fun z => D (binormal b.B) (w.S z)) (b.jets 15) :=
    h.sm.bound_dir fun i => ((h.any (Sm.unit i)).dir (input _) l).jets
  have c := ((h.slot_rate n l).sub (h.slot_rate l n)).jets
  obtain ⟨k,m⟩ := h.mixed_bounds t l
  filter_upwards [s.large,d.large,c.large,h.flow.2.1.large,(h.flow.2.2 l).bound.large,
    k.large,m.large] with M s' d' c' a' b' k' m'
  filter_upwards [s',d',c',a',b',k',m',h.sm,h.sm.mixed] with x sx dx cx ax bx kx mx px qx z
  refine ⟨fun u hu => bound_eval (sx z) hu,?_,cx z,ax z,bx z,
    fun u hu => bound_eval (kx z) hu,?_⟩
  · intro u hu
    exact (congrArg norm (d_slot (u := u) (v := binormal b.B x) (px z))).trans_le
      (bound_eval (dx z) hu)
  intro u hu
  exact (congrArg norm (d_slot (u := u) (v := binormal b.B x) (qx z))).trans_le
    (bound_eval (mx z) hu)

end Discard

theorem Equivariant.bounds {Ω : Form} (p : Equivariant b Ω) (l : Sm b (binormal b.B)) :
    ∃ M : ℝ, 0 < M ∧ ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ∀ R : ℝ, 0 ≤ R →
    (∀ n : ℕ, n ≤ 13 → ‖iteratedFDeriv ℝ n (b.K - fit b.K z) x‖ ≤ R) →
    ∀ u : E3, ‖u‖ ≤ 1 →
      ‖lie b Ω u x‖ + ‖fderiv ℝ (lie b Ω u) x (binormal b.B x)‖ ≤ M * R := by
  have s : Bound b (fixed (rate b Ω)) (budget b) :=
    Bound.linear fun i => (p.rate (unit i 0)).errors (by decide)
  have d : Bound b (fixed (D (binormal b.B) (rate b Ω))) (budget b) :=
    p.rate_sm.bound_dir fun i => ((p.rate (unit i 0)).dir (inputR _) l).errors le_rfl
  obtain ⟨M,pos,a,c⟩ := ((eventually_gt_atTop (0:ℝ)).and (s.large.and d.large)).exists
  refine ⟨(M+M)*14,by positivity,?_⟩
  filter_upwards [a,c,p.rate_sm] with x ax cx sx z R _ h u hu
  have i := (congrArg norm (d_slot (u := u) (v := binormal b.B x) (sx z))).trans_le
    (bound_eval (cx z) hu)
  refine (add_le_add (bound_eval (ax z) hu) i).trans ?_
  rw [← add_mul,mul_assoc]
  exact mul_le_mul_of_nonneg_left (budget_le h) (by positivity)

end
end QS.CoreZero.Elim
