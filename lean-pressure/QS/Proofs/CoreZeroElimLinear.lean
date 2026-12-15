module

public import QS.Proofs.CoreZeroElimRepresentative
public import QS.Proofs.CoreZeroElimScalars
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Linear differential expressions in the actual four unknowns, with a separate bound on derivatives of the background. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

inductive Basic (b : Background) : F → Prop
  | u : Basic b (phi b)
  | z : Basic b (psi b)
  | v : Basic b b.projected
  | w : Basic b (eta b)

inductive Lin (b : Background) (k : ℕ) : ℕ → F → Prop
  | var {u : F} (s : Basic b u) : Lin b k 0 u
  | zero {n : ℕ} : Lin b k n 0
  | add {n : ℕ} {u v : F} (s : Lin b k n u) (t : Lin b k n v) : Lin b k n (u+v)
  | sub {n : ℕ} {u v : F} (s : Lin b k n u) (t : Lin b k n v) : Lin b k n (u-v)
  | mul {n : ℕ} {u : F} {a : C} (s : Lin b k n u) (t : Natural b k a) :
      Lin b k n (fixed a*u)
  | dir {n : ℕ} {u : F} {X : VF} (s : Lin b k n u) (t : Rot b k X) :
      Lin b k (n+1) (act X u)
  | raise {n : ℕ} {u : F} (s : Lin b k n u) : Lin b k (n+1) u
  | eq {n : ℕ} {u v : F} (s : Lin b k n u) (t : Same b u v) : Lin b k n v

variable {b : Background} {P Q : F → Prop} {k j d n m h i x y : ℕ} {u v : F} {a : C}

theorem Basic.order (p : Basic b u) : Row b 0 u := by
  cases p with
  | u => exact phi_order b
  | z => exact psi_order b
  | v => exact projected_order b
  | w => exact eta_order b

theorem Lin.order (p : Lin b k d u) : Row b d u := by
  induction p with
  | var s => exact s.order
  | zero => exact .zero
  | add _ _ r s => exact r.add s
  | sub _ _ r s => exact r.sub s
  | mul _ s t => exact t.mul s.sm
  | dir _ t h => exact h.dir (input _) t.sm
  | raise _ h => exact h.up (Nat.le_succ _)
  | eq _ e h => exact h.eq e

theorem Lin.sm (p : Lin b k d u) : Smooth b u := p.order.sm (input b)

theorem Lin.up (p : Lin b k d u) (e : k ≤ n) : Lin b n d u := by
  induction p with
  | var s => exact .var s
  | zero => exact .zero
  | add _ _ r s => exact r.add s
  | sub _ _ r s => exact r.sub s
  | mul _ s t => exact t.mul (s.up e)
  | dir _ t h => exact h.dir (t.up e)
  | raise _ h => exact h.raise
  | eq _ f h => exact h.eq f

theorem Lin.neg (p : Lin b k d u) : Lin b k d (-u) := by
  simpa only [zero_sub] using Lin.zero.sub p

theorem Paid.raise (p : Paid b P (j-1) d h i u) : Paid b P j (d+1) h i u := by
  refine ⟨p.order.up (Nat.le_succ _),?_⟩
  intro k l t
  have a := t.finish
  have g := t.top
  exact p.all ⟨t.toFits,t.start,by omega,by omega⟩

theorem Paid.add (p : Paid b P j d h i u) (s : Closed b P) (q : Paid b P j d h i v) :
    Paid b P j d h i (u+v) :=
  ⟨p.order.add q.order,fun a => s.eq (s.add (p.all a) (q.all a))
    (fr_plus (p.order.sm (input b)) (q.order.sm (input b)) _).symm⟩

theorem Paid.map (p : Paid b P j d h i u) (s : ∀ {f}, P f → Q f) :
    Paid b Q j d h i u := ⟨p.order,fun t => s (p.all t)⟩

theorem Rep.map (p : Rep b P j d h i u v) (s : ∀ {f}, P f → Q f) :
    Rep b Q j d h i u v := ⟨p.lower.map s,fun t => s (p.eval t)⟩

def Floor (b : Background) (P : F → Prop) (j h i : ℕ) :=
  ∀ {f}, Basic b f → Paid b P j 0 h i f

theorem Floor.low (s : Closed b P) (e : j ≤ 14) : Floor b P j h i :=
  fun t => Paid.low s t.order e

theorem Floor.weaken (p : Floor b P j h i) (e : n ≤ j) (m : x ≤ h) (t : y ≤ i) :
    Floor b P n x y := fun r => (p r).weaken e m t

theorem Floor.map (p : Floor b P j h i) (s : ∀ {f}, P f → Q f) :
    Floor b Q j h i := fun r => (p r).map s

theorem Lin.paid (p : Lin b k d u) (s : Closed b P) (w : k ≤ 10)
    (a : Floor b P j (h+d) (i+d)) : Paid b P j d h i u := by
  induction p generalizing h i with
  | var t => exact a t
  | zero =>
    refine ⟨.zero,?_⟩
    intro k l r
    have e : Same b (fr l 0) 0 := by
      have sm : Smooth b (0:F) := (Order.zero (b := b) (A := variations b) (n := 0)).sm (input b)
      have q := fr_sub sm sm l
      rwa [sub_self,sub_self] at q
    exact s.eq s.zero e.symm
  | add _ _ r t => exact (r a).add s (t a)
  | sub _ _ r t => exact (r a).sub s (t a)
  | mul _ t r => exact (r a).mul s (t.up w)
  | dir _ t r =>
    rw [← op_basis]
    exact (r (h := h+1) (i := i+1) (a.weaken le_rfl (by omega) (by omega))).op s
      (.real (t.up w))
  | raise _ r =>
    exact ((r (a.weaken le_rfl (by omega) (by omega))).weaken (Nat.sub_le j 1)
      le_rfl le_rfl).raise
  | eq _ e r => exact (r a).eq s e

theorem Lin.lower (p : Lin b k d u) (s : Closed b P) (w : k ≤ 10)
    (a : Floor b P (j-1) (h+d) (i+d)) : Paid b P j (d+1) h i u :=
  (p.paid s w a).raise

end
end QS.CoreZero.Elim
