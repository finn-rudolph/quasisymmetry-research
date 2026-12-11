module

public import QS.Lib.ThreefoldFibreWeighted
public import QS.Lib.BoundaryChartPoints
import QS.Lib.CertBranchSubstitution
import Mathlib.RingTheory.Ideal.Operations
import Mathlib.RingTheory.LocalRing.ResidueField.Basic

/-! Polynomial arithmetic at a finite order in a nilpotent letter.
Specialization modulo hⁿ times the maximal ideal also works at nondiscrete
valuations, and permits cancellation of the leading coefficient. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section

@[expose] def axisPairs : Pairs := [(9,16),(10,17),(11,18)]

@[expose] def cutOrder (n : ℕ) (p : BoundaryPoly) : BoundaryPoly :=
  {p with num := p.num.filter (fun t => t.2%256 < n)}

theorem cutOrder_eval {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (n : ℕ) (hn : x 0^n=0) (p : BoundaryPoly) :
    (cutOrder n p).qeval x = p.qeval x := by
  unfold Poly.qeval
  congr 1
  change eval x (p.num.filter _) = eval x p.num
  generalize p.num = l
  induction l with
  | nil => rfl
  | cons b bs ih =>
    rw [List.filter_cons]
    split
    next h => rw [eval_cons,eval_cons,ih]
    next h =>
      rw [eval_cons,ih]
      have hb : n ≤ digit b.2 0 := by simp only [decide_eq_true_eq] at h; rw [digit_zero]; exact Nat.le_of_not_gt h
      rw [Branch.mono_remove x hb,hn,mul_zero,mul_zero,zero_add]

@[expose] def axisJetOps (n : ℕ) : TableOps (Option BoundaryPoly) where
  rat := (laurentOps axisPairs).rat
  add := (laurentOps axisPairs).add
  mul p q := do
    let a ← p
    if a.num.isEmpty then return .zero
    let b ← q
    if b.num.isEmpty then return .zero
    return cutOrder n (← a.mul axisPairs b)

@[expose] def axisJetRep {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (n : ℕ)
    (hn : x 0^n = 0) (hpair : ∀ i ∈ axisPairs, x i.1*x i.2=1) : (axisJetOps n).Represents A where
  rel := polyRep x
  rat := (laurentRep x axisPairs (by decide) hpair).rat
  add := (laurentRep x axisPairs (by decide) hpair).add
  mul {p q a b} hp hq := by
    intro sol hs
    cases p with
    | none => contradiction
    | some p =>
      obtain ⟨hd,ha⟩ := hp p rfl
      dsimp [axisJetOps] at hs
      split at hs
      next he =>
        cases Option.some.inj hs
        rw [qeval_empty x (List.isEmpty_iff.mp he)] at ha
        exact ⟨Nat.zero_lt_one,by rw [qeval_zero,← ha,zero_mul]⟩
      next =>
        cases q with
        | none => contradiction
        | some q =>
          obtain ⟨he,hb⟩ := hq q rfl
          dsimp at hs
          split at hs
          next hz =>
            cases Option.some.inj hs
            rw [qeval_empty x (List.isEmpty_iff.mp hz)] at hb
            exact ⟨Nat.zero_lt_one,by rw [qeval_zero,← hb,mul_zero]⟩
          next =>
            cases h : p.mul axisPairs q with
            | none => simp [h] at hs
            | some v =>
              simp only [h,Option.bind_some,Option.pure_def] at hs
              cases Option.some.inj hs
              obtain ⟨hv,eq⟩ := mul_spec x (by decide) hpair hd he h
              exact ⟨hv,(cutOrder_eval x n hn v).trans (eq.trans (congrArg₂ (·*·) ha hb))⟩

abbrev initialIdeal {R : Type*} [CommRing R] [IsLocalRing R] (h : R) (n : ℕ) :=
  Ideal.span {h^n} * IsLocalRing.maximalIdeal R

theorem initial_nilpotent {R : Type*} [CommRing R] [IsLocalRing R] (h : R) (n : ℕ)
    (hh : IsLocalRing.residue R h = 0) :
    (Ideal.Quotient.mk (initialIdeal h n) h)^(n+1)=0 := by
  rw [← map_pow,Ideal.Quotient.eq_zero_iff_mem]
  exact Ideal.mem_span_singleton_mul.mpr ⟨h,(IsLocalRing.residue_eq_zero_iff _).mp hh,(pow_succ h n).symm⟩

theorem initial_cancel {R : Type*} [CommRing R] [IsDomain R] [IsLocalRing R] (h v : R) (n : ℕ)
    (hn : h ≠ 0) (hz : Ideal.Quotient.mk (initialIdeal h n) (h^n*v)=0) :
    IsLocalRing.residue R v=0 := by
  obtain ⟨y,hy,e⟩ := Ideal.mem_span_singleton_mul.mp (Ideal.Quotient.eq_zero_iff_mem.mp hz)
  exact (mul_left_cancel₀ (pow_ne_zero _ hn) e) ▸ (IsLocalRing.residue_eq_zero_iff _).mpr hy

end
end QS.ThreefoldFibreProof
