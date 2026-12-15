module

public import QS.Proofs.CoreZeroElimTriangular
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The three components of the exterior derivative of the actual Π₁₆, including the moving frame. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {X : VF} {r : F}

theorem exteriorProbe (b : Background) : Probe b 17 1 9 9 10 (sig b 16) := by
  have s := sig_probe (j := 16) (h := 9) (i := 9) b (by decide) (by decide)
    (by decide) (by decide)
  have m := s.exactSize
  exact ⟨⟨s.toFits,by decide,by omega,by omega⟩,s.transverse,by omega⟩

theorem act_pick (b : Background) (X : VF) :
    Same b (act X b.amplitude) (fixed factor * act X (fr (sig b 16) b.projected)) := by
  have t := ((projected_order b).sm (input b)).fr (liveSig b 16)
  apply ((amplitude_eq b).symm.dir X).trans
  apply (act_mul (show Sm b factor from Sm.cnst _) t X).eq
  have k : D X factor = 0 := by
    funext x
    unfold D factor
    simp
  rw [k,show fixed (0:C) = 0 from rfl,zero_mul,add_zero]

theorem exterior (a : Closed b P) (f : Floor b P 16 12 11) (x : Rot b 10 X)
    (s : P (readout (sig b 16) (act X b.projected)-r)) :
    P (act X b.amplitude-r) := by
  let l := sig b 16
  have p := exteriorProbe b
  have m := p.exactSize
  have t : Paid b P 16 0 10 10 b.projected := (f .v).weaken le_rfl (by decide) (by decide)
  have u := t.op_lead a p.toTest (.real x)
  rw [op_basis] at u
  have z := a.scale u (factor_nat b)
  have q : P (readout (basis X::l) b.projected-r) := by
    unfold readout at s ⊢
    apply a.change (a.sub s z)
    unfold l
    ring
  have h := (projected_order b).sm (input b)
  have y : P (readout (l ++ [basis X]) b.projected-r) :=
    a.eq q (((readout_perm h (List.perm_append_singleton _ _)).symm).sub (Same.refl _))
  have v : P (total (swaps (basis X) l) b.projected) := by
    apply a.total
    intro w e
    obtain ⟨g,j⟩ := p.toFits.swaps_mem (.real x) (by decide) w e
    exact t.all ⟨g,by decide,by omega,by omega⟩
  have k := op_fr h (liveSig b 16) (basis X)
  rw [op_basis] at k
  apply a.eq _ (((act_pick b X).trans (k.mul factor)).symm.sub (Same.refl _))
  exact a.change (a.add y (a.mul v (factor_nat b))) (by unfold readout l; ring)

theorem System.partial (g : System b) (f : Floor b (Span b b.amplitude) 16 12 11)
    (u : Rep b (Span b b.amplitude) 17 0 11 11 (phi b) (U b 17))
    (v : Rep b (Span b b.amplitude) 17 0 10 10 b.projected (Vj b 17)) :
    Partial b b.amplitude (U b 17) (Vj b 17) := by
  have a := (base b).extend b.amplitude
  have p := exteriorProbe b
  refine ⟨exterior a f ((rotN b).up (by decide)) ((v.normal a).eval p),
    exterior a f ((rotL b).up (by decide)) ((v.side a).eval p),?_⟩
  rw [← sub_neg_eq_add]
  apply exterior a f ((rotB b).up (by decide))
  have x := ((u.weaken (show 10 ≤ 11 by decide) (show 10 ≤ 11 by decide)).normal a).eval p
  have m := a.read ((g.magV.lower (j := 17) (h := 9) (i := 9) a le_rfl
    (f.weaken le_rfl (by decide) (by decide))).all p.toTest)
  have k := fr_plus (((projected_order b).sm (input b)).dir (smoothB b))
    (((phi_order b).sm (input b)).dir (rotN b).sm) (sig b 16)
  have w := a.eq m (k.mul factor)
  exact a.change (a.sub w x) (by unfold readout; ring)

end
end QS.CoreZero.Elim
