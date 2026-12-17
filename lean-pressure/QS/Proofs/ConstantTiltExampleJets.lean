module

public import QS.Proofs.ConstantTiltExampleSpecialize
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Connect the specialized polynomials to the arclength derivatives
of the frozen pressure recursion. -/

@[expose] public section

namespace QS.ConstantTiltExample

open Cert QuarticExample Scaled ParticularAlg.Rows PressureRowModel Filter Topology

noncomputable section

def speed (n t p : ℝ) : ℝ := p^2 / 2 + (3*t^2 / 8 + n^2 / 2)

def slope (n t k p : ℝ) : ℝ := (1/2 + n * t⁻¹ * (k⁻¹)^2) * p

def profiles (w : ℕ → ℝ) : PressureProfiles where
  b i j := match i, j with
    | 2, 0 => (3 - 2*w 8 - w 9 - 3*w 10) / 6
    | 0, 2 => (-w 8 - 2*w 9 - 3*w 10) / 6
    | 3, 0 => w 12
    | 1, 2 => w 11
    | _, _ => 0
  g := 1
  n := w 1
  I₂ := w 0
  I₄ := w 13
  I₆ := 0
  j₂ := w 14
  j₄ := 0
  pp := w 10
  pp2 := 0
  pp4 := 0

def nonePresent : TransportPairs := ⟨fun _ _ _ => 0, fun _ _ _ => 0⟩

variable {w : ℕ → ℝ} {d : PressureData} {J : Set ℝ} {l n t : ℝ} {f : ℝ → ℝ}

private theorem next_deriv {m : ℕ} {u : ℝ → ℝ} {a : ℝ}
    (ho : IsOpen J) (hl : l ∈ J) (he : ∀ r ∈ J, deriv^[m] f r = u r)
    (hu : HasDerivAt u a l) : deriv^[m+1] f l = a := by
  have h : deriv^[m] f =ᶠ[𝓝 l] u := eventuallyEq_of_mem (ho.mem_nhds hl) he
  rw [Function.iterate_succ_apply', h.deriv_eq, hu.deriv]

private theorem constant_jets (ho : IsOpen J) (ht : ∀ l ∈ J, f l = t) (m : ℕ) :
    ∀ l ∈ J, deriv^[m+1] f l = 0 := by
  induction m with
  | zero => exact fun _ hl => next_deriv (m := 0) ho hl ht (hasDerivAt_const _ t)
  | succ m ih => exact fun _ hl => next_deriv ho hl ih (hasDerivAt_const _ 0)

private theorem jets (ho : IsOpen J) (hf : ∀ r ∈ J, HasDerivAt f (speed n t (f r)) r)
    (hl : l ∈ J) :
    let p := f l
    let a := speed n t p
    deriv^[1] f l = a ∧ deriv^[2] f l = p*a ∧ deriv^[3] f l = (a+p^2)*a ∧
    deriv^[4] f l = (4*a+p^2)*(p*a) ∧ deriv^[5] f l = ((4*a+11*p^2)*a+p^4)*a := by
  let a := fun r => speed n t (f r)
  have ha (r) (hr : r ∈ J) : HasDerivAt a (f r * a r) r := by
    have h := (((hf r hr).pow 2).div_const 2).add_const (3*t^2/8+n^2/2)
    convert h using 1 <;> try rfl
    dsimp [a]
    ring
  have h1 (r) (hr : r ∈ J) : deriv^[1] f r = a r := (hf r hr).deriv
  have h2 (r) (hr : r ∈ J) : deriv^[2] f r = f r * a r :=
    next_deriv ho hr h1 (ha r hr)
  have h3 (r) (hr : r ∈ J) : deriv^[3] f r = (a r + f r ^ 2) * a r := by
    apply next_deriv ho hr h2
    convert (hf r hr).mul (ha r hr) using 1
    dsimp [a]
    ring
  have h4 (r) (hr : r ∈ J) : deriv^[4] f r = (4*a r + f r ^ 2) * (f r * a r) := by
    apply next_deriv ho hr h3
    convert ((ha r hr).add ((hf r hr).pow 2)).mul (ha r hr) using 1
    dsimp [a]
    ring
  refine ⟨h1 l hl, h2 l hl, h3 l hl, h4 l hl, ?_⟩
  apply next_deriv ho hl h4
  convert (((ha l hl).const_mul 4).add ((hf l hl).pow 2)).mul ((hf l hl).mul (ha l hl)) using 1
  dsimp [a]
  ring

private theorem W_ok (w : ℕ → ℝ) (k p : ℝ) :
    W.Represents (args w k p) (speed (w 1) (w 2) p) := by
  let x := args w k p
  convert add_ok (mul_ok (rat_ok x 1 2 (by decide)) (sq_ok (X_ok x 7)))
    (add_ok (mul_ok (rat_ok x 3 8 (by decide)) (sq_ok (X_ok x 2)))
      (mul_ok (rat_ok x 1 2 (by decide)) (sq_ok (X_ok x 1)))) using 1 <;> try rfl
  simp [x, args, speed]
  ring

private theorem slope_ok (w : ℕ → ℝ) (k p : ℝ) :
    tilt.Represents (args w k p) (slope (w 1) (w 2) k p) := by
  let x := args w k p
  convert mul_ok (add_ok (rat_ok x 1 2 (by decide))
    (mul_ok (mul_ok (X_ok x 1) (X_ok x 4)) (sq_ok (X_ok x 6)))) (X_ok x 7)
    using 1 <;> try rfl
  simp [x, args, slope]

private theorem b20_ok (w : ℕ → ℝ) (k p : ℝ) :
    b20.Represents (args w k p) ((profiles w).b 2 0) := by
  let x := args w k p
  convert mul_ok (rat_ok x 1 6 (by decide))
    (add_ok (add_ok (C_ok x 3) (mul_ok (C_ok x (-2)) (X_ok x 8)))
      (add_ok (neg_ok (X_ok x 9)) (mul_ok (C_ok x (-3)) (X_ok x 10)))) using 1 <;> try rfl
  simp [x, args, profiles]
  ring

private theorem b02_ok (w : ℕ → ℝ) (k p : ℝ) :
    b02.Represents (args w k p) ((profiles w).b 0 2) := by
  let x := args w k p
  convert mul_ok (rat_ok x 1 6 (by decide))
    (add_ok (add_ok (neg_ok (X_ok x 8)) (mul_ok (C_ok x (-2)) (X_ok x 9)))
      (mul_ok (C_ok x (-3)) (X_ok x 10))) using 1 <;> try rfl
  simp [x, args, profiles]
  ring

private theorem inputs (ho : IsOpen J) (hr : d.profiles = profiles w)
    (hm : d.modes = nonePresent) (ht : ∀ r ∈ J, d.Yc r = w 2)
    (hp : ∀ r ∈ J, HasDerivAt d.pD (speed (w 1) (w 2) (d.pD r)) r)
    (hx : d.x l = slope (w 1) (w 2) (d.k l) (d.pD l)) (hl : l ∈ J) :
    Inputs w (d.k l) (d.pD l) (fun i => vars (auxData d) i l) := by
  let x := args w (d.k l) (d.pD l)
  have hw := W_ok w (d.k l) (d.pD l)
  have h2 := mul_ok (X_ok x 7) hw
  have hs := sq_ok (X_ok x 7)
  have ha : (C 4).Represents x 4 := by simpa using C_ok x 4
  have hb : (C 11).Represents x 11 := by simpa using C_ok x 11
  obtain ⟨e1,e2,e3,e4,e5⟩ := jets ho hp hl
  intro i
  unfold jet
  split
  · exact X_ok x 5
  · exact X_ok x 6
  · change (X 1).Represents x d.profiles.n
    rw [hr]; exact X_ok x 1
  · change (X 3).Represents x d.profiles.n⁻¹
    rw [hr]; exact X_ok x 3
  · change tilt.Represents x (d.x l)
    rw [hx]; exact slope_ok _ _ _
  · exact X_ok x 7
  · change W.Represents x (deriv^[1] d.pD l)
    rw [e1]; exact hw
  · change P2.Represents x (deriv^[2] d.pD l)
    rw [e2]; exact h2
  · change P3.Represents x (deriv^[3] d.pD l)
    rw [e3]; exact mul_ok (add_ok hw hs) hw
  · change P4.Represents x (deriv^[4] d.pD l)
    rw [e4]; exact mul_ok (add_ok (mul_ok ha hw) hs) h2
  · change P5.Represents x (deriv^[5] d.pD l)
    rw [e5, show d.pD l ^ 4 = (d.pD l ^ 2)^2 by ring]
    exact mul_ok (add_ok (mul_ok (add_ok (mul_ok ha hw) (mul_ok hb hs)) hw) (sq_ok hs)) hw
  · change (X 2).Represents x (d.Yc l)
    rw [ht l hl]; exact X_ok x 2
  · change zero.Represents x (deriv^[1] d.Yc l)
    rw [constant_jets ho ht 0 l hl]; exact zero_ok x
  · change zero.Represents x (deriv^[2] d.Yc l)
    rw [constant_jets ho ht 1 l hl]; exact zero_ok x
  · change zero.Represents x (deriv^[3] d.Yc l)
    rw [constant_jets ho ht 2 l hl]; exact zero_ok x
  · change zero.Represents x (deriv^[4] d.Yc l)
    rw [constant_jets ho ht 3 l hl]; exact zero_ok x
  · change zero.Represents x (deriv^[5] d.Yc l)
    rw [constant_jets ho ht 4 l hl]; exact zero_ok x
  all_goals (simp only [vars, auxData, hr, hm]; try exact bad_ok)
  · exact zero_ok x
  · exact zero_ok x
  · exact zero_ok x
  · exact zero_ok x
  · exact zero_ok x
  · exact zero_ok x
  · exact zero_ok x
  · exact b20_ok w _ _
  · exact b02_ok w _ _
  · exact X_ok x 12
  · exact X_ok x 11
  · exact X_ok x 14
  · exact X_ok x 0
  · exact X_ok x 13
  · exact X_ok x 10

/-- A single choice of real physical profiles works for any regular
realization of the ansatz. In particular P₄ is proved from the original
recursion without assuming the higher rows or the conic classification. -/
theorem profiles_exist (hc : checked) :
    ∃ (r : PressureProfiles) (t : ℝ), r.n ≠ 0 ∧ t ≠ 0 ∧ 0 < g r.n t ∧
    ∀ (d : PressureData) (J : Set ℝ), d.profiles = r → d.modes = nonePresent →
      d.RegularOn J → d.RiccatiOn J → (∀ l ∈ J, d.Yc l = t) →
      (∀ l ∈ J, HasDerivAt d.pD (speed r.n t (d.pD l)) l) →
      (∀ l ∈ J, d.pD l ^ 2 = g r.n t * d.k l ^ 2 - t^2) →
      (∀ l ∈ J, d.x l = slope r.n t (d.k l) (d.pD l)) → Pressure.P4 d J := by
  obtain ⟨w, hn, ht, hg, hz⟩ := parameters hc
  refine ⟨profiles w, w 2, hn, ht, hg, ?_⟩
  intro d J hr hm h hR hY hp hk hx
  refine ⟨hR, ?_⟩
  intro l hl
  have hi := inputs h.isOpen hr hm hY hp (hx l hl) hl
  obtain ⟨h2, he, h3⟩ := hz (d.k l) (d.pD l) (k_ne h hl) (hk l hl) _ hi
  rw [fullC, eval_addP] at he
  rw [eval_addP] at h3
  have hD := ratesOn_of_riccatiOn h hR
  change inputValue (auxData d) RowLift.jet_Q2_0 l = 0 at h2
  change inputValue (auxData d) RowLift.jet_C32_0 l + inputValue (auxData d) correction l = 0 at he
  change inputValue (auxData d) RowLift.jet_Q3_0 l + inputValue (auxData d) qCorr l = 0 at h3
  rw [q_identity h hD hl] at h2
  rw [c_identity h hD hl] at he
  rw [q3_identity h hD hl] at h3
  exact ⟨by linarith only [h2], by linarith only [he], by linarith only [h3]⟩

end
end QS.ConstantTiltExample
