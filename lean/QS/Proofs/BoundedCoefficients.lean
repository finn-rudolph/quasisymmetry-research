module

public import QS.Proofs.BoundedStage
public import QS.Data.BoundedCentreCoefficients

/-! Coefficients after dividing by the indicated power of t. For the flat radial
pivot the second projection keeps terms below a valuation cutoff in t and the
two small functions, with all their ordinary derivatives. -/
@[expose] public section
namespace QS.TStar.Bounded
open Cert

def Row.precision : Row → ℕ | .difference => 1 | .quartic => 2 | _ => 4

private theorem ordinary_precision (r : Row) : checkOrdinary r r.precision = true := by
  cases r
  exact ordinary_four_radial
  exact ordinary_four_trace
  exact ordinary_four_mixed
  exact ordinary_first _
  exact ordinary_four_cubic
  exact ordinary_two_quartic

inductive Combination | radial | trace | pivot | even | odd

noncomputable def Combination.poly : Combination → CPoly
  | .radial => Row.radial.ordinary
  | .trace => Row.trace.ordinary
  | .pivot => addP Row.cubic.ordinary (shiftP (-38) 0 Row.radial.ordinary)
  | .even => addP Row.quartic.ordinary (addP (shiftP (-13) 0 Row.cubic.ordinary)
        (shiftP (13*38-279) 0 Row.radial.ordinary))
  | .odd => addP Row.mixed.ordinary (shiftP (-35) 0 Row.trace.ordinary)

def Combination.precision : Combination → ℕ | .even => 2 | _ => 4

inductive Face
  | curvedEven | curvedOdd | parabolicEven | parabolicOdd
  | pivotFirst | pivotLinear | radialLinear | traceLinear
  | lastPivot | lastRadial | lastTrace | lastOdd
  deriving DecidableEq

namespace Face

def stage : Face → Stage
  | .curvedEven | .curvedOdd => .curved
  | .parabolicEven | .parabolicOdd => .parabolic
  | .pivotFirst | .pivotLinear | .radialLinear | .traceLinear => .flat
  | .lastPivot | .lastRadial | .lastTrace | .lastOdd => .last

def row : Face → Combination
  | .curvedEven | .parabolicEven => .even
  | .curvedOdd | .parabolicOdd | .lastOdd => .odd
  | .pivotFirst | .pivotLinear | .lastPivot => .pivot
  | .radialLinear | .lastRadial => .radial
  | .traceLinear | .lastTrace => .trace

def divisor : Face → ℕ
  | .lastPivot | .lastRadial | .lastTrace => 2
  | .lastOdd => 3
  | .traceLinear => 0
  | _ => 1

def degree : Face → ℕ | .pivotLinear | .radialLinear | .traceLinear => 2 | _ => 1

def small (f : Face) (j : ℕ) : Bool :=
  match f with
  | .pivotFirst => j == 0 || 13 ≤ j
  | .pivotLinear | .radialLinear | .traceLinear => j == 0 || 5 ≤ j
  | _ => j == 0

def expected : Face → CPoly
  | .curvedEven => Data.curvedEven
  | .curvedOdd => Data.curvedOdd
  | .parabolicEven => Data.parabolicEven
  | .parabolicOdd => Data.parabolicOdd
  | .pivotFirst => Data.pivotFirst
  | .pivotLinear => Data.pivotLinear
  | .radialLinear => Data.radialLinear
  | .traceLinear => Data.traceLinear
  | .lastPivot => Data.lastPivot
  | .lastRadial => Data.lastRadial
  | .lastTrace => Data.lastTrace
  | .lastOdd => Data.lastOdd

def value {R : Type} [CommRing R] (f : Face) (u : ℕ → R) : R :=
  match f with
  | .curvedEven => Data.curvedEvenValue u
  | .curvedOdd => Data.curvedOddValue u
  | .parabolicEven => Data.parabolicEvenValue u
  | .parabolicOdd => Data.parabolicOddValue u
  | .pivotFirst => Data.pivotFirstValue u
  | .pivotLinear => Data.pivotLinearValue u
  | .radialLinear => Data.radialLinearValue u
  | .traceLinear => Data.traceLinearValue u
  | .lastPivot => Data.lastPivotValue u
  | .lastRadial => Data.lastRadialValue u
  | .lastTrace => Data.lastTraceValue u
  | .lastOdd => Data.lastOddValue u

noncomputable def check (f : Face) : Bool := Id.run do
  let n := f.divisor + f.degree
  let some out := Cutoff.compose n 30 (images f.stage.speeds f.stage.baseCode)
    (Cutoff.low n f.row.poly) | return false
  return (out.all fun u => f.divisor ≤ u.2%256) && checkSum [
    ([(1,0)],WeightedCut.low f.small 21 f.degree (Cutoff.remove f.divisor out)),
    ([(-1,0)],f.expected)]

private theorem checked (f : Face) : f.check = true := by cases f <;> decide +kernel

private theorem value_eq {R : Type} [CommRing R] (f : Face) (u : ℕ → R) :
    eval u f.expected = f.value u := by
  rw [← Cutoff.value_spec u 21 _ (by cases f <;> decide +kernel)]
  cases f <;> rfl

end Face

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private theorem row_at (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (r : Row) {n : ℕ} (hn : n ≤ r.precision) :
    eval (fun j => quotientMap p n (ordinaryCoords p hc hd j)) r.ordinary = 0 := by
  have h := ordinary_zero_of_check p hc hd r r.precision (ordinary_precision r)
  have ht : (quotientMap p r.precision (ordinaryCoords p hc hd 0))^r.precision = 0 :=
    parameter_zero p r.precision
  rw [Cutoff.low_spec _ ht,← ChartRowCert.map_eval] at h
  rw [← ChartRowCert.map_eval,quotient_zero_iff]
  exact (nsmul_le_nsmul_left p.positive.le hn).trans ((quotient_zero_iff ..).mp h)

private theorem scale_value {R : Type} [CommRing R] (u : ℕ → R) (a : ℤ) (P : CPoly) :
    eval u (shiftP a 0 P) = a*eval u P := by
  rw [eval_shiftP u a 0 P (by intro v _ j; simpa [digit_zero_left] using digit_lt v.2 j),mono_zero,mul_one]

private theorem combination_at (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (r : Combination) {n : ℕ} (hn : n ≤ r.precision) :
    eval (fun j => quotientMap p n (ordinaryCoords p hc hd j)) (Cutoff.low n r.poly) = 0 := by
  rw [Cutoff.low_spec _ (parameter_zero p n)]
  cases r <;> simp only [Combination.precision] at hn
  all_goals simp only [Combination.poly,eval_addP,scale_value]
  all_goals simp only [row_at p hc hd .radial (by exact hn.trans (by decide)),
      row_at p hc hd .trace (by exact hn.trans (by decide)),row_at p hc hd .mixed (by exact hn.trans (by decide)),
      row_at p hc hd .cubic (by exact hn.trans (by decide)),mul_zero,add_zero,zero_add]
  exact row_at p hc hd .quartic hn

theorem Face.equation (f : Face) {p : RegularChartPoint k δ ν} {hc : 0 ≤ ν p.c} {hd : 0 ≤ ν p.d}
    (m : Model p hc hd f.stage) (v : WithTop ℤ) (hv : 0 ≤ v) (ht : v ≤ ν p.t)
    (hw : ∀ i, f.small i = true → v ≤ ν (m.vals i : F)) :
    f.value (fun j => cutMap ν (f.degree • v) (m.vals j)) = 0 := by
  have ok := f.checked
  dsimp only [Face.check] at ok
  split at ok
  · rename_i out h
    let n := f.divisor+f.degree
    let q := quotientMap p n
    let a := fun j => q (m.vals j)
    have h0 : a 0^n = 0 := parameter_zero p n
    have he := Cutoff.compose_spec a h0 h
    have hi (j) : eval a (images f.stage.speeds f.stage.baseCode j) = q (ordinaryCoords p hc hd j) := by
      rw [show eval a _ = q (eval m.vals (images f.stage.speeds f.stage.baseCode j)) from (ChartRowCert.map_eval ..).symm,m.image_eq]
    simp_rw [hi] at he
    have hz : q (eval m.vals out) = 0 := (ChartRowCert.map_eval ..).trans
      (he.trans (combination_at p hc hd f.row (by cases f <;> decide)))
    obtain ⟨w,hw'⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp hz)
    obtain ⟨hdiv,hcheck⟩ := Bool.and_eq_true_iff.mp ok
    let rem := Cutoff.remove f.divisor out
    have H : eval m.vals rem = T p^f.degree*w := by
      have eq := Cutoff.remove_spec m.vals f.divisor out hdiv
      change eval m.vals out = T p^f.divisor*eval m.vals rem at eq
      rw [eq,show T p^n = T p^f.divisor*T p^f.degree from pow_add ..,mul_assoc] at hw'
      exact mul_left_cancel₀ (pow_ne_zero _ (fun e => p.t_ne (congrArg Subtype.val e))) hw'
    let Q := cutMap ν (f.degree • v)
    let y := fun j => Q (m.vals j)
    have H0 : Q (T p^f.degree) = 0 := (cut_zero_iff ..).mpr (by
      change _ ≤ ν (p.t^f.degree)
      rw [ν.map_pow]; exact nsmul_le_nsmul_right ht _)
    have hr : eval y rem = 0 := by
      rw [show eval y rem = Q (eval m.vals rem) from (ChartRowCert.map_eval ..).symm,H,map_mul,H0,zero_mul]
    have hc' := checkSum_sound y _ hcheck
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,eval_nil,
      Int.cast_one,Int.cast_neg,mul_one,one_mul,neg_one_mul,add_zero] at hc'
    rw [WeightedCut.low_spec f.small m.vals hv hw 21 f.degree rem,hr,zero_add,neg_eq_zero,Face.value_eq] at hc'
    exact hc'
  · contradiction

end QS.TStar.Bounded
