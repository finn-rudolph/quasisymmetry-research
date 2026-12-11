module

public import QS.Proofs.NineRowsGenericFibreCollisionInput
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases

/-! Match the actual norm/minor edge arrays with the polynomials in
the two resultant certificates, including the common factors and the
h-divided axial edge. All comparisons are exact packed identities. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def tablePower {E : Type} (o : TableOps E) (e : E) (n : ℕ) := o.product (List.replicate n e)

theorem tablePower_rep {E A : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {p : E} {v : A} (hp : r.rel p v) (n : ℕ) : r.rel (tablePower o p n) (v^n) := by
  induction n with
  | zero => simpa only [tablePower,List.replicate_zero,TableOps.product,List.foldr_nil,pow_zero,map_one] using r.rat 1
  | succ n ih => unfold tablePower; rw [List.replicate_succ,pow_succ']; exact r.mul hp ih

def tableBinary {E : Type} (o : TableOps E) (s t : E) : List E → E
  | [] => o.rat 0
  | c::cs => o.add (o.mul c (tablePower o t cs.length)) (o.mul s (tableBinary o s t cs))

def binaryList {A : Type} [CommRing A] (s t : A) : List A → A
  | [] => 0
  | c::cs => c*t^cs.length+s*binaryList s t cs

theorem tableBinary_rep {E A ι : Type} [CommRing A] [Algebra ℚ A] {o : TableOps E} (r : o.Represents A)
    {S T : E} {s t : A} (hS : r.rel S s) (hT : r.rel T t) (p : List ι) (c : ι → E) (v : ι → A)
    (hc : ∀ i, r.rel (c i) (v i)) : r.rel (tableBinary o S T (p.map c)) (binaryList s t (p.map v)) := by
  induction p with
  | nil => simpa only [List.map_nil,tableBinary,binaryList,map_zero] using r.rat 0
  | cons a l ih =>
    simp only [List.map_cons,tableBinary,binaryList,List.length_map]
    exact r.add (r.mul (hc a) (tablePower_rep r hT _)) (r.mul hS ih)

def liftG (p : CPoly) : Option Poly := substituteSource 1 (fun _ => varPoly 6) p

theorem liftG_read {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : CPoly) :
    polyRep x (liftG p) (Cert.eval (fun _ => x 6) p) := by
  have h := substituteSource_rep x 1 (fun _ => varPoly 6) (fun _ => Nat.zero_lt_one) p
  simpa only [liftG,qeval_varPoly] using h

theorem binaryList_full {A : Type} [CommRing A] (x : ℕ → A) (s t : A) (p : List CPoly) :
    binaryList s t (p.map (Cert.eval x)) = binaryForm x s t p := by
  induction p with
  | nil => rfl
  | cons a l ih => simp [binaryList,binaryForm,ih]

def kCoeffs (norm : Bool) : List ℚ :=
  if norm then [81/16,1058599010304/245,42245543994977157120/49]
  else [-14487026688/35,-533313500219965440/7]

def edgeProgram (c : CollisionCase) (norm axial : Bool) : Option Poly :=
  let o := ordinaryOps
  let Z := some (varPoly 0)
  let H := some (varPoly 1)
  let K := some (varPoly 9)
  let p := if c=.k135 then
      tableBinary o (tablePower o H 4) (o.mul K (tablePower o Z 5)) ((kCoeffs norm).map o.rat)
    else
      tableBinary o (tablePower o H 2) (tablePower o Z 3)
        ((if norm then c.direction.eliminant.f else c.direction.eliminant.g).map liftG)
  let q := if norm || axial then p else o.mul (tablePower o H (if c=.k135 then 3 else 1)) p
  o.mul (o.rat (if norm then c.normScale else c.minorScale)) q

def facePoly (c : CollisionCase) (norm axial : Bool) : Poly :=
  if norm then c.norm else if axial then edgeMinorAxial else c.minor

def edgeValue {A : Type} [Field A] (x : ℕ → A) (c : CollisionCase) (norm axial : Bool) : A :=
  let Z := x 0
  let H := x 1
  let q := if c=.k135 then
      if norm then kBinaryP (H^4) (x 9*Z^5) else kBinaryQ (H^4) (x 9*Z^5)
    else binaryForm (fun _ => x 6) (H^2) (Z^3) (if norm then c.direction.eliminant.f else c.direction.eliminant.g)
  (if norm || axial then 1 else H^(if c=.k135 then 3 else 1))*q

theorem edge_program_read {A : Type} [Field A] [CharZero A] (x : ℕ → A) (c : CollisionCase) (n a : Bool) :
    polyRep x (edgeProgram c n a) (algebraMap ℚ A (if n then c.normScale else c.minorScale)*edgeValue x c n a) := by
  let r := ordinaryRep x
  have hvar (j : ℕ) : r.rel (some (varPoly j)) (x j) := by
    intro f h; cases Option.some.inj h; exact ⟨Nat.zero_lt_one,qeval_varPoly x j⟩
  let hn := tablePower_rep r (hvar 1)
  let hz := tablePower_rep r (hvar 0)
  have hb := tableBinary_rep r (hn 4) (r.mul (hvar 9) (hz 5)) (kCoeffs n) ordinaryOps.rat (algebraMap ℚ A) r.rat
  let l := if n then c.direction.eliminant.f else c.direction.eliminant.g
  have hg := tableBinary_rep r (hn 2) (hz 3) l liftG (Cert.eval (fun _ => x 6)) (liftG_read x)
  rw [binaryList_full] at hg
  have hk : binaryList (x 1^4) (x 9*x 0^5) ((kCoeffs n).map (algebraMap ℚ A)) =
      if n then kBinaryP (x 1^4) (x 9*x 0^5) else kBinaryQ (x 1^4) (x 9*x 0^5) := by
    cases n <;> norm_num [kCoeffs,binaryList,kBinaryP,kBinaryQ] <;> ring
  rw [hk] at hb
  unfold edgeProgram edgeValue
  dsimp only
  apply r.mul (r.rat _)
  by_cases hc : c = .k135
  · simp only [hc,ite_true]
    cases n <;> cases a <;> simp only [Bool.false_or,Bool.true_or,ite_true,ite_false,one_mul] at hb ⊢ <;>
      first | exact hb | exact r.mul (hn 3) hb
  · simp only [if_neg hc]
    cases n <;> cases a <;> simp only [Bool.false_or,Bool.true_or,ite_true,ite_false,one_mul] at hg ⊢ <;>
      first | exact hg | exact r.mul (hn 1) hg

private theorem edge_checks (c : CollisionCase) (n : Bool) :
    samePoly (edgeProgram c n false) (some (facePoly c n false)) = true := by cases c <;> cases n <;> decide +kernel

private theorem axial_check : samePoly (edgeProgram .g135 false true) (some edgeMinorAxial) = true := by decide +kernel

theorem face_poly_value {A : Type} [Field A] [CharZero A] (x : ℕ → A) (c : CollisionCase) (n a : Bool)
    (ha : a=true → c=.g135 ∧ n=false) : (facePoly c n a).qeval x =
    algebraMap ℚ A (if n then c.normScale else c.minorScale)*edgeValue x c n a := by
  have hc : samePoly (edgeProgram c n a) (some (facePoly c n a)) = true := by
    cases a with
    | false => exact edge_checks c n
    | true => obtain ⟨rfl,rfl⟩ := ha rfl; exact axial_check
  have hd : 0<(facePoly c n a).den := by cases c <;> cases n <;> cases a <;> decide +kernel
  exact (samePoly_sound x (edge_program_read x c n a) (fun s h => by cases Option.some.inj h; exact ⟨hd,rfl⟩) hc).symm

end
end QS.NineRowsGenericFibreProof
