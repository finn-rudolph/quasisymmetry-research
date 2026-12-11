module

public import QS.Proofs.HierarchyPackedArithmetic
import QS.Lib.CertDeriv
import QS.Lib.CertChart
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Order.Interval.Finset.Nat

/-! Chain rule for a packed numerator along the axis. Only letters below
the checked width enter a numerator. Each partial derivative drops one digit
before multiplication by the corresponding level-two rate. -/

@[expose] public section
namespace QS.Hierarchy.Packed
open Cert DirectionalJets
noncomputable section

def partialNum (p : P) (j : ℕ) : P := ⟨derivP (256^j) 0 (256^j) p.num,p.den⟩

private theorem partial_cons (v : ℕ → ℂ) (t : ℤ × ℕ) (p : CPoly) (j : ℕ) :
    eval v (derivP (256^j) 0 (256^j) (t::p)) =
    (t.1 : ℂ) * digit t.2 j * mono v (dropVar t.2 j) + eval v (derivP (256^j) 0 (256^j) p) := by
  simp only [eval_derivP,List.map_cons,List.sum_cons,Nat.cast_zero,sub_zero]
  change _ * (digit t.2 j : ℂ) * _ + _ = _
  by_cases h : digit t.2 j = 0 <;> simp [dropVar,h]

private theorem mono_derivative {x : AxisLetters} {s : ℝ} {v : ℕ → ℂ}
    (hx : ∀ i, HasDerivAt (fun t => x t i) (v i) s) {N m : ℕ} (hm : m < 256^N) :
    HasDerivAt (fun t => mono (x t) m)
      (∑ j ∈ Finset.range N, (digit m j : ℂ) * mono (x s) (dropVar m j) * v j) s := by
  let U := Finset.range N
  have md (j : ℕ) (hj : j ∈ U) (h : digit m j ≠ 0) :
      mono (x s) (m - 256^j) =
      (∏ i ∈ U.erase j, x s i ^ digit m i) * x s j ^ (digit m j - 1) := by
    rw [mono_eq_prod_of_lt (x s) (Nat.lt_of_le_of_lt (Nat.sub_le ..) hm)]
    change (∏ i ∈ U, x s i ^ digit (m-256^j) i) = _
    rw [← Finset.prod_erase_mul U _ hj,digit_sub_unit h j,if_pos rfl]
    congr 1
    apply Finset.prod_congr rfl
    intro i hi
    rw [digit_sub_unit h,if_neg (Finset.ne_of_mem_erase hi)]
  have eq : (∑ j ∈ U, (∏ i ∈ U.erase j, x s i ^ digit m i) •
      ((digit m j : ℂ) * x s j ^ (digit m j-1) * v j)) =
    ∑ j ∈ U, (digit m j : ℂ) * mono (x s) (dropVar m j) * v j := by
    apply Finset.sum_congr rfl
    intro j hj
    by_cases h : digit m j = 0
    · simp [h]
    · simp [dropVar,h,md j hj h,smul_eq_mul]
      ring
  simp_rw [mono_eq_prod_of_lt _ hm]
  rw [← eq]
  exact HasDerivAt.fun_finsetProd (fun i _ => (hx i).fun_pow _)

private theorem eval_derivative {x : AxisLetters} {s : ℝ} {v : ℕ → ℂ}
    (hx : ∀ i, HasDerivAt (fun t => x t i) (v i) s) (p : CPoly) {N : ℕ}
    (h : ∀ t ∈ p, t.2 < 256^N) :
    HasDerivAt (fun t => eval (x t) p)
      (∑ j ∈ Finset.range N, eval (x s) (derivP (256^j) 0 (256^j) p) * v j) s := by
  induction p with
  | nil => simpa [derivP] using hasDerivAt_const s (0 : ℂ)
  | cons a p ih =>
    have hd := ((mono_derivative hx (h a List.mem_cons_self)).const_mul (a.1 : ℂ)).add
      (ih (fun t ht => h t (List.mem_cons_of_mem _ ht)))
    simp only [eval_cons,partial_cons,add_mul,Finset.sum_add_distrib]
    simp only [Finset.mul_sum] at hd
    convert hd using 2
    ring

def width : ℕ := 34

def contribution (p : P) (j : ℕ) : Option P :=
  let q := partialNum p j
  if q.num.isEmpty then some .zero else do
    multiply q (← axis (Quadratic.rate j))

def derivative (p : P) : Option P :=
  if p.num.all (fun t => t.2 < 256^width) then sum (contribution p) (List.range width) else none

theorem mod_derivative {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ} {n : ℕ}
    (d : A.Satisfies x I n) {s : ℝ} (hs : s ∈ I) {p q : P} (hp : 0 < p.den)
    (h : derivative p = some q) :
    0 < q.den ∧ HasDerivAt (fun t => p.qeval (x t)) (q.qeval (x s)) s := by
  let u := Laurent.unitsAt d hs
  let v := fun i => (Quadratic.rate i).value (x s)
  have hd (i : ℕ) : HasDerivAt (fun t => x t i) (v i) s := d.axis.rate s hs (.atom i)
  unfold derivative at h
  split at h <;> try contradiction
  rename_i bound
  have ok (j : ℕ) (r : P) (hr : contribution p j = some r) :
      Models (x s) r ((partialNum p j).qeval (x s) * v j) := by
    unfold contribution at hr
    dsimp only at hr
    split at hr
    · rename_i he
      cases Option.some.inj hr
      exact ⟨Nat.zero_lt_one,by simp [Place.qeval_empty _ (List.isEmpty_iff.mp he)]⟩
    · obtain ⟨a,ha,hr⟩ := Option.bind_eq_some_iff.mp hr
      exact mod_mul u (p := partialNum p j) ⟨hp,rfl⟩ (mod_axis u _ ha) hr
  obtain ⟨hq,he⟩ := mod_sum ok _ h
  refine ⟨hq,?_⟩
  rw [he,← List.sum_toFinset _ List.nodup_range,List.toFinset_range]
  have e := (eval_derivative hd p.num (fun t ht => of_decide_eq_true (List.all_eq_true.mp bound t ht))).const_mul
    (algebraMap ℚ ℂ (1 / (p.den : ℚ)))
  simp only [Place.Poly.qeval,partialNum,Finset.mul_sum] at e ⊢
  simpa only [mul_assoc] using e

end
end QS.Hierarchy.Packed
