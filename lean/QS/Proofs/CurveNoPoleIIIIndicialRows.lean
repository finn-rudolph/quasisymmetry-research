module

public import QS.Proofs.CurveNoPoleIIIIndicialLetters
public import QS.Proofs.CurveNoPoleIIIRowSound
import QS.Proofs.CurveNoPoleIIICheckC3
import QS.Proofs.CurveNoPoleIIICheckW11
import QS.Proofs.CurveNoPoleIIICheckDa
import Mathlib.Tactic

/-! The three indicial rows are regular polynomials in normalized chart
letters. Their numerator vanishes identically, including its initial and
first potentially fractional coefficients. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof
open TStar Cert Cert.Place HahnSeries
noncomputable section

inductive FirstRow where | c3 | w11 | da
namespace FirstRow

def row : FirstRow → Row | .c3 => .c3 | .w11 => .w11 | .da => .da
def height : FirstRow → ℤ | .c3 => 2 | .w11 => 3 | .da => 2

def poleWeight (js : List ℕ) (m : ℕ) : ℤ :=
  (js.map fun i => RegularExpr.weight i * (digit m i : ℤ)).sum

def product (m : ℕ) : List ℕ → RegularExpr
  | [] => .rat 1
  | j :: js => if digit m j = 0 then product m js
    else ((RegularExpr.letter j).pow (digit m j)).mul (product m js)

def summand (h : ℤ) (t : ℤ × ℕ) : RegularExpr :=
  let js := List.range 38
  (.rat t.1 : RegularExpr).mul (((RegularExpr.parameter.pow (h-poleWeight js t.2).toNat).mul (product t.2 js)))

def polynomial (r : FirstRow) : RegularExpr :=
  (r.row.clearing.result.num.map (summand r.height)).foldr RegularExpr.add (.rat 0)

private theorem term_bounds (r : FirstRow) {t : ℤ × ℕ} (ht : t ∈ r.row.clearing.result.num) :
    poleWeight (List.range 38) t.2 ≤ r.height ∧ t.2 < 256^38 ∧
    ∀ i, 4 ≤ i → i < 10 → digit t.2 i = 0 := by
  have h : r.row.clearing.result.num.all (fun z => decide (poleWeight (List.range 38) z.2 ≤ r.height)
      && decide (z.2 < 256^38) && [4,5,6,7,8,9].all (fun i => digit z.2 i == 0)) = true := by
    cases r <;> decide +kernel
  have v := List.all_eq_true.mp h t ht
  simp only [Bool.and_eq_true,decide_eq_true_eq] at v
  refine ⟨v.1.1,v.1.2,?_⟩
  intro i h₁ h₂
  exact eq_of_beq (List.all_eq_true.mp v.2 i (by interval_cases i <;> decide))

private theorem product_embed {k : Constants ℂ} (g : RamifiedChart k) (m : ℕ) (js : List ℕ)
    (hu : ∀ j ∈ js, digit m j ≠ 0 → j < 38 ∧ (j < 4 ∨ 10 ≤ j)) :
    RegularExpr.embed g (product m js) = (p^g.n)^poleWeight js m *
      (js.map fun j => (g.φ (clearingLetters k true j))^(digit m j)).prod := by
  let P := p^g.n
  have hn : P ≠ 0 := pow_ne_zero _ p_ne_zero
  induction js with
  | nil => simp [product,poleWeight,RegularExpr.embed,RegularExpr.series]
  | cons j js ih =>
    have H := ih (fun i hi => hu i (List.mem_cons_of_mem _ hi))
    by_cases he : digit m j = 0
    · simpa [product,poleWeight,he] using H
    · obtain ⟨hj₁,hj₂⟩ := hu j List.mem_cons_self he
      have hj := RegularExpr.letter_rep g j hj₁ hj₂
      simp only [product,ite_eq_right he,RegularExpr.embed,RegularExpr.series,map_mul,
        RegularExpr.series_pow,map_pow]
      change RegularExpr.embed g (RegularExpr.letter j)^_ * RegularExpr.embed g (product m js) = _
      rw [show RegularExpr.embed g (RegularExpr.letter j) = _ from hj,H]
      change (P^(RegularExpr.weight j)*_)^_*_ = P^poleWeight (j::js) m * _
      simp only [poleWeight,List.map_cons,List.sum_cons,List.prod_cons,zpow_add₀ hn,mul_pow,
        zpow_mul,zpow_natCast]
      ring

theorem vanishing {k : Constants ℂ} (g : RamifiedChart k) (r : FirstRow) :
    r.polynomial.series g = 0 := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let P := p^g.n
  have hn : P ≠ 0 := pow_ne_zero _ p_ne_zero
  let val := g.φ ∘ clearingLetters k true
  have hz := twisted_zero k g.φ g.germ.1 r.row (by cases r; exacts [compare_c3,compare_w11,compare_da])
  change eval val r.row.clearing.result.num / r.row.clearing.result.den = 0 at hz
  have den : (r.row.clearing.result.den : L) ≠ 0 := by apply Nat.cast_ne_zero.mpr; cases r <;> decide
  have hnum := (div_eq_zero_iff.mp hz).resolve_right den
  have hterm (t : ℤ × ℕ) (ht : t ∈ r.row.clearing.result.num) :
      RegularExpr.embed g (summand r.height t) = P^r.height*((t.1 : L)*mono val t.2) := by
    let js := List.range 38
    obtain ⟨hw,hm,hu⟩ := term_bounds r ht
    have hprod := product_embed g t.2 js (by
      intro j hj hd; refine ⟨List.mem_range.mp hj,?_⟩
      by_contra! hh; exact hd (hu _ hh.1 hh.2))
    have mon : (js.map fun j => val j ^ digit t.2 j).prod = mono val t.2 := by
      rw [mono_eq_prod_of_lt _ hm,← List.prod_toFinset _ List.nodup_range]
      congr 1
    change RegularExpr.embed g (product t.2 js) = P^poleWeight js t.2 * (js.map _).prod at hprod
    change _ = _ at mon
    simp only [summand,RegularExpr.embed,RegularExpr.series,map_mul,RegularExpr.series_pow,map_pow,
      ofPowerSeries_C,ofPowerSeries_X,Rat.cast_intCast]
    change (t.1 : L)*(P^(r.height-poleWeight js t.2).toNat * RegularExpr.embed g (product t.2 js)) = _
    rw [hprod,show (js.map fun j => (g.φ (clearingLetters k true j))^digit t.2 j).prod = _ from mon,
      ← zpow_natCast P (r.height-poleWeight js t.2).toNat,Int.toNat_of_nonneg (sub_nonneg.mpr hw)]
    rw [← mul_assoc (P^_) (P^_),← zpow_add₀ hn,sub_add_cancel]; ring
  have sum (xs : List RegularExpr) :
      RegularExpr.embed g (xs.foldr RegularExpr.add (.rat 0)) = (xs.map (RegularExpr.embed g)).sum := by
    induction xs with
    | nil => simp [RegularExpr.embed,RegularExpr.series]
    | cons u xs ih =>
      simp only [List.foldr_cons,List.map_cons,List.sum_cons,← ih]; exact map_add _ _ _
  apply ofPowerSeries_injective (Γ := ℤ)
  change RegularExpr.embed g r.polynomial = _
  rw [polynomial,sum,List.map_map]
  change (r.row.clearing.result.num.map (fun t => RegularExpr.embed g (summand r.height t))).sum = _
  rw [List.map_congr_left hterm,List.sum_map_mul_left]
  change P^r.height*eval val r.row.clearing.result.num = _
  rw [hnum,mul_zero,map_zero]

end FirstRow
end
end QS.CurveNoPoleIIIProof
