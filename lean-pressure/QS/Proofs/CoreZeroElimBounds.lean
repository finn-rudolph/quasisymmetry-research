module

public import QS.Proofs.CoreZeroElimOrder
public import QS.Proofs.CoreZeroCoords
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Compact uniform estimates for both types of rows. An error in K through order thirteen is measured by a sum of operator norms. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

abbrev Weight := E3 → RF

variable {b : Background} {A : Pair} {a : C} {n : ℕ} {X : VF}
variable {E : Type} [NormedAddCommGroup E] {f g : E3 → E3 → E} {w v : Weight}

def Bound (b : Background) (f : E3 → E3 → E) (w : Weight) : Prop :=
  ∃ M : ℝ, 0 < M ∧ ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ‖f z x‖ ≤ M * w z x

theorem Bound.large (h : Bound b f w) :
    ∀ᶠ M : ℝ in atTop, ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ‖f z x‖ ≤ M * w z x := by
  obtain ⟨A,p,q⟩ := h
  filter_upwards [eventually_ge_atTop A] with M le
  filter_upwards [q] with x hx z
  have hw := nonneg_of_mul_nonneg_right ((norm_nonneg _).trans (hx z)) p
  exact (hx z).trans (mul_le_mul_of_nonneg_right le hw)

theorem Bound.zero (e : ∀ z x, 0 ≤ w z x) : Bound b (0 : E3 → E3 → E) w :=
  ⟨1,one_pos,Eventually.of_forall fun x z => by simpa using e z x⟩

theorem Bound.eq (h : Bound b f w) (e : Same b f g) : Bound b g w := by
  obtain ⟨M,p,q⟩ := h
  refine ⟨M,p,?_⟩
  filter_upwards [q,e] with x hx ex z
  rw [← ex z]
  exact hx z

theorem Bound.sub (h : Bound b f w) (k : Bound b g w) : Bound b (f-g) w := by
  obtain ⟨M,p,q⟩ := h
  obtain ⟨N,r,t⟩ := k
  refine ⟨M+N,by positivity,?_⟩
  filter_upwards [q,t] with x hx tx z
  rw [add_mul]
  exact (norm_sub_le _ _).trans (add_le_add (hx z) (tx z))

theorem Bound.add (h : Bound b f w) (k : Bound b g w) : Bound b (f+g) w := by
  obtain ⟨M,p,q⟩ := h
  obtain ⟨N,r,t⟩ := k
  refine ⟨M+N,by positivity,?_⟩
  filter_upwards [q,t] with x hx tx z
  rw [add_mul]
  exact (norm_add_le _ _).trans (add_le_add (hx z) (tx z))

theorem Bound.weaken (h : Bound b f w) (e : ∀ z x, w z x ≤ v z x) : Bound b f v := by
  obtain ⟨M,p,q⟩ := h
  refine ⟨M,p,?_⟩
  filter_upwards [q] with x hx z
  exact (hx z).trans (mul_le_mul_of_nonneg_left (e z x) p.le)

theorem Bound.mul {u : F} (h : Bound b u w) (s : Sm b a) : Bound b (fixed a*u) w := by
  obtain ⟨M,p,q⟩ := h
  obtain ⟨N,r,t⟩ := ((eventually_gt_atTop (0:ℝ)).and s.bound).exists
  refine ⟨N*M,by positivity,?_⟩
  filter_upwards [q,t] with x hx tx z
  rw [mul_assoc,Pi.mul_apply,Pi.mul_apply,norm_mul]
  exact mul_le_mul tx (hx z) (norm_nonneg _) r.le

variable {u : F}

theorem Order.bound (h : Order b A n u) (nn : ∀ z x, 0 ≤ w z x)
    (cost : ∀ l k, List.length l ≤ n → Bound b (atom A l k) w) : Bound b u w := by
  induction h with
  | zero => exact .zero nn
  | jet l k p => exact cost l k p
  | sub _ _ i j => exact i.sub j
  | mul _ s i => exact i.mul s
  | eq _ e i => exact i.eq e

theorem jet_pos (b : Background) (n : ℕ) (z x : E3) : 0 ≤ b.jets n z x := jetNorm_nonneg _

theorem Order.jets (h : Row b n u) : Bound b u (b.jets n) := by
  apply h.bound (jet_pos b n)
  intro l k p
  refine ⟨1,one_pos,Eventually.of_forall fun x z => ?_⟩
  rw [one_mul,atom,liftR,Complex.norm_real,Real.norm_eq_abs]
  exact abs_pds_le_jetNorm l p k _

def budget (b : Background) (z x : E3) :=
  ∑ n ∈ Finset.range 14, ‖iteratedFDeriv ℝ n (b.K - fit b.K z) x‖

theorem budget_le {z x : E3} {R : ℝ}
    (h : ∀ n : ℕ, n ≤ 13 → ‖iteratedFDeriv ℝ n (b.K - fit b.K z) x‖ ≤ R) :
    budget b z x ≤ 14*R := by
  refine (Finset.sum_le_sum (s := Finset.range 14) (g := fun _ => R)
    (fun i hi => h i (by have := Finset.mem_range.mp hi; omega))).trans_eq ?_
  simp

theorem coord_cost {V : Set E3} {Y : VF} (o : IsOpen V) (s : ContDiffOn ℝ ∞ Y V)
    {x} (hx : x ∈ V) (i : Fin 3) (l : List (Fin 3)) :
    |pds l (comp Y i) x| ≤ ‖iteratedFDeriv ℝ l.length Y x‖ := by
  have e := partial_iterated o s l.get i hx
  rw [List.ofFn_get] at e
  rw [e,← Real.norm_eq_abs]
  apply (PiLp.norm_apply_le _ i).trans
  simpa using (iteratedFDeriv ℝ l.length Y x).le_opNorm
    (fun k => EuclideanSpace.single (l.get k) 1)

theorem Order.errors (h : Error b n u) (p : n ≤ 13) : Bound b u (budget b) := by
  apply h.bound (fun _ _ => Finset.sum_nonneg fun _ _ => norm_nonneg _)
  intro l k q
  refine ⟨1,one_pos,?_⟩
  have t : ∀ᶠ x in 𝓝ˢ b.Γ, x ∈ b.U := b.fill.equilibrium.isOpen.mem_nhdsSet.mpr b.fill.axis.1
  filter_upwards [t] with x hx z
  have s : ContDiffOn ℝ ∞ (b.K - fit b.K z) b.U :=
    b.core.extended.action.generator_smooth.sub (contDiff_rot _ _).contDiffOn
  rw [one_mul,atom,liftR,Complex.norm_real,Real.norm_eq_abs]
  apply le_trans _ (Finset.single_le_sum (f := fun j => ‖iteratedFDeriv ℝ j (b.K-fit b.K z) x‖)
    (fun _ _ => norm_nonneg _) (Finset.mem_range.mpr (show l.length < 14 by omega)))
  cases k with
  | inl i | inr i => exact coord_cost b.fill.equilibrium.isOpen s hx i l

variable [NormedSpace ℝ E]

theorem Bound.linear {G : E3 → E3 → E3 →L[ℝ] E}
    (h : ∀ i : Fin 3, Bound b (fun z x => G z x (unit i x)) w) : Bound b G w := by
  obtain ⟨M,p,q⟩ := ((eventually_gt_atTop (0:ℝ)).and
    (eventually_all.mpr fun i => (h i).large)).exists
  refine ⟨3*M,by positivity,?_⟩
  filter_upwards [eventually_all.mpr q] with x hx z
  rw [mul_assoc]
  exact norm_linear_le ((norm_nonneg _).trans (hx 0 z)) fun i => hx i z

end
end QS.CoreZero.Elim
