module

public import QS.Proofs.CoreZeroElimHarmonicPair
public import QS.Proofs.CoreZeroElimVelocity
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Congruence retaining the three specific Hessian remainders, each with a vanishing coefficient. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v w f g : F} {a : C} {k : ℕ}

/-- The discarded portion of the sixth row, with three degrees of
headroom in the naturality bound for another magnetic derivative. -/
def Cut (b : Background) (u : F) :=
  ∃ a d g, Natural b 7 a ∧ Natural b 7 d ∧ Natural b 7 g ∧
    Vanishes b a ∧ Vanishes b d ∧ Vanishes b g ∧
    Mod b 7 1 u (bin b a d + fixed g*xx b (xx b (psi b)))

theorem vz (b : Background) : Vanishes b 0 := fun _ _ => rfl

theorem Cut.low (s : Lin b 7 1 u) : Cut b u := by
  refine ⟨0,0,0,Natural.zero,Natural.zero,Natural.zero,vz b,vz b,vz b,?_⟩
  simp only [bin,show fixed (0:C) = 0 from rfl,zero_mul,zero_add]
  exact Mod.drop s

theorem Cut.sub (p : Cut b u) (q : Cut b v) : Cut b (u-v) := by
  obtain ⟨_,_,_,x,y,z,h,i,j,e⟩ := p
  obtain ⟨_,_,_,a,d,g,r,s,t,m⟩ := q
  refine ⟨_,_,_,x.sub a,y.sub d,z.sub g,h.sub r,i.sub s,j.sub t,(e.sub m).eq ?_⟩
  simp only [bin,show ∀ a d : C, fixed (a-d) = fixed a-fixed d from fun _ _ => rfl]
  ring

theorem Cut.neg (p : Cut b u) : Cut b (-u) := by
  simpa only [zero_sub] using (Cut.low Lin.zero).sub p

theorem Cut.add (p : Cut b u) (q : Cut b v) : Cut b (u+v) := by
  simpa only [sub_neg_eq_add] using p.sub q.neg

theorem Cut.mul (p : Cut b u) (q : Natural b 7 a) : Cut b (fixed a*u) := by
  obtain ⟨_,_,_,x,y,z,h,i,j,e⟩ := p
  refine ⟨_,_,_,q.mul x,q.mul y,q.mul z,h.mul _,i.mul _,j.mul _,(e.mul q).eq ?_⟩
  simp only [bin,show ∀ a d : C, fixed (a*d) = fixed a*fixed d from fun _ _ => rfl]
  ring

theorem Cut.eq (p : Cut b u) (e : Same b u v) : Cut b v := by
  obtain ⟨_,_,_,x,y,z,h,i,j,q⟩ := p
  exact ⟨_,_,_,x,y,z,h,i,j,(Mod.same e.symm).trans q⟩

theorem Cut.shift (p : Cut b u) (e : u = v) : Cut b v := e ▸ p
theorem Cut.twice (p : Cut b u) : Cut b (twice u) := p.add p
theorem Cut.four (p : Cut b u) : Cut b (four u) := p.twice.twice

theorem Cut.hess (p : Principal b 6 u) (q : Natural b 7 a) (r : Vanishes b a) :
    Cut b (fixed a*u) := by
  obtain ⟨_,_,x,y,e⟩ := p.pair
  refine ⟨_,_,0,q.mul x,q.mul y,Natural.zero,r.mul' _,r.mul' _,vz b,(e.mul q).eq ?_⟩
  simp only [bin,show ∀ a d : C, fixed (a*d) = fixed a*fixed d from fun _ _ => rfl,
    show fixed (0:C) = 0 from rfl,zero_mul,add_zero]
  ring

theorem Cut.side (q : Natural b 7 a) (r : Vanishes b a) :
    Cut b (fixed a*xx b (xx b (psi b))) := by
  refine ⟨0,0,_,Natural.zero,Natural.zero,q,vz b,vz b,r,?_⟩
  simp only [bin,show fixed (0:C) = 0 from rfl,zero_mul,zero_add]
  exact Mod.refl _

theorem VanOne.mag (s : VanOne b u) : Cut b (dd b u) := by
  induction s with
  | term p z h =>
    have m := (rotB b).up (by decide : 1 ≤ 4)
    have e := ((h.up (by decide)).mul (p.dir m (by decide))).up (by decide : 5 ≤ 7)
    exact ((Cut.hess (h.mag1 (by decide)) (p.up (by decide)) z).add (Cut.low e)).eq
      (act_mul p.sm h.sm _).symm
  | add a d s t => exact (s.add t).eq (act_add a.lin.sm d.lin.sm _).symm
  | eq _ e s => exact s.eq (e.dir _)

/-- Equality after removing the discarded sixth-row terms. -/
def ModSix (b : Background) (u v : F) := Cut b (u-v)

namespace ModSix

theorem same (p : Same b u v) : ModSix b u v := Cut.low (Mod.same p)
theorem refl (u : F) : ModSix b u u := same (Same.refl _)
theorem low (p : Mod b 7 1 u v) : ModSix b u v := Cut.low p
theorem symm (p : ModSix b u v) : ModSix b v u := (Cut.neg p).shift (neg_sub ..)
theorem trans (p : ModSix b u v) (q : ModSix b v w) : ModSix b u w :=
  (Cut.add p q).shift (sub_add_sub_cancel ..)
theorem eq (p : ModSix b u v) (e : v = w) : ModSix b u w := e ▸ p
theorem add (p : ModSix b u v) (q : ModSix b f g) : ModSix b (u+f) (v+g) :=
  (Cut.add p q).shift (add_sub_add_comm ..).symm
theorem sub (p : ModSix b u v) (q : ModSix b f g) : ModSix b (u-f) (v-g) :=
  (Cut.sub p q).shift (sub_sub_sub_comm ..)
theorem mul (p : ModSix b u v) (s : Natural b 7 a) : ModSix b (fixed a*u) (fixed a*v) :=
  (Cut.mul p s).shift (mul_sub ..)
theorem twice (p : ModSix b u v) : ModSix b (twice u) (twice v) := p.add p
theorem four (p : ModSix b u v) : ModSix b (four u) (four v) := p.twice.twice
theorem drop (p : Cut b u) : ModSix b u 0 := by rwa [ModSix,sub_zero]

end ModSix

end
end QS.CoreZero.Elim
