module

public import QS.Proofs.TypeIIJetRows
import Mathlib.Tactic

/-! Interpretation of the degree-two certificate in the power series of any
characteristic-zero coefficient field. The Euler derivative preserves jet precision. -/

public section
namespace QS.TStar.TypeIIJets

open ChartWords ChartCalc ChartCalc.QuadraticJet PowerSeries
variable {K : Type*} [Field K] [CharZero K]

noncomputable abbrev normRow (p : Row) (h : ℤ) (P : Fin 24 → PowerSeries K) :=
  scaled p weightOf (fun _ => 0) h 0 PowerSeries.X 1 P

theorem row_models (x : ℕ → K) (P : Fin 24 → PowerSeries K)
    (hp : ∀ i, Models x (alphabet i) (P i)) (h : ℤ) (p : Row) :
    Models x (rowJet h p) (normRow p h P) := by
  let T (u : ℚ × Word) := PowerSeries.X ^ (h-weight weightOf u.2).toNat *
    ((u.2.map P).prod * algebraMap ℚ (PowerSeries K) u.1)
  have termM (u : ℚ × Word) : Models x (shiftedTerm h u) (T u) := by
    have hm := (term_models x alphabet P hp u.1 u.2).shift (h-weight weightOf u.2).toNat
    dsimp only [shiftedTerm]
    split
    · rename_i hn
      obtain ⟨n,he⟩ : ∃ n, (h - weight weightOf u.2).toNat = n+3 :=
        ⟨(h - weight weightOf u.2).toNat-3, by omega⟩
      rw [he] at hm
      dsimp only [T]; rw [he]
      exact hm
    · exact hm
  have eqN (q : Row) : normRow q h P = (q.map T).sum := by
    apply congrArg List.sum
    apply List.map_congr_left
    rintro ⟨a,l⟩ _
    simp [T]
    ring
  rw [eqN]
  induction p with
  | nil => simp [rowJet,Models,Expr.sum_value]
  | cons u p ih =>
    obtain ⟨a,b,c⟩ := termM u
    obtain ⟨d,e,f⟩ := ih
    by_cases hh : (h-weight weightOf u.2).toNat ≤ 2
    · simp only [rowJet,Expr.sum_value,List.map_map] at d e f
      simp only [Models,rowJet,List.filter_cons,hh,decide_true,ite_true,List.map_cons,List.sum_cons,
        map_add,Expr.sum_value,List.map_map,Function.comp_def] at *
      exact ⟨by rw [a,d],by rw [b,e],by rw [c,f]⟩
    · have hn : (h-weight weightOf u.2).toNat > 2 := by omega
      simp only [shiftedTerm,hn,ite_true,Jet.constant,Expr.value,Rat.cast_zero] at a b c
      simp only [rowJet,Expr.sum_value,List.map_map] at d e f
      simp only [Models,rowJet,List.filter_cons,hh,decide_false,ite_false,List.map_cons,List.sum_cons,
        map_add,← a,← b,← c,zero_add,Expr.sum_value,List.map_map,Function.comp_def] at *
      exact ⟨d,e,f⟩

@[expose] noncomputable def derivN (S : PowerSeries K) (m : ℤ) (P : PowerSeries K) :=
  S * (PowerSeries.X * PowerSeries.derivative P - (m : PowerSeries K) * P)

theorem derivative_models (x : ℕ → K) (S P : PowerSeries K) (u : Jet) (m : ℤ)
    (hs : Models x speed S) (hu : Models x u P) : Models x (derivativeJet m u) (derivN S m P) := by
  apply hs.mul
  obtain ⟨ha,hb,hc⟩ := hu
  have hx (n : ℕ) : coeff n (PowerSeries.X * PowerSeries.derivative P) = (n : K)*coeff n P := by
    cases n with
    | zero => simp
    | succ n => rw [← pow_one (PowerSeries.X : PowerSeries K),PowerSeries.coeff_X_pow_mul',
        if_pos (by omega), Nat.add_one_sub_one,PowerSeries.coeff_derivative]; push_cast; ring
  simp only [Models,times_value,Expr.value,ha,hb,hc,map_sub,hx,PowerSeries.coeff_intCast_mul]
  push_cast
  exact ⟨by ring,by ring,by ring⟩

theorem transfer {x : ℕ → K} {P : Fin 24 → PowerSeries K} {S : PowerSeries K}
    (hp : ∀ i, Models x (alphabet i) (P i)) (hs : Models x speed S)
    (hf : ∀ i : Fin 6,
      derivN S (weightOf ⟨i,i.isLt.trans (by decide)⟩) (P ⟨i,i.isLt.trans (by decide)⟩) =
        normRow (words (fieldTable (coordOf i))) (height i) P) :
    coeff 1 (normRow row 5 P) = -60*x 12 ∧
    (x 12 = 0 → -coeff 2 (normRow row 5 P)/12 = 2*(x 4)^2-x 15) := by
  have hf' (i : Fin 6) (n : ℕ) : (component i n).value x = 0 := by
    let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
    have hd := derivative_models x S (P j) (alphabet j) (weightOf j) hs (hp j)
    have hr := row_models x P hp (height i) (words (fieldTable (coordOf i)))
    have hj : (i : ℕ)%7 = i := Nat.mod_eq_of_lt (i.isLt.trans (by decide))
    simp only [component,hj,apply_ite (Expr.value x),plus_value,Expr.value]
    by_cases hn : n=1
    · rw [if_pos hn,hd.2.1,hr.2.1,hf]; ring
    · rw [if_neg hn,hd.2.2,hr.2.2,hf]; ring
  obtain ⟨h₁,h₂⟩ := initial_coefficients x hf'
  obtain ⟨_,h1,h2⟩ := row_models x P hp 5 row
  exact ⟨h1 ▸ h₁, fun hz => h2 ▸ h₂ hz⟩

end QS.TStar.TypeIIJets
