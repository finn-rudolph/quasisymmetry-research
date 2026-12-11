module

public import QS.Proofs.BoundedResidueAlgebra
public import QS.Proofs.BoundedHigherRows
public import QS.Lib.DifferentialValuationCutoff
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.IntervalCases

/-! The four bounded substitutions. The two undetermined bounded functions and
all their jets are free letters. In the last chart both quadrupole combinations
are divisible by t². -/

@[expose] public section
namespace QS.TStar.Bounded
open Cert

inductive Stage | curved | parabolic | flat | last
  deriving DecidableEq

def Stage.i : Stage → ℕ | .last => 2 | _ => 1
def Stage.j : Stage → ℕ | .last => 2 | _ => 0
def Stage.hasH : Stage → Bool | .curved => true | _ => false
def Stage.hasG : Stage → Bool | .parabolic => true | _ => false

def Stage.Fits (c : Stage) (k : Constants ℂ) : Prop :=
  (c.hasH = false → k.hF = 0) ∧ (c.hasG = false → k.omG = 0)

noncomputable def Stage.hTerm (c : Stage) (a : ℤ) : CPoly := if c.hasH then [(a,256^3)] else []
noncomputable def Stage.gTerm (c : Stage) (a : ℤ) (k : ℕ) : CPoly := if c.hasG then [(a,k*256^4)] else []

/-- The ordinary alphabet contains twice the sum and difference. Slots 5 and 13
are the leading bounded functions after extracting t^i and t^j. -/
noncomputable def Stage.baseCode (c : Stage) : ℕ → CPoly
  | 0 => Branch.coord 0
  | 1 => Branch.coord 1
  | 2 => [(2,c.i+256^5)]
  | 3 => [(2,c.j+256^13)]
  | 16 => Branch.coord 2
  | 17 => c.hTerm 1
  | 18 => c.hTerm 5
  | 19 => c.hTerm 11
  | 20 => c.hTerm 6
  | 21 => [(4,0)]
  | 22 => c.gTerm 1 1
  | 23 => [(-4,0)]
  | 24 => c.gTerm (-2) 1
  | 25 => c.gTerm (-1) 2
  | 26 => [(8,0)]
  | 27 => c.gTerm 6 1
  | 28 => c.gTerm 4 2
  | 29 => c.gTerm 2 3
  | _ => []

noncomputable def Stage.speedT (c : Stage) : CPoly := [(-2,1+256),(2,c.i+1+256^5)]

noncomputable def Stage.speedX (c : Stage) : CPoly :=
  addP (c.hTerm 1) [(-1,2*256),(-1,2+2*256^2),(2,1+c.j+256^2+256^13)]

noncomputable def Stage.component (c : Stage) (i : ℕ) : Option Place.Poly :=
  if i = 0 then some ⟨c.speedT,1⟩ else if i = 1 then some ⟨c.speedX,1⟩ else
  if i = 12 ∨ i = 20 then none else if 5 ≤ i then some ⟨Branch.coord (i+1),1⟩ else some ⟨[],1⟩

noncomputable def Stage.speeds (c : Stage) := (List.range 21).map c.component

private theorem speedT_value {R : Type} [CommRing R] (c : Stage) (u : ℕ → R) :
    eval u c.speedT = 2*u 0*(u 0^c.i*u 5-u 1) := by
  cases c <;> rw [← Cutoff.value_spec u 6 _ (by decide +kernel)] <;>
    norm_num [Cutoff.value,Cutoff.monValue,Stage.speedT,Stage.i] <;> ring

private theorem speedX_value {R : Type} [CommRing R] (c : Stage) (u : ℕ → R) :
    eval u c.speedX = (if c.hasH then u 3 else 0) - u 1^2 + 2*u 2*u 0^(1+c.j)*u 13 - u 2^2*u 0^2 := by
  rw [Stage.speedX,eval_addP]
  cases c <;> rw [← Cutoff.value_spec u 14 _ (by decide +kernel),← Cutoff.value_spec u 14 _ (by decide +kernel)] <;>
    norm_num [Cutoff.value,Cutoff.monValue,Stage.hTerm,Stage.j,Stage.hasH] <;> ring

private theorem allJets (c : Stage) : jetsValid c.speeds c.baseCode = true := by
  cases c <;> decide +kernel

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

structure Model (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) (c : Stage) where
  s : O p
  y : O p
  sum_eq : sO p hc hd = T p^c.i*s
  diff_eq : yO p hc hd = T p^c.j*y
  profile : Profile k
  fits : c.Fits k

namespace Model

variable {p : RegularChartPoint k δ ν} {hc : 0 ≤ ν p.c} {hd : 0 ≤ ν p.d} {c : Stage}

noncomputable def vals (m : Model p hc hd c) (i : ℕ) : O p :=
  if i < 5 then ![T p,xO p hc hd,C p (-(k.dl/2)),C p k.hF,C p k.omG] ⟨i%5,Nat.mod_lt _ (by decide)⟩
  else if i < 13 then (DV p)^[i-5] m.s
  else if i < 21 then (DV p)^[i-13] m.y else 0

theorem dt (m : Model p hc hd c) : DV p (T p) = 2*T p*(T p^c.i*m.s-xO p hc hd) := by
  rw [← m.sum_eq]
  apply Subtype.ext
  change δ p.t = 2*p.t*(p.c+p.d-p.x)
  rw [Frenet.Expansion.dt,p.l_eq_sum]; ring

theorem dx (m : Model p hc hd c) : DV p (xO p hc hd) =
    C p k.hF-(xO p hc hd)^2+2*C p (-(k.dl/2))*T p^(1+c.j)*m.y-(C p (-(k.dl/2)))^2*T p^2 := by
  rw [pow_add,pow_one]
  have hy : (T p^c.j*m.y : F) = p.c-p.d := congrArg Subtype.val m.diff_eq.symm
  apply Subtype.ext
  change δ p.x = algebraMap ℂ F k.hF-p.x^2+2*p.beta*(p.t*p.t^c.j)*(m.y:F)-p.beta^2*p.t^2
  change p.t^c.j*(m.y:F) = p.c-p.d at hy
  rw [p.dx,p.z_eq_diff,←hy]; ring

theorem motion (m : Model p hc hd c) : JetSubstitution.Motion δ (fun j => (m.vals j : F)) c.speeds := by
  constructor
  · intro j hj
    change 21 ≤ j at hj
    simp [vals,show ¬j < 5 by omega,show ¬j < 13 by omega,show ¬j < 21 by omega]
  · intro j u hu
    have hj := (List.getElem?_eq_some_iff.mp hu).choose
    change j < 21 at hj
    have he : c.component j = some u := by
      have h := (List.getElem?_eq_some_iff.mp hu).choose_spec
      simpa [Stage.speeds] using h
    by_cases h0 : j = 0
    · subst j
      obtain rfl : u = _ := (Option.some.inj he).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      rw [Place.Poly.value,Nat.cast_one,div_one,speedT_value]
      exact congrArg Subtype.val m.dt
    by_cases h1 : j = 1
    · subst j
      obtain rfl : u = _ := (Option.some.inj he).symm
      refine ⟨Nat.zero_lt_one,?_⟩
      rw [Place.Poly.value,Nat.cast_one,div_one,speedX_value]
      have hh : (if c.hasH then (m.vals 3:F) else 0) = algebraMap ℂ F k.hF := by
        cases he : c.hasH
        · simp [he,m.fits.1 he]
        · rfl
      rw [hh]
      exact congrArg Subtype.val m.dx
    simp only [Stage.component,h0,h1,ite_false] at he
    split at he
    · contradiction
    next hn =>
      split at he
      next hj5 =>
        cases Option.some.inj he
        refine ⟨Nat.zero_lt_one,?_⟩
        simp only [Place.Poly.value,Nat.cast_one,div_one,Branch.eval_coord]
        by_cases hj13 : j < 13
        · simp only [vals,show ¬ j < 5 by omega,show ¬ j+1 < 5 by omega,hj13,show j+1<13 by omega,ite_true,ite_false]
          rw [show j+1-5 = (j-5)+1 by omega,Function.iterate_succ_apply']; rfl
        · simp only [vals,show ¬ j < 5 by omega,show ¬ j+1 < 5 by omega,hj13,show ¬ j+1<13 by omega,hj,
            show j+1<21 by omega,ite_true,ite_false]
          rw [show j+1-13 = (j-13)+1 by omega,Function.iterate_succ_apply']; rfl
      next hj5 =>
        cases Option.some.inj he
        refine ⟨Nat.zero_lt_one,?_⟩
        simp only [Place.Poly.value,eval_nil,zero_div]
        have hlo : 2 ≤ j := by omega
        interval_cases j <;> exact δ.map_algebraMap _


private theorem h_value (m : Model p hc hd c) (a : ℤ) :
    eval m.vals (c.hTerm a) = a*C p k.hF := by
  cases hh : c.hasH
  · simp [Stage.hTerm,hh,m.fits.1 hh]
  · simp only [Stage.hTerm,hh,ite_true,eval_cons,eval_nil,mono_unit,add_zero]
    rfl

private theorem g_value (m : Model p hc hd c) (a : ℤ) (e : ℕ) (he : 1 ≤ e) (hf : e ≤ 3) :
    eval m.vals (c.gTerm a e) = a*(C p k.omG)^e := by
  cases hh : c.hasG
  · simp [Stage.gTerm,hh,m.fits.2 hh,zero_pow (by omega : e ≠ 0)]
  · simp only [Stage.gTerm,hh,ite_true,eval_cons,eval_nil,add_zero]
    congr 1
    interval_cases e <;> rw [mono_eq_prod_of_lt m.vals (N := 5) (by decide +kernel)] <;>
      norm_num [Finset.prod_range_succ,digit] <;> rfl

private theorem base_special (m : Model p hc hd c) (i : ℕ) (hi : i < 4 ∨ 16 ≤ i) :
    eval m.vals (c.baseCode i) = base p hc hd i := by
  have ec (j : ℕ) : eval m.vals (Branch.coord j) = m.vals j := by simp [Branch.coord,mono_unit]
  obtain ⟨ho,hf,_,hff,hfg,hgg,hfff,hffg,hfgg,hggg,f3,f4⟩ := m.profile
  match i with
  | 0 | 1 | 16 => exact ec _
  | 2 =>
    change eval m.vals [(2,c.i+256^5)] = 2*sO p hc hd
    rw [m.sum_eq]
    cases c <;> rw [← Cutoff.value_spec m.vals 6 _ (by decide +kernel)] <;>
      norm_num [Cutoff.value,Cutoff.monValue,Stage.i] <;> exact Or.inl rfl
  | 3 =>
    change eval m.vals [(2,c.j+256^13)] = 2*yO p hc hd
    rw [m.diff_eq]
    cases c <;> rw [← Cutoff.value_spec m.vals 14 _ (by decide +kernel)] <;>
      norm_num [Cutoff.value,Cutoff.monValue,Stage.j] <;> exact Or.inl rfl
  | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 =>
    first
      | change _ = C p k.hF
      | change _ = C p k.hFF
      | change _ = C p k.hFFF
      | change _ = C p k.hFFFF
      | change _ = C p k.omF
      | change _ = C p k.omG
      | change _ = C p k.lFF
      | change _ = C p k.lFG
      | change _ = C p k.lGG
      | change _ = C p k.mFFF
      | change _ = C p k.mFFG
      | change _ = C p k.mFGG
      | change _ = C p k.mGGG
    all_goals norm_num [Stage.baseCode,m.h_value,(fun a => m.g_value a 1 (by decide) (by decide)), (fun a => m.g_value a 2 (by decide) (by decide)), (fun a => m.g_value a 3 (by decide) (by decide)),
      ho,hf,hff,hfg,hgg,hfff,hffg,hfgg,hggg,f3,f4,map_ofNat,mono_zero]
  | i+30 => exact (eval_nil _).trans (Subtype.ext rfl)
  | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 => omega

theorem image_eq (m : Model p hc hd c) (i : ℕ) :
    eval m.vals (images c.speeds c.baseCode i) = ordinaryCoords p hc hd i := by
  rw [images_spec p _ _ _ m.motion (allJets c)]
  unfold ordinaryCoords complete
  split
  · exact congrArg _ (m.base_special (2+i%2) (Or.inl (by omega)))
  · apply m.base_special
    omega

end Model
end QS.TStar.Bounded
