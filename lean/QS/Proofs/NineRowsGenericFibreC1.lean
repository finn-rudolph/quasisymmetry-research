module

public import QS.Proofs.NineRowsGenericFibreField
public import QS.Defs.TStarGradings
public import QS.Defs.CertChart
import QS.Lib.CertChart
import QS.Lib.CertBranchSubstitution
import QS.Proofs.CertDerivSound
import Mathlib.Tactic.LinearCombination

/-! Read the field and row checks on the δ = 1 slice in the actual chart.
At derivative order r the denominator of a row includes r+1 copies of the
bias monomial. Its derivative supplies precisely the bias term in checkDeriv. -/

public section
namespace QS.NineRowsGenericFibreProof

open TStar Cert Cert.Data.NZeroC1

noncomputable section

private theorem remove_digit {A : Type*} [CommRing A] (x : ℕ → A) (j : ℕ) (hx : x j = 1)
    (ps : List CPoly) :
    sumEval x (ps.map fun p => p.map fun t =>
      (t.1, Nat.sub t.2 (Nat.mul (digit t.2 j) (Nat.pow 256 j)))) = sumEval x ps := by
  have hp (p : CPoly) : eval x (p.map fun t => (t.1, Nat.sub t.2 (Nat.mul (digit t.2 j) (Nat.pow 256 j)))) = eval x p := by
    induction p with
    | nil => rfl
    | cons t p ih =>
      have he := Branch.mono_remove x (m := t.2) (le_refl (digit t.2 j))
      simp only [hx, one_pow, mul_one] at he
      simp only [List.map_cons, eval_cons, ih]
      exact congrArg (fun a => (t.1 : A) * a + eval x p) he.symm
  induction ps with
  | nil => rfl
  | cons p ps ih => rw [List.map_cons, sumEval_cons, sumEval_cons, ih, hp]

/-- Specializing a decoded letter to one preserves evaluation on that slice. -/
theorem chart_table_at_one (k : Constants ℂ) (hd : k.dl = 1) {s : ℕ} {c : ℤ}
    {T : TermTable} {p : CPoly} (h : checkTableAtOne x91Alph s c T 7 p = true) :
    eval (chartVal k) p = (c : ChartRing) * mono (chartVal k) s * T.numerator (chartSymbols k) := by
  unfold checkTableAtOne at h
  cases ht : tableTerms x91Alph s c T.chunks with
  | none => simp [ht] at h
  | some ps =>
    rw [ht] at h
    have h0 := congrArg (eval (chartVal k)) (isNil_eq_true h)
    have hx : chartVal k 7 = 1 := by simp [chartVal, hd]
    rw [eval_addP, eval_negP, eval_sumAll, eval_nil, remove_digit _ _ hx,
      tableTerms_spec _ _ _ (chart_pos k) (chart_neg k) _ _ _ ps ht] at h0
    exact (eq_of_sub_eq_zero (by simpa only [sub_eq_add_neg, TermTable.numerator] using h0)).symm

/-- The scaled frozen derivation required by C1's common denominator. -/
@[expose] def c1Deriv (k : Constants ℂ) : Derivation ℤ ChartRing ChartRing :=
  (fieldDen : ChartRing) • (D k).restrictScalars ℤ

private def coord7 (j : Fin 7) := ![Coord.t, .c, .d, .a, .u, .v, .eta] j

private theorem c1_component (k : Constants ℂ) (hd : k.dl = 1) (j : Fin 7) {p : CPoly}
    (hp : components[j.val]? = some (j.val,p)) :
    eval (chartVal k) p = mono (chartVal k) (dropVar bias j.val) * c1Deriv k (chartVal k j.val) := by
  obtain ⟨n, hn, _, htable⟩ := fieldComponentsAtOne j
  rw [hp, Option.map_some, Option.some.injEq] at htable
  have e := chart_table_at_one k hd htable
  have hj : chartVal k j.val = coord (coord7 j) := by simp [chartVal, j.isLt, coord7]
  change (n : ℚ) = fieldDen * (fieldTable (coord7 j)).scale at hn
  have hn' : (n : ChartRing) = (fieldDen : ChartRing) * algebraMap ℚ ChartRing (fieldTable (coord7 j)).scale := by
    simpa only [map_intCast, map_mul] using congrArg (algebraMap ℚ ChartRing) hn
  change _ = _ * ((fieldDen : ChartRing) * D k (chartVal k j.val))
  rw [e, hn', hj, Cert.D_coord]
  ac_rfl

private theorem c1_components (k : Constants ℂ) (hd : k.dl = 1) :
    ∀ c ∈ components, eval (chartVal k) c.2 =
      mono (chartVal k) (dropVar bias c.1) * c1Deriv k (chartVal k c.1) := by
  intro c hc
  simp only [components, List.mem_cons, List.not_mem_nil, or_false] at hc
  rcases hc with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact c1_component k hd 0 rfl
  · exact c1_component k hd 1 rfl
  · exact c1_component k hd 2 rfl
  · exact c1_component k hd 3 rfl
  · exact c1_component k hd 4 rfl
  · exact c1_component k hd 5 rfl
  · exact c1_component k hd 6 rfl

private theorem c1_other (k : Constants ℂ) (j : ℕ) (hj : j ∉ components.map Prod.fst) :
    c1Deriv k (chartVal k j) = 0 := by
  have h7 : ¬ j < 7 := by
    simp [components] at hj
    omega
  simp only [c1Deriv, smul_apply, smul_eq_mul, Derivation.restrictScalars_apply, chartVal, h7,
    dite_false]
  split <;> simp [(D k).map_algebraMap]

@[expose] def representsRow (k : Constants ℂ) (p : CPoly) (d : ℤ) (n : ℕ) (z : ChartRing) : Prop :=
  eval (chartVal k) p = d * mono (chartVal k) bias ^ n * z

theorem represents_seed (k : Constants ℂ) (hd : k.dl = 1) (j : Fin 4)
    {p : CPoly} {d : ℤ}
    (hs : (d : ℚ) * (rowTable j).scale = 1)
    (hc : checkTableAtOne x91Alph bias 1 (rowTable j) 7 p = true) :
    representsRow k p d 1 (row k j) := by
  have h := chart_table_at_one k hd hc
  have hs' := congrArg (algebraMap ℚ ChartRing) hs
  simp only [map_mul, map_intCast, map_one] at hs'
  unfold representsRow row
  rw [proj_specialize, h, pow_one, Int.cast_one, one_mul, mul_mul_mul_comm, hs', one_mul]

private theorem eval_scale {A : Type*} [CommRing A] (x : ℕ → A) (c : ℤ) (p : CPoly) :
    eval x (shiftP c 0 p) = c * eval x p := by
  rw [eval_shiftP, mono_zero, mul_one]
  intro t _ i
  simpa only [digit_zero_left, zero_add] using digit_lt t.2 i

private theorem orAll_scale (c : ℤ) (p : CPoly) : orAll (shiftP c 0 p) = orAll p := by
  induction p with
  | nil => rfl
  | cons t p ih => change Nat.lor (0+t.2) (orAll (shiftP c 0 p)) = Nat.lor t.2 (orAll p); rw [zero_add, ih]

/-- One accepted charged derivative step, including the correction for the
previous depth and the charge polynomial. Integer denominators are explicit. -/
theorem represents_next (k : Constants ℂ) (hd : k.dl = 1) (n : ℕ) (p p' log : CPoly)
    (d d' : ℤ) (dn : d ≠ 0) (z L : ChartRing) (hp : representsRow k p d n z)
    (hl : eval (chartVal k) log = fieldDen * mono (chartVal k) bias * L)
    (hnc : noCarry (orAll log) (orAll p) = true)
    (hc : checkDeriv bias n components (shiftP d' 0 p)
      (addP (shiftP (d*fieldDen) 0 p') (negP (mulP (shiftP d' 0 log) p))) = true) :
    representsRow k p' d' (n+1) (D k z + L*z) := by
  let x := chartVal k
  let β := mono x bias
  have E := CertDerivSound.proof _ _ _ _ _ hc ChartRing x (c1Deriv k) (c1_components k hd) (c1_other k)
  rw [eval_addP, eval_negP, eval_mulP _ _ _ (by rwa [orAll_scale]), eval_scale, eval_scale, eval_scale] at E
  change eval x p = (d : ChartRing) * β^n * z at hp
  change eval x log = (fieldDen : ChartRing) * β * L at hl
  change (↑(d*fieldDen) : ChartRing)*eval x p' + -((d':ChartRing)*eval x log * eval x p) =
    β*((fieldDen : ChartRing)*D k ((d':ChartRing)*eval x p)) -
    n*((d':ChartRing)*eval x p)*((fieldDen : ChartRing)*D k β) at E
  rw [hp, hl] at E
  simp only [Int.cast_mul, Derivation.leibniz, Derivation.leibniz_pow, Derivation.map_intCast,
    nsmul_eq_mul, smul_eq_mul, mul_zero, add_zero] at E
  have hn (β : ChartRing) : (n : ChartRing)*β*(β^(n-1)) = n*β^n := by
    cases n <;> simp [pow_succ] <;> ring
  have hu : IsUnit ((d*fieldDen : ℤ) : ChartRing) := by
    have hq : IsUnit ((d*fieldDen : ℤ) : ℚ) := isUnit_iff_ne_zero.mpr
      (Int.cast_ne_zero.mpr (mul_ne_zero dn (by decide)))
    simpa only [map_intCast] using hq.map (algebraMap ℚ ChartRing)
  apply hu.mul_left_cancel
  change ((d*fieldDen : ℤ) : ChartRing) * eval x p' = _ * ((d':ChartRing)*β^(n+1)*(D k z+L*z))
  rw [Int.cast_mul, pow_succ]
  linear_combination E + (fieldDen : ChartRing)*d'*d*z*(D k β)*(hn β)

end
end QS.NineRowsGenericFibreProof
