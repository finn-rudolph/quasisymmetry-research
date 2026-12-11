module

public import QS.Proofs.BoundedCoordinates
public import QS.Lib.PolarRowConsequences
import Mathlib.Tactic.LinearCombination

@[expose] public section
namespace QS.TStar.Bounded
open Cert

theorem ordinary_first (r : Row) : checkOrdinary r 1 = true := by
  cases r <;> decide +kernel


def Row.first {R : Type*} [CommRing R] (r : Row) (u : ℕ → R) : R :=
  match r with
  | .radial => Data.firstC3 u
  | .trace => Data.firstW11 u
  | .mixed => Data.firstW30 u
  | .difference => Data.firstW31 u
  | .cubic => Data.firstH03 u
  | .quartic => Data.firstH04 u

private theorem first_value {R : Type} [CommRing R] (r : Row) (u : ℕ → R) :
    eval u (Cutoff.low 1 r.ordinary) = r.first u := by
  rw [← Cutoff.value_spec u 30 _ (by cases r <;> decide +kernel)]
  cases r <;> rfl

structure State (R : Type) [CommRing R] where
  const : ℂ →+* R
  D : Derivation ℤ R R
  x : R
  s : R
  y : R

namespace State
variable {R : Type} [CommRing R]

noncomputable abbrev beta (a : State R) (k : Constants ℂ) := a.const (-(k.dl/2))

noncomputable def baseAt (a : State R) (k : Constants ℂ) : ℕ → R
  | 1 => a.x
  | 2 => 2*a.s
  | 3 => 2*a.y
  | 16 => a.beta k
  | 17 => a.const k.hF
  | 18 => a.const k.hFF
  | 19 => a.const k.hFFF
  | 20 => a.const k.hFFFF
  | 21 => a.const k.omF
  | 22 => a.const k.omG
  | 23 => a.const k.lFF
  | 24 => a.const k.lFG
  | 25 => a.const k.lGG
  | 26 => a.const k.mFFF
  | 27 => a.const k.mFFG
  | 28 => a.const k.mFGG
  | 29 => a.const k.mGGG
  | _ => 0

noncomputable def values (a : State R) (k : Constants ℂ) := complete a.D (a.baseAt k)

structure Equations (a : State R) (k : Constants ℂ) : Prop where
  dconst : ∀ c, a.D (a.const c) = 0
  dx : a.D a.x = a.const k.hF - a.x^2
  rows : ∀ r : Row, r.first (a.values k) = 0

end State

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

noncomputable abbrev xO (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) :=
  lift p p.x (p.x_bounded_of_quadrupoles hc hd)
noncomputable abbrev sO (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) :=
  lift p p.c hc + lift p p.d hd
noncomputable abbrev yO (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) :=
  lift p p.c hc - lift p p.d hd

noncomputable def reducedState (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    {R : Type} [CommRing R] (q : O p →+* R) (D : Derivation ℤ R R) : State R :=
  ⟨q.comp (C p),D,q (xO p hc hd),q (sO p hc hd),q (yO p hc hd)⟩

theorem reduced_equations (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    {R : Type} [CommRing R] (q : O p →+* R) (D : Derivation ℤ R R)
    (ht : q (T p) = 0) (hD : ∀ v, D (q v) = q (DV p v)) :
    (reducedState p hc hd q D).Equations k := by
  let a := reducedState p hc hd q D
  have hj (j : ℕ) (v : O p) : D^[j] (q v) = q ((DV p)^[j] v) := by
    induction j with
    | zero => rfl
    | succ j ih => simp only [Function.iterate_succ_apply',ih,hD]
  have hx : DV p (xO p hc hd) = C p k.hF - (xO p hc hd)^2 +
      C p (-(k.dl/2))*(T p*boundedCoords p hc hd 1) := Subtype.ext p.dx
  refine ⟨fun c => ?_,?_,?_⟩
  · change D (q (C p c)) = 0
    rw [hD,show DV p (C p c) = 0 from Subtype.ext (δ.map_algebraMap c),map_zero]
  · change D (q (xO p hc hd)) = _
    rw [hD,hx,map_add,map_sub,map_pow,map_mul,map_mul,ht,zero_mul,mul_zero,add_zero]
    rfl
  · intro r
    have h := ordinary_zero_of_check p hc hd r 1 (ordinary_first r)
    rw [← ChartRowCert.map_eval] at h
    obtain ⟨w,hw⟩ := Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp h)
    have hz : q (eval (ordinaryCoords p hc hd) (Cutoff.low 1 r.ordinary)) = 0 := by
      rw [hw,map_mul,map_pow,ht,pow_one,zero_mul]
    rw [ChartRowCert.map_eval,first_value] at hz
    have vs : (fun j => q (ordinaryCoords p hc hd j)) = a.values k := by
      funext i
      by_cases hi : 2 ≤ i ∧ i < 16
      · change q (if 2 ≤ i ∧ i < 16 then _ else _) = (if 2 ≤ i ∧ i < 16 then _ else _)
        rw [if_pos hi,if_pos hi,← hj]
        congr 1
        rcases Nat.mod_two_eq_zero_or_one i with h | h <;>
          simp only [h,Nat.reduceAdd,base,State.baseAt,map_mul,map_ofNat] <;> rfl
      · change q (if 2 ≤ i ∧ i < 16 then _ else _) = (if 2 ≤ i ∧ i < 16 then _ else _)
        rw [if_neg hi,if_neg hi]
        match i with
        | 0 => exact ht
        | 1 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 => rfl
        | i+30 =>
          change q (boundedCoords p hc hd ((i+30)+1)) = 0
          exact (congrArg q (show boundedCoords p hc hd ((i+30)+1) = 0 from Subtype.ext rfl)).trans (map_zero q)
        | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 => omega
    rwa [← vs]

theorem quotient_derivation (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) :
    ∃ D : Derivation ℤ _ _, ∀ v, D (quotientMap p 1 v) = quotientMap p 1 (DV p v) := by
  have h : DV p (T p) = T p * (-(boundedCoords p hc hd 3)) := by
    apply Subtype.ext
    change δ p.t = p.t*(-p.l)
    rw [Frenet.Expansion.dt]; ring
  exact PolarFace.quotient_motion (DV p) (T p^1) _ (by simpa only [pow_one] using h)

end QS.TStar.Bounded
