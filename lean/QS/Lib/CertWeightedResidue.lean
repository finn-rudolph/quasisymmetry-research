module

public import QS.Lib.CertPlaceResidue
public import QS.Defs.CertWeighted
import QS.Lib.CertBranchEval
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Place

variable {F : Type} [Field F] [CharZero F]

private theorem mono_first (y : ℕ → F) (m : ℕ) :
    mono y m = mono (fun j => y (j+1)) (m/256) * y 0 ^ (m%256) := by
  rw [mono_eq_prod y (Nat.le_succ m), Finset.prod_range_succ', digit_zero,
    mono_eq_prod (fun j => y (j+1)) (Nat.div_le_self m 256)]
  simp only [digit_succ]

private theorem weighted_mono (z : F) (hz : z ≠ 0) (w : List ℤ) (y : ℕ → F) (m : ℕ) :
    mono (fun j => z ^ w[j]?.getD 0 * y j) m = z ^ Branch.weight w m * mono y m := by
  induction w generalizing y m with
  | nil => simp [Branch.weight]
  | cons v w ih =>
    rw [mono_first (fun j => _), mono_first y]
    simp only [List.getElem?_cons_succ, List.getElem?_cons_zero, Option.getD_some]
    rw [ih]
    change _ * (z^v * y 0) ^ (m % 256) = z ^ (v * (m%256 : ℕ) + Branch.weight w (m/256)) * _
    rw [zpow_add₀ hz, zpow_mul, zpow_natCast, mul_pow]; ring

variable [Algebra ℂ F] (ν : AddValuation F (WithTop ℤ)) (hp : TStar.IsPlace ν)

include hp in
private theorem num_residue {z : F} (hz : ν z = 1) (ws : List ℤ) (d : ℤ) (y b : ℕ → F)
    (hl : ∀ j : ℕ, Represents ν (z ^ ws[j]?.getD 0 * y j) (b j))
    (ts : CPoly) (ht : ∀ t ∈ ts, Branch.weight ws t.2 ≤ d) :
    Represents ν (z^d * eval y ts) (eval b (ts.filter fun t => Branch.weight ws t.2 == d)) := by
  have hzne : z ≠ 0 := by rintro rfl; simp at hz
  induction ts with
  | nil => simp [Represents]
  | cons t ts ih =>
    have h := ht t List.mem_cons_self
    obtain ⟨c,m⟩ := t
    have hr := ih (fun a ha => ht a (.tail _ ha))
    have hc : 0 ≤ ν (c : F) := by simpa using rat_integral ν hp (c : ℚ)
    have hmono := Represents.mono ν hl m
    rw [weighted_mono z hzne] at hmono
    rw [eval_cons, mul_add, List.filter_cons]
    by_cases he : Branch.weight ws m = d
    · simp only [he, beq_self_eq_true, ite_true, eval_cons]
      apply Represents.add ν _ hr
      simpa [he, mul_left_comm, mul_comm, mul_assoc] using (Represents.same ν hc).mul ν hmono
    · have hlower : 0 < d - Branch.weight ws m := by change Branch.weight ws m ≤ d at h; omega
      have hs : 0 < ν (z ^ (d - Branch.weight ws m)) := by
        rw [val_zpow_one ν hz]; exact_mod_cast hlower
      have hd : Represents ν (z ^ (d - Branch.weight ws m)) 0 := by simp [Represents, hs, hs.le]
      have hv := ((hd.mul ν hmono).mul ν (Represents.same ν hc)).add ν hr
      rw [← mul_assoc (z^_) (z^_) _, ← zpow_add₀ hzne,
        sub_add_cancel] at hv
      simpa [he, mul_assoc, mul_comm, mul_left_comm] using hv

include hp in
theorem weighted_residue {c : Weighted} (hw : checkWeighted c = true)
    (z : F) (hz : ν z = 1) (y b : ℕ → F)
    (hy : ∀ ij ∈ c.inverses, y ij.1 * y ij.2 = 1)
    (hi : ∀ i : Fin c.weights.length, ((-c.weights.get i : ℤ) : WithTop ℤ) ≤ ν (y i))
    (hb : ∀ i : Fin c.weights.length, 0 < ν (z ^ c.weights.get i * y i - b i)) :
    0 ≤ ν (z ^ c.degree * c.source.value y) ∧
    0 < ν (z ^ c.degree * c.source.value y - c.form.value b) := by
  obtain ⟨⟨hps,_⟩,hc⟩ := Bool.and_eq_true_iff.mp hw |>.imp_left Bool.and_eq_true_iff.mp
  simp only [checkBand, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨hsrc,hform⟩,ht,he⟩ := hc
  let restrict (v : ℕ → F) (j : ℕ) := if j < c.weights.length then v j else 0
  have hag (v : ℕ → F) : Branch.Agree c.weights.length (restrict v) v :=
    fun i hi => by simp [restrict, hi]
  have es (v : ℕ → F) {p : Poly} (hv : p.valid c.weights.length = true) :
      p.qeval (restrict v) = p.value v := by
    rw [qeval_eq_value]
    unfold Poly.value
    rw [Branch.inScope_value (Bool.and_eq_true_iff.mp hv).2 v _ (hag v)]
  have hpr : ∀ ij ∈ c.inverses, restrict y ij.1 * restrict y ij.2 = 1 := by
    intro ij hij
    have hh := List.all_eq_true.mp (Bool.and_eq_true_iff.mp hps).1
    have h₁ := of_decide_eq_true (hh ij.1 (List.mem_flatMap.mpr ⟨ij,hij,by simp⟩))
    have h₂ := of_decide_eq_true (hh ij.2 (List.mem_flatMap.mpr ⟨ij,hij,by simp⟩))
    simp [restrict, h₁, h₂, hy ij hij]
  have hl (j : ℕ) : Represents ν (z ^ c.weights[j]?.getD 0 * restrict y j) (restrict b j) := by
    by_cases hj : j < c.weights.length
    · let i : Fin c.weights.length := ⟨j,hj⟩
      have hv := hi i
      have ha : 0 ≤ ν (z ^ c.weights.get i * y j) := by
        rw [ν.map_mul, val_zpow_one ν hz]
        calc
          0 = (c.weights.get i : WithTop ℤ) + ((-c.weights.get i : ℤ) : WithTop ℤ) := by simp [← WithTop.coe_add]
          _ ≤ _ := add_le_add_right hv _
      simpa [Represents, restrict, hj, i] using And.intro ha (hb i)
    · simp [Represents, restrict, hj]
  let p := c.source.reduce c.inverses
  have hv := num_residue ν hp hz c.weights c.degree (restrict y) (restrict b) hl p.num ht
  have hscale := Represents.same ν (rat_integral ν hp (1 / (p.den : ℚ)))
  have hr := hscale.mul ν hv
  have eqp := qeval_reduce (restrict y) c.inverses (pairsValid_distinct hps) hpr c.source
  rw [es y hsrc] at eqp
  have eqf := qeval_equal (restrict b) (p := ⟨p.num.filter (fun t => Branch.weight c.weights t.2 == c.degree),p.den⟩)
    (of_decide_eq_true (Bool.and_eq_true_iff.mp hsrc).1) (of_decide_eq_true (Bool.and_eq_true_iff.mp hform).1) he
  rw [es b hform] at eqf
  rw [← eqp, ← eqf]
  change Represents ν (z^c.degree * p.qeval (restrict y)) _
  simpa [Poly.qeval, mul_left_comm] using hr

end QS.Cert.Place
