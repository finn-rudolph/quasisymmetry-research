module

public import QS.Proofs.CoreZeroElimDirectional
public import QS.Proofs.CoreZeroElimLeibniz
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

/-! Only zero, one or two differentiated coefficient slots survive above order fourteen. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {a c : Slot} {f : C} {k m : ℕ} {p : Word}

def Sound (b : Background) (k : ℕ) (l : Word) := ∀ a ∈ l, Good b k a

theorem Sound.live (s : Sound b k p) : Live b p := fun _ t => (s _ t).sm

theorem Sound.up (s : Sound b k p) (h : k ≤ m) : Sound b m p := fun _ t => (s _ t).up h

theorem Sound.sub {l : Word} (s : Sound b k p) (h : l.Sublist p) : Sound b k l :=
  fun _ t => s _ (h.subset t)

theorem Sound.cons (s : Sound b k p) (t : Good b k a) : Sound b k (a::p) := by
  intro c hc
  rcases List.mem_cons.mp hc with rfl|h
  · exact t
  exact s _ h

theorem Sound.head (s : Sound b k (a::p)) : Good b k a := s _ (List.mem_cons_self ..)
theorem Sound.tail (s : Sound b k (a::p)) : Sound b k p :=
  fun _ t => s _ (List.mem_cons_of_mem _ t)

theorem fr_two (a c : Slot) (s : Sm b f) (t : SlotSm b c) :
    coef a (coef c f) - coef (changeSlot a c) f =ᶠ[𝓝ˢ b.Γ] fr [c,a] (fixed f) 0 := by
  have q : Smooth b (fixed f) := s.mono fun _ h _ => h
  have h : Live b [c] := by simpa [Live] using t
  have e := op_fr q h a
  filter_upwards [e] with x hx
  have u : op c (fixed f) = fixed (coef c f) := fr_fixed [c] f
  have hx' := hx 0
  change op a (op c (fixed f)) 0 x =
    fr [c,a] (fixed f) 0 x + (op (changeSlot a c) (fixed f) 0 x + 0) at hx'
  rw [u,add_zero] at hx'
  exact sub_eq_iff_eq_add.mpr hx'

theorem Natural.take (s : Natural b k f) (t : Sound b k p) (e : 1 ≤ k) (m : p.length ≤ 2) :
    Natural b (k+p.length) (fr p (fixed f) 0) := by
  match p with
  | [] => exact s
  | [a] => exact s.coef t.head e
  | [c,a] =>
    have u := s.coef t.head e
    have v := t.tail.head.up (Nat.le_succ _)
    exact ((u.coef v (by omega)).sub
      ((s.up (Nat.le_succ _)).coef (t.tail.head.change t.head e) (by omega))).eq
        (fr_two a c s.sm t.head.sm)
  | _::_::_::_ => simp at m

theorem Good.take (s : Good b k a) (t : Sound b k p) (e : 1 ≤ k) (m : p.length ≤ 2) :
    Good b (k+p.length) (takeSlot p a) := by
  match p with
  | [] => exact s
  | [x] => exact t.head.change s e
  | [c,x] =>
    have h := t.head.change s e
    have i := t.tail.head.up (Nat.le_succ _)
    apply ((i.change h (by omega)).sub
      ((t.tail.head.change t.head e).change (s.up (Nat.le_succ _)) (by omega))).eq
    exact eventually_all.mpr fun j => fr_two x c (s.sm j) t.head.sm
  | _::_::_::_ => simp at m

theorem sm_takeSlot (s : SlotSm b a) (t : Live b p) : SlotSm b (takeSlot p a) := by
  intro i
  have q : Smooth b (fixed (a i)) := (s i).mono fun _ h _ => h
  exact (q.fr t).mono fun _ h => h 0

theorem sm_take (s : Sm b f) (t : Live b p) : Sm b (fr p (fixed f) 0) := by
  have q : Smooth b (fixed f) := s.mono fun _ h _ => h
  exact (q.fr t).mono fun _ h => h 0

end
end QS.CoreZero.Elim
