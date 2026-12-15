module

public import QS.Proofs.CoreZeroElimLower
public import QS.Proofs.CoreZeroElimFirst
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The magnetic derivative of any linear first-order row can contain only Hessians of phi at order two. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

/-- A first-order expression plus arbitrary second derivatives of phi. -/
inductive Principal (b : Background) (k : ℕ) : F → Prop
  | low {u : F} (s : Lin b k 1 u) : Principal b k u
  | hess {X Y : VF} (s : Rot b k X) (t : Rot b k Y) :
      Principal b k (act X (act Y (phi b)))
  | sub {u v : F} (s : Principal b k u) (t : Principal b k v) : Principal b k (u-v)
  | mul {a : C} {u : F} (s : Principal b k u) (t : Natural b k a) : Principal b k (fixed a*u)
  | eq {u v : F} (s : Principal b k u) (e : Same b u v) : Principal b k v

variable {b : Background} {u v : F} {k j : ℕ} {a : C} {X Y : VF}

theorem Principal.add (p : Principal b k u) (t : Principal b k v) : Principal b k (u+v) := by
  simpa only [zero_sub,sub_neg_eq_add] using p.sub ((Principal.low Lin.zero).sub t)

theorem Principal.weak (p : Principal b k u) (h : k ≤ 10) : Weak b u := by
  induction p with
  | low s => exact .low (s.up h)
  | hess s t => exact .phi2 (s.up h) (t.up h)
  | sub _ _ a d => exact a.sub d
  | mul _ t m => exact m.mul (t.up h)
  | eq _ e m => exact m.eq e

theorem Principal.up (p : Principal b k u) (h : k ≤ j) : Principal b j u := by
  induction p with
  | low s => exact .low (s.up h)
  | hess s t => exact .hess (s.up h) (t.up h)
  | sub _ _ a d => exact a.sub d
  | mul _ t m => exact m.mul (t.up h)
  | eq _ e m => exact m.eq e

theorem Principal.congr (p : Principal b k v) (e : Mod b k 1 u v) : Principal b k u := by
  have h := (Principal.low (show Lin b k 1 (u-v) from e)).add p
  rwa [sub_add_cancel] at h

theorem Tang.dir (s : Tang b k u) (x : Rot b k X) (e : 2 ≤ k)
    (h : Smooth b u) : Principal b (k+1) (act X u) := by
  obtain ⟨a,g,m,n,t⟩ := s
  have r := (rotN b).up e
  have w := (rotL b).up e
  have u₁ := (Lin.var .u).dir r
  have u₂ := (Lin.var .u).dir w
  have v₁ := (u₁.mul m).sm
  have v₂ := (u₂.mul n).sm
  have p := (t.dir h (v₁.add v₂) x).trans (Mod.same (act_add v₁ v₂ X))
  have q := (Mod.product u₁ m x (by omega)).add (Mod.product u₂ n x (by omega))
  have d := Nat.le_succ k
  exact (((Principal.hess (x.up d) (r.up d)).mul (m.up d)).add
    ((Principal.hess (x.up d) (w.up d)).mul (n.up d))).congr ((p.up d).trans q)

theorem Lin.mag1 (p : Lin b k 1 u) (e : 3 ≤ k) :
    Principal b (k+2) (Elim.dd b u) := by
  generalize eq : 1 = n at p
  have d : k ≤ k+2 := by omega
  induction p with
  | var => omega
  | zero =>
    apply Principal.low
    apply Lin.zero.eq
    exact Eventually.of_forall fun x z => by simp [Elim.dd,act,D]
  | raise p =>
    cases eq
    exact .low ((p.dd (by omega)).up d)
  | dir p x =>
    cases eq
    have m := (rotB b).up (by omega : 1 ≤ k)
    have a := (p.tang e).dir (x.up (Nat.le_succ _)) (by omega) (p.sm.dir m.sm)
    have g := (p.up (Nat.le_succ _)).dir (m.comm x (by omega))
    exact (a.add (.low (g.up (by omega)))).eq (act_swap p.sm m.sm x.sm).symm
  | sub a g r s => exact ((r eq).sub (s eq)).eq (act_sub a.sm g.sm _).symm
  | add a g r s => exact ((r eq).add (s eq)).eq (act_add a.sm g.sm _).symm
  | mul p s m =>
    subst_vars
    exact ((m rfl).mul (s.up d)).congr
      ((Mod.product p s ((rotB b).up (by omega)) (by omega)).up (by omega))
  | eq _ t m => exact (m eq).eq (t.dir _)

end
end QS.CoreZero.Elim
