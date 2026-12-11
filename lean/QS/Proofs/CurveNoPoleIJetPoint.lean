module

public import QS.Proofs.CurveNoPoleIModel
public import QS.Proofs.CurveNoPoleIResponse
import QS.Lib.CertTwistedLetters
import Mathlib.Tactic

/-! Evaluation of q and the 24 independent Euler jet letters on a lifted germ. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar HahnSeries LaurentSeries
noncomputable section

local instance : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective

def jetIndex (i : ℕ) : Fin 3 := ⟨((i-1)/8)%3,by omega⟩

def jetPoint (ch : FiniteChart) (m : ℕ) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series) (i : ℕ) : Series :=
  if i=0 then parameter^(tick ch m) else if i ≤ 24 then
    (theta (tick ch m))^[(i-1)%8] (expanded ch m k φ (jetIndex i))
  else if 29 ≤ i ∧ i < 43 then C (GermCell.parameter k (i-29)) else 0

theorem theta_parameter {t : ℕ} (ht : 0<t) : theta t (parameter^t) = parameter^t := by
  rw [theta_apply,deriv_parameter_pow]
  have hn : (t:Series) ≠ 0 := by exact_mod_cast ht.ne'
  have hpred : parameter*parameter^(t-1) = parameter^t := by
    conv_rhs => rw [← Nat.succ_pred_eq_of_pos ht,pow_succ']
    rfl
  field_simp
  exact hpred

theorem theta_const (t : ℕ) (a : ℂ) : theta t (C a) = 0 := by
  have e : algebraMap ℂ Series a = C a := by
    rw [HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C,Algebra.algebraMap_self_apply]
  rw [theta_apply,← e,← laurentDerivation_apply,Derivation.map_algebraMap,mul_zero,zero_div]

private theorem variable_value (x : ℕ → Series) (i : ℕ) : (Place.Poly.variable i).value x = x i := by
  simp [Place.Poly.variable,Place.Poly.value,Branch.eval_coord]

theorem jet_motion (ch : FiniteChart) {m : ℕ} (hm : 0 < m) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series) :
    Formal.Motion (theta (tick ch m)) (jetPoint ch m k φ) := by
  let t := tick ch m
  have ht := tick_pos ch hm
  have hzero : jetPoint ch m k φ 0 = parameter^t := rfl
  refine ⟨hzero ▸ theta_parameter ht,?_,?_⟩
  · intro j hj
    rw [jetPoint,if_neg (by omega),if_neg (by omega),if_neg (by omega),map_zero]
  · intro j hj p hv
    unfold Formal.velocity at hv
    split at hv
    next hz =>
      subst j
      cases hv
      exact ⟨by decide,by rw [variable_value,hzero,theta_parameter ht]⟩
    split at hv
    next hj24 =>
      split at hv
      · contradiction
      rename_i hmod
      cases hv
      refine ⟨Nat.zero_lt_one,?_⟩
      rw [variable_value]
      have hj0 : j ≠ 0 := by omega
      have hj0' : j+1 ≠ 0 := by omega
      have hj' : j+1 ≤ 24 := by omega
      rw [jetPoint,if_neg hj0,if_pos hj24,jetPoint,if_neg hj0',if_pos hj']
      rw [show jetIndex (j+1) = jetIndex j by unfold jetIndex; congr 2 <;> omega,
        show (j+1-1)%8 = (j-1)%8+1 by omega, Function.iterate_succ_apply']
    next hj24 =>
      cases hv
      refine ⟨Nat.zero_lt_one,?_⟩
      rw [Place.value_zero,jetPoint,if_neg (by omega),if_neg hj24]
      split
      · apply theta_const
      · rw [theta_apply,map_zero,mul_zero,zero_div]

theorem jet_sparse {ch m k φ B d} (h : Lifted ch m k φ B)
    (hs : ∀ j < d, j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0)
    (i : ℕ) : jetPoint ch m k φ i ∈ sparseAlgebra (allowed ch m) d := by
  unfold jetPoint
  split
  · exact sparse_parameter (tick_allowed ch m)
  split
  · have H := sparse_of_coeff (d := d) (h.bounded (jetIndex i)) (fun j hj ht => hs j hj ht (jetIndex i))
    generalize (i-1)%8 = n
    induction n with
    | zero => exact H
    | succ n ih => rw [Function.iterate_succ_apply']; exact theta_sparse _ ih
  split
  · apply sparse_const
  · simpa only [map_zero] using sparse_const (allowed ch m) d 0

theorem iter_coeff {S d} (t : ℕ) {f : Series} (h : f ∈ sparseAlgebra S d) (j n : ℕ) :
    ((theta t)^[n] f).coeff (j:ℤ) = ((j:ℂ)/(t:ℂ))^n * f.coeff (j:ℤ) := by
  have mem (u : ℕ) : (theta t)^[u] f ∈ sparseAlgebra S d := by
    induction u with
    | zero => exact h
    | succ u ih => rw [Function.iterate_succ_apply']; exact theta_sparse _ ih
  induction n with
  | zero => simp
  | succ n ih => rw [Function.iterate_succ_apply',theta_coeff t (mem n),ih,pow_succ']; ring

theorem sample_jet {ch m k φ B d} (h : Lifted ch m k φ B) (hd : d ∉ allowed ch m)
    (hs : ∀ j < d, j ∉ allowed ch m → ∀ i, (expanded ch m k φ i).coeff (j : ℤ) = 0)
    (i : ℕ) : sample hd ⟨jetPoint ch m k φ i,jet_sparse h hs i⟩ =
      (Response.jets ch i).dual (firstLetters ch m k φ d) := by
  let F := expanded ch m k φ
  let x := firstLetters ch m k φ d
  let t := tick ch m
  have hρ : x 28 = (d:ℂ)/(t:ℂ) := by
    change (↑((d:ℚ)/(t:ℚ)):ℂ) = _
    push_cast; rfl
  have hf (a : Fin 3) : F a ∈ sparseAlgebra (allowed ch m) d :=
    sparse_of_coeff (h.bounded a) (fun j hj ht => hs j hj ht a)
  by_cases hi0 : i = 0
  · subst i
    change sample hd ⟨parameter^t,_⟩ = _
    rw [sample_parameter hd (tick_allowed ch m) (tick_pos ch h.positive)]
    simp [Response.jets,Response.Pair.constant,Response.Pair.dual,ChartCalc.Expr.value,tangentPair]
    rfl
  by_cases hi : i ≤ 24
  · let a := jetIndex i
    let j := (i-1)%8
    have ix : (i-1)/8 < 3 := by omega
    have ai : a.val = (i-1)/8 := Nat.mod_eq_of_lt ix
    have hj : jetPoint ch m k φ i = (theta t)^[j] (F a) := by simp [jetPoint,hi0,hi,t,a,j,F]
    have b' (u : Fin 3) : (F u).coeff 0 = if u.val=0 then 1 else if u.val=1 then (ch.ratio:ℂ) else x 24 := by
      fin_cases u
      · exact h.x
      · exact h.l
      · rfl
    have amp' (u : Fin 3) : (F u).coeff (d:ℤ) = x (25+u.val) := by fin_cases u <;> rfl
    have b := b' a
    have amp := amp' a
    rw [ai] at b amp
    change tangentPair ((jetPoint ch m k φ i).coeff 0) ((jetPoint ch m k φ i).coeff (d:ℤ)) = _
    rw [hj,show (0:ℤ) = ((0:ℕ):ℤ) from rfl,iter_coeff t (hf a) 0 j,iter_coeff t (hf a) d j]
    simp only [Nat.cast_zero] 
    rw [b,amp,← hρ]
    simp only [Response.jets,hi0,hi,ite_true,ite_false,Response.Pair.dual,ChartCalc.QuadraticJet.times_value,
      ChartCalc.Expr.value,Nat.cast_zero,zero_div,zero_pow_eq,ite_mul,one_mul,zero_mul,
      show firstLetters ch m k φ d = x from rfl]
    split_ifs <;> simp_all [ChartCalc.Expr.value,j]
  · have hj := jet_sparse h hs i
    rw [jetPoint,if_neg hi0,if_neg hi] at hj
    by_cases hc : 29 ≤ i ∧ i < 43
    · have he : jetPoint ch m k φ i = C (GermCell.parameter k (i-29)) := by simp [jetPoint,hi0,hi,hc]
      rw [show (⟨jetPoint ch m k φ i,jet_sparse h hs i⟩ : sparseAlgebra (allowed ch m) d) =
        ⟨C _,sparse_const _ _ _⟩ from Subtype.ext he,sample_const]
      simp [Response.jets,hi0,hi,hc,Response.Pair.dual,Response.Pair.constant,ChartCalc.Expr.value,firstLetters,
        show i≠24 by omega,show i≠25 by omega,show i≠26 by omega,show i≠27 by omega,show i≠28 by omega]
    · have he : jetPoint ch m k φ i = 0 := by simp [jetPoint,hi0,hi,hc]
      rw [show (⟨jetPoint ch m k φ i,jet_sparse h hs i⟩ : sparseAlgebra (allowed ch m) d) = 0 from Subtype.ext he,map_zero]
      simp [Response.jets,hi0,hi,hc,Response.Pair.dual,Response.Pair.constant,ChartCalc.Expr.value,tangentPair]
      rfl

end
end QS.CurveNoPoleIProof
