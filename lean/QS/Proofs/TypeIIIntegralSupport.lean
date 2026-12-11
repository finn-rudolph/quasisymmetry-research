module

public import QS.Proofs.TypeIIIndicialRows
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets

open PowerSeries ChartWords ChartCalc ChartCalc.QuadraticJet

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

private noncomputable def variations (k : Constants ℂ) (d : ℕ) (P : Fin 24 → PowerSeries K)
    (S : PowerSeries K) (i : ℕ) : K :=
  if h : i < 14 then
    ![coeff d (P 1),0,coeff d (P 2),0,coeff d (P 3),0,coeff d (P 4),0,
      coeff d (P 5),0,coeff d (P 6),0,coeff d S,0] ⟨i,h⟩
  else leading k ⟨(i-4)%24,Nat.mod_lt _ (by decide)⟩

private theorem fractional_models (k : Constants ℂ) (n d : ℕ) (hd : ¬n ∣ d)
    (P : Fin 24 → PowerSeries K) (S : PowerSeries K)
    (h0 : ∀ i, (P i).constantCoeff = leading k i)
    (hconst : ∀ i : Fin 24, i = 0 ∨ i = 7 ∨ 10 ≤ i.val → P i = PowerSeries.C (leading k i))
    (hc : P 1*P 8=1) (hD : P 2*P 9=1)
    (hp : ∀ i, SparseBelow n d (P i)) :
    ∀ i, FractionalJet n d (variations k d P S) (alphabet i) (P i) := by
  have hd0 : d ≠ 0 := fun h => hd (h ▸ dvd_zero n)
  have c0 (i : Fin 24) := (PowerSeries.coeff_zero_eq_constantCoeff_apply _).trans (h0 i)
  have inv (i j : Fin 24) (hi : leading k i = (1/2 : K)) (hj : leading k j = (2 : K))
      (hij : P i * P j=1) : coeff d (P j) = -4*coeff d (P i) := by
    have H := (hp i).coeff_mul (hp j) hd
    rw [hij,coeff_one,c0 i,c0 j,hi,hj,if_neg hd0] at H
    linear_combination -2*H
  have ci := inv 1 8 rfl rfl hc
  have di := inv 2 9 rfl rfl hD
  intro i
  refine ⟨hp _,?_,?_⟩
  · rw [c0]
    fin_cases i <;> norm_num [alphabet,Jet.constant,regularJet,reciprocalJet,variations,leading,symbols,Expr.value]
  · by_cases h : i = 0 ∨ i = 7 ∨ 10 ≤ i.val
    · rw [hconst i h,coeff_C,if_neg hd0]
      fin_cases i <;> norm_num [alphabet,Jet.constant,regularJet,reciprocalJet,variations,Expr.value] at *
    · fin_cases i <;> first
        | exact ci.symm
        | exact di.symm
        | (norm_num [alphabet,Jet.constant,regularJet,reciprocalJet,variations,Expr.value,times_value,ci,di] at *)

private theorem euler_coeff (n : ℕ) (P : PowerSeries K) (d : ℕ) :
    coeff d (eulerN n P) = ((d : K)/n)*coeff d P := by
  rw [eulerN,coeff_C_mul,coeff_euler]; ring

theorem integral_support (k : Constants ℂ) (n : ℕ) (hn : 0 < n)
    (P : Fin 24 → PowerSeries K) (S : PowerSeries K) (hS : S.constantCoeff=1)
    (h0 : ∀ i, (P i).constantCoeff = leading k i)
    (hconst : ∀ i : Fin 24, i = 0 ∨ i = 7 ∨ 10 ≤ i.val → P i = PowerSeries.C (leading k i))
    (hci : P 1*P 8=1) (hdi : P 2*P 9=1)
    (field : ∀ i : Fin 7,
        let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
        S*(eulerN n (P j)-(weightOf j : PowerSeries K)*P j) =
          scaled (words (fieldTable (coordOf i))) weightOf (fun _ => 0) (height i) 0
            (PowerSeries.X^n) 1 P) :
    ∀ d, ¬n ∣ d → (∀ i, coeff d (P i)=0) ∧ coeff d S=0 := by
  intro d
  induction d using Nat.strong_induction_on with
  | ind d ih =>
    intro hd
    let r : K := (d : K)/n
    let x := variations k d P S
    have hp (i : Fin 24) : SparseBelow n d (P i) := fun j hj h => (ih j hj h).1 i
    have hs : SparseBelow n d S := fun j hj h => (ih j hj h).2
    have hz := fractional_models k n d hd P S h0 hconst hci hdi hp
    have he (i : Fin 7) : r*(alphabet ⟨i,i.isLt.trans (by decide)⟩).c1.value x = (indicial i).value x := by
      let j : Fin 24 := ⟨i,i.isLt.trans (by decide)⟩
      have H := congrArg (coeff d) (field i)
      have hm : SparseBelow n d ((weightOf j : PowerSeries K)*P j) := by
        rw [← map_intCast (PowerSeries.C : K →+* PowerSeries K)]
        exact (SparseBelow.C _).mul (hp _)
      have hE : SparseBelow n d (eulerN n (P j)) := (SparseBelow.C _).mul (hp j).euler
      have RHS := coeff_scaled_fractional hn hd P hz _ _ (field_bounds i)
      rw [RHS,hs.coeff_mul (hE.sub hm) hd] at H
      simp only [map_sub,euler_coeff,coeff_intCast_mul,Nat.cast_zero,zero_div,zero_mul,
        PowerSeries.coeff_zero_eq_constantCoeff_apply S,hS,one_mul] at H
      change r*(alphabet j).c1.value x = _
      simp only [indicial,plus_value,times_value,Expr.value]
      change r*(alphabet j).c1.value x = _ + ((weightOf j : ℤ) : ℚ)*_
      rw [(hz j).coeff_eq,(hz j).const_eq]
      change _ = _ + _*(coeff d (P j)+coeff 0 (P j)*coeff d S)
      push_cast
      dsimp [r]
      linear_combination H
    have nonres (a : ℕ) : r ≠ (a : K) := by
      intro hr
      have hn' : (n : K) ≠ 0 := by exact_mod_cast hn.ne'
      have h : (d : K) = (a : K)*n := (div_eq_iff hn').mp hr
      exact hd ⟨a,by rw [Nat.mul_comm]; exact_mod_cast h⟩
    obtain ⟨z1,z2,z3,z4,z5,z6,zS⟩ := indicial_nonresonance x r
      (by simpa using nonres 1) (by simpa using nonres 2) (by simpa using nonres 3) (by simpa using nonres 4) he
    refine ⟨?_,zS⟩
    intro i
    rw [← (hz i).coeff_eq]
    change (alphabet i).c1.value x = 0
    fin_cases i <;> simp [alphabet,regularJet,reciprocalJet,Jet.constant,Expr.value,times_value,
      z1,z2,z3,z4,z5,z6]

end QS.TStar.TypeIIJets
