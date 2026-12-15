module

public import QS.Proofs.CoreZeroElimMagnetic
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

/-! The undivided angular estimate follows on the entire tube for the original fixed fit. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {f : F}

theorem mag_atom (p : Gain15 b) (l : List (Fin 3)) (k : Fin 3 ⊕ Fin 3) :
    Costed b l.length (act b.B (atom (variations b) l k)) := by
  induction l with
  | nil =>
    cases k with
    | inl i => exact (field_left b i).costed
    | inr i => exact field_right p i
  | cons i l ih =>
    have s : Row b l.length (atom (variations b) l k) := .jet _ _ le_rfl
    have e : Same b (act (unit i) (atom (variations b) l k))
        (atom (variations b) (i::l) k) := by
      filter_upwards [(input b).pds_sm l k] with x hx z
      exact dir_lift ((hx z).differentiableAt (by simp)) _
    exact (ih.dir s i).eq (e.dir _)

theorem mag_low (p : Gain15 b) (s : Low b f) : Lag b 14 (act b.B f) := by
  induction s with
  | zero =>
    apply Lag.eq (.row .zero)
    exact Eventually.of_forall fun _ _ => by simp [act,D]
  | jet l k h => exact (mag_atom p l k).get h
  | sub u v g t =>
    exact (g.sub t).eq (act_sub (u.sm (input b)) (v.sm (input b)) _).symm
  | mul u v t =>
    exact ((t.mul v).add (.row (u.mul (v.dir (smoothB b))))).eq
      (act_mul v (u.sm (input b)) _).symm
  | eq _ e t => exact t.eq (e.dir _)

theorem Gain15.transport (p : Gain15 b) : Transport b := by
  intro f s
  have n := (rotN b).sm
  have l := (rotL b).sm
  have x : Small b (liftR (dot b.K (N b))) :=
    ⟨((smoothK b).dot n).complex,(tiltN b).val.complex⟩
  have y : Small b (liftR (dot b.K (L b))) :=
    ⟨((smoothK b).dot l).complex,(tiltL b).val.complex⟩
  have u := (mag_low p s).mul (q_sm b).complex
  apply ((u.add (.small (s.dir (input b) n) x)).add (.small (s.dir (input b) l) y)).eq
  filter_upwards [plane b] with w hw z
  change _ = fderiv ℝ (f z) w (b.K w)
  rw [hw.split,map_add,map_add,map_smul,map_smul,map_smul]
  simp only [Complex.real_smul]
  rfl

end
end QS.CoreZero.Elim
