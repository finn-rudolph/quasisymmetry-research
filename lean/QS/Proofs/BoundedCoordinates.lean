module

public import QS.Lib.PolynomialJetSubstitution
public import QS.Proofs.BoundedRows
public import QS.Data.BoundedCentreRows
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.IntervalCases

/-! Change from the logarithmic spin jet to the ordinary derivatives of twice
the sum and difference of the two bounded quadrupoles. -/

@[expose] public section
namespace QS.TStar.Bounded
open Cert Frenet.Expansion

def Row.ordinary : Row → CPoly
  | .radial => Data.C3
  | .trace => Data.W11
  | .mixed => Data.W30
  | .difference => Data.W31
  | .cubic => Data.H03
  | .quartic => Data.H04

def Row.factor : Row → ℕ
  | .radial => Data.C3Div
  | .trace => Data.W11Div
  | .mixed => Data.W30Div
  | .difference => Data.W31Div
  | .cubic => Data.H03Div
  | .quartic => Data.H04Div

def complete {α : Type} (d : α → α) (v : ℕ → α) (i : ℕ) : α :=
  if 2 ≤ i ∧ i < 16 then d^[(i-2)/2] (v (2+i%2)) else v i

noncomputable def images (ds : List (Option Place.Poly)) (v : ℕ → CPoly) (i : ℕ) : CPoly :=
  if 2 ≤ i ∧ i < 16 then (JetSubstitution.jet ds (v (2+i%2)) ((i-2)/2)).getD [] else v i

noncomputable def jetsValid (ds : List (Option Place.Poly)) (v : ℕ → CPoly) : Bool :=
  (List.range 14).all fun j => (JetSubstitution.jet ds (v (2+j%2)) (j/2)).isSome

noncomputable def fromLog : ℕ → CPoly
  | 0 => Branch.coord 0
  | 1 => Branch.coord 2
  | 2 => [(2,256^2),(-1,256^3)]
  | 3 => [(1,256),(1,256^6+1)]
  | 16 => Branch.coord 6
  | 17 => Branch.coord 5
  | i => Branch.coord (i+1)

private theorem valid_fromLog : jetsValid derivatives fromLog = true := by decide +kernel

noncomputable def checkOrdinary (r : Row) (n : ℕ) : Bool := Id.run do
  let some out := Cutoff.compose n 30 (images derivatives fromLog) (Cutoff.low n r.ordinary) | return false
  return checkSum [([(r.factor,0)],out),([(-1,0)],Cutoff.low n r.normal)]

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

noncomputable abbrev DV (p : RegularChartPoint k δ ν) := derivValRing δ p.regular
noncomputable abbrev C (p : RegularChartPoint k δ ν) := placeConstants p.place

theorem coe_iterate (p : RegularChartPoint k δ ν) (n : ℕ) (u : O p) :
    ((DV p)^[n] u : F) = δ^[n] (u : F) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [Function.iterate_succ_apply']
    exact congrArg δ ih

theorem images_spec (p : RegularChartPoint k δ ν) (y : ℕ → O p) (ds : List (Option Place.Poly))
    (v : ℕ → CPoly) (hm : JetSubstitution.Motion δ (fun j => (y j : F)) ds)
    (hv : jetsValid ds v = true) (i : ℕ) :
    eval y (images ds v i) = complete (DV p) (fun j => eval y (v j)) i := by
  unfold images complete
  split
  · rename_i h
    obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le h.1
    have hh := List.all_eq_true.mp hv j (List.mem_range.mpr (by omega))
    obtain ⟨q,hq⟩ := Option.isSome_iff_exists.mp hh
    have hmod : (2+j)%2 = j%2 := by omega
    simp only [Nat.add_sub_cancel_left,hmod,hq,Option.getD_some]
    let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
    apply Subtype.ext
    rw [coe_iterate]
    change (O p).subtype (eval y q) = δ^[j/2] ((O p).subtype (eval y (v (2+j%2))))
    rw [ChartRowCert.map_eval,ChartRowCert.map_eval]
    exact JetSubstitution.jet_spec hm _ _ hq
  · rfl

noncomputable def base (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) : ℕ → O p
  | 0 => T p
  | 1 => lift p p.x (p.x_bounded_of_quadrupoles hc hd)
  | 2 => 2*(lift p p.c hc + lift p p.d hd)
  | 3 => 2*(lift p p.c hc - lift p p.d hd)
  | 16 => C p (-(k.dl/2))
  | 17 => C p k.hF
  | i => boundedCoords p hc hd (i+1)

noncomputable abbrev ordinaryCoords (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) :=
  complete (DV p) (base p hc hd)

private theorem eval_fromLog (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (i : ℕ) : eval (boundedCoords p hc hd) (fromLog i) = base p hc hd i := by
  let y := boundedCoords p hc hd
  have eCoord (j : ℕ) : eval y (Branch.coord j) = y j := by simp [Branch.coord,mono_unit]
  have eBetaT : mono y (256^6+1) = y 6*y 0 := by
    calc
      _ = mono y (256^6) * y 0 := mono_add_unit y (256^6) 0 (by decide +kernel)
      _ = _ := congrArg (· * y 0) (mono_unit y 6)
  match i with
  | 0 | 1 | 16 | 17 => exact eCoord _
  | 2 =>
    change eval y [(2,256^2),(-1,256^3)] = _
    simp only [eval_cons,eval_nil,mono_unit,Int.cast_ofNat,Int.cast_neg,Int.cast_one,add_zero,neg_one_mul]
    apply Subtype.ext
    change 2*p.x + -p.l = 2*(p.c+p.d)
    rw [p.l_eq_sum]; ring
  | 3 =>
    change eval y [(1,256),(1,256^6+1)] = _
    simp only [eval_cons,eval_nil,Int.cast_one,one_mul,add_zero,show mono y 256 = y 1 from mono_unit y 1,eBetaT]
    apply Subtype.ext
    change p.z+p.beta*p.t = 2*(p.c-p.d)
    rw [p.z_eq_diff]; ring
  | i+18 => exact eCoord _
  | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 => exact eCoord _

theorem cancel_nat (p : RegularChartPoint k δ ν) (n m : ℕ) (hm : m ≠ 0)
    (u : (O p) ⧸ Ideal.span ({T p ^ n} : Set (O p))) (h : (m : _) * u = 0) : u = 0 := by
  let f := (quotientMap p n).comp (C p)
  have hu := (isUnit_iff_ne_zero.mpr (Nat.cast_ne_zero.mpr hm : (m : ℂ) ≠ 0)).map f
  rw [map_natCast] at hu
  exact hu.mul_right_inj.mp (h.trans (mul_zero _).symm)

theorem ordinary_zero_of_check (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (r : Row) (n : ℕ) (ok : checkOrdinary r n = true) :
    eval (fun j => quotientMap p n (ordinaryCoords p hc hd j)) (Cutoff.low n r.ordinary) = 0 := by
  unfold checkOrdinary at ok
  split at ok
  · rename_i out h
    let q := quotientMap p n
    let y := boundedCoords p hc hd
    let a := fun j => q (y j)
    have h0 : a 0^n = 0 := parameter_zero p n
    have he := Cutoff.compose_spec a h0 h
    have hi (j) : eval a (images derivatives fromLog j) = q (ordinaryCoords p hc hd j) := by
      rw [show eval a _ = q (eval y (images derivatives fromLog j)) from (ChartRowCert.map_eval ..).symm]
      rw [images_spec p y derivatives fromLog (motion_all p) valid_fromLog]
      exact congrArg (fun w => q (complete (DV p) w j)) (funext (eval_fromLog p hc hd))
    simp_rw [hi] at he
    change checkSum [([(r.factor,0)],out),([(-1,0)],Cutoff.low n r.normal)] = true at ok
    have hcheck := checkSum_sound a _ ok
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,eval_cons,mono_zero,eval_nil,
      Int.cast_natCast,mul_one,Int.cast_neg,Int.cast_one,add_zero,neg_one_mul] at hcheck
    apply cancel_nat p n r.factor (by cases r <;> decide +kernel)
    rw [← he]
    simpa only [a,y,q,eval_low_zero p hc hd n r,neg_zero,add_zero] using hcheck
  · contradiction

end QS.TStar.Bounded
