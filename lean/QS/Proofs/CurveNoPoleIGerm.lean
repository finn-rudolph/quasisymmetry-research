module

public import QS.Proofs.CurveNoPoleIWindows
public import QS.Proofs.CurveNoPoleIBalance
import QS.Lib.CertCurveReciprocal
import QS.Proofs.Places

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert Cert.Place TStar HahnSeries LaurentSeries
noncomputable section

def parameter : Series := single 1 1

theorem parameter_ne : parameter ≠ 0 := single_ne_zero one_ne_zero

def coefficients (ch : FiniteChart) (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] Series) : Fin 3 → Series :=
  ![ψ (xMean k), ψ (ell k), parameter ^ ch.spinPower * ψ (coord .c - coord .d)]

structure Canonical (ch : FiniteChart) (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] Series)
    (V : Series) : Prop where
  germ : IsGerm k ψ V
  t_eq : ψ (coord .t) = parameter ^ ch.degree
  initial : ch.Initial (coefficients ch k ψ)
  delta : k.dl ≠ 0
  spin : let W := ((coefficients ch k ψ) 2).coeff 0
         match ch with
         | .wallFourThirds => W ≠ 0
         | .wallTwo => W ≠ 0 ∧ W ^ 2 ≠ 1
         | _ => True

def seriesPoint (ch : FiniteChart) (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] Series) (V : Series) :
    SeriesPoint where
  letters := ch.letters k (coefficients ch k ψ)
  inputs i := coefficients ch k ψ ⟨i%3, by omega⟩
  speed := V

theorem time_parameter (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] Series)
    (V : Series) (hg : IsGerm k ψ V) {n : ℕ} (hn : 0 < n)
    (ht : ψ (coord .t) = parameter ^ n) : V = -ψ (ell k) * parameter / (n : Series) := by
  have hdt : -(ψ (ell k)*ψ (coord .t)) = V * derivative ℂ (ψ (coord .t)) := by
    rw [← hg.2.1, ← map_mul, ← map_neg]
    apply congrArg ψ
    rw [ell]
    linear_combination D k (coord .t)*coord_t_mul_curv
  have hd : derivative ℂ (parameter^n) = (n : Series) * parameter^(n-1) := by
    change laurentDerivation ℂ _ = _
    rw [Derivation.leibniz_pow, nsmul_eq_mul, smul_eq_mul, laurentDerivation_apply,
      show derivative ℂ parameter = 1 from curve_parameter_derivative, mul_one]
  rw [ht,hd] at hdt
  have hpred : parameter ^ n = parameter * parameter ^ (n-1) := by
    conv_lhs => rw [← Nat.succ_pred_eq_of_pos hn]
    rw [pow_succ', Nat.pred_eq_sub_one]
  rw [hpred] at hdt
  have hn' : (n : Series) ≠ 0 := by
    let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
    exact_mod_cast hn.ne'
  apply (eq_div_iff hn').mpr
  apply mul_right_cancel₀ (pow_ne_zero (n-1) parameter_ne)
  linear_combination -hdt

theorem Canonical.speed {ch k ψ V} (h : Canonical ch k ψ V) :
    V = -ψ (ell k) * parameter / (ch.degree : Series) :=
  time_parameter k ψ V h.germ (by cases ch <;> decide) h.t_eq

theorem Canonical.windows {ch k ψ V} (h : Canonical ch k ψ V) :
    ∀ i w, ch.windows[i]? = some w →
      HasCoefficients (seriesPoint ch k ψ V).letters w ((seriesPoint ch k ψ V).inputs i) := by
  intro i w hw
  rw [ch.window_eq] at hw
  have hi := (List.getElem?_eq_some_iff.mp hw).1
  simp only [List.length_cons,List.length_nil] at hi
  interval_cases i <;> simp at hw <;> subst w
  · exact ch.window_hasCoefficients k _ h.initial 0
  · exact ch.window_hasCoefficients k _ h.initial 1
  · exact ch.window_hasCoefficients k _ h.initial 2

theorem Canonical.guards {ch k ψ V} (h : Canonical ch k ψ V) :
    ch.Guards (seriesPoint ch k ψ V).letters := by
  constructor
  · have hd := ch.letters_param k (coefficients ch k ψ) 0
    simp only [Nat.add_zero] at hd
    change ch.letters k _ ch.deltaSlot ≠ 0
    rw [hd]
    exact h.delta
  · cases ch <;> exact h.spin

end
end QS.CurveNoPoleIProof
