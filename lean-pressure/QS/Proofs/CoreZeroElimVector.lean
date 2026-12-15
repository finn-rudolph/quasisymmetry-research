module

public import QS.Proofs.CoreZeroElimNatural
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

/-! Cartesian components of vector rows. A derivative acts on the second input only. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

abbrev V := E3 → VF
abbrev R := E3 → RF
def cn (A : V) (i : Fin 3) : F := fun z x => ↑(A z x i)
def rc (f : R) : F := fun z x => ↑(f z x)
def move (X : VF) (A : V) : V := fun z => D X (A z)
def Vec (b : Background) (a : Pair) (n : ℕ) (A : V) := ∀ i, Order b a n (cn A i)
def VSm (b : Background) (A : V) :=
  ∀ᶠ x in 𝓝ˢ b.Γ, ∀ z, ContDiffAt ℝ ∞ (A z) x

variable {b : Background} {A B : V} {a : Pair} {n m : ℕ} {X Y : VF} {f : RF}

theorem Smooth.fixedV (q : Sm b X) : VSm b (fixed X) := q.mono fun _ t _ => t

theorem VSm.dir (s : VSm b A) (p : Sm b X) : VSm b (move X A) := by
  filter_upwards [s,p] with x sx px z
  exact ((sx z).fderiv_right (m := ∞) (by simp)).clm_apply px

theorem Vec.up (p : Vec b a n A) (h : n ≤ m) : Vec b a m A := fun i => (p i).up h

theorem Vec.eq (p : Vec b a n A) (e : Same b A B) : Vec b a n B :=
  fun i => (p i).eq (e.mono fun _ h z => congrArg (fun v : E3 => (v i : ℂ)) (h z))

theorem Vec.sub (p : Vec b a n A) (q : Vec b a n B) : Vec b a n (A-B) := by
  intro i
  apply ((p i).sub (q i)).eq
  exact Eventually.of_forall fun _ _ => by simp [cn]

theorem Vec.add (p : Vec b a n A) (q : Vec b a n B) : Vec b a n (A+B) := by
  intro i
  apply ((p i).add (q i)).eq
  exact Eventually.of_forall fun _ _ => by simp [cn]

theorem Vec.smul (p : Vec b a n A) (s : Sm b f) : Vec b a n (fun z => f • A z) := by
  intro i
  apply ((p i).mul s.complex).eq
  exact Eventually.of_forall fun _ _ => by simp [cn,liftR,fixed]

theorem Order.smul {t : R} (p : Order b a n (rc t)) (s : Sm b X) :
    Vec b a n (fun z => t z • X) := by
  intro i
  apply (p.mul (s.coord i).complex).eq
  exact Eventually.of_forall fun _ _ => by simp [cn,liftR,fixed,rc,mul_comm]

theorem Vec.dot (p : Vec b a n A) (s : Sm b X) :
    Order b a n (rc fun z => CoreZero.dot X (A z)) := by
  have q i := (p i).mul (s.coord i).complex
  apply (((q 0).add (q 1)).add (q 2)).eq
  exact Eventually.of_forall fun _ _ => by simp [cn,liftR,fixed,rc,CoreZero.dot,inner_eq_coords]

theorem Vec.apply {E : E3 → E3 →L[ℝ] E3} (p : Vec b a n A) (s : Sm b E) :
    Vec b a n (fun z x => E x (A z x)) := by
  have q (i) := (Order.smul (t := fun z x => A z x i) (p i)
    (X := fun x => E x (unit i x)) (s.mono fun _ h => h.clm_apply contDiffAt_const))
  apply (((q 0).add (q 1)).add (q 2)).eq
  refine Eventually.of_forall fun x z => ?_
  conv_rhs => dsimp only; rw [E3.eq_sum_single (A z x),map_add,map_add,map_smul,map_smul,map_smul]
  rfl

theorem Vec.act (p : Vec b a n A) (s : Inputs b a) (d : VSm b A) (x : Sm b X) :
    Vec b a (n+1) (move X A) := by
  intro i
  apply ((p i).dir s x).eq
  filter_upwards [d] with y hx z
  have c : DifferentiableAt ℝ (comp (A z) i) y :=
    (contDiffAt_euclidean.mp (hx z) i).differentiableAt (by simp)
  change fderiv ℝ (liftR (comp (A z) i)) y (X y) = ↑(fderiv ℝ (A z) y (X y) i)
  rw [dir_lift c]
  exact congrArg Complex.ofReal (fderiv_component ((hx z).differentiableAt (by simp)) i _)

theorem aLeft (b : Background) (a : Pair) : Vec b a 0 a.1 :=
  fun i => Order.jet [] (.inl i) le_rfl
theorem aRight (b : Background) (a : Pair) : Vec b a 0 a.2 :=
  fun i => Order.jet [] (.inr i) le_rfl

theorem Sm.dot (p : Sm b X) (q : Sm b Y) : Sm b (CoreZero.dot X Y) :=
  (p.and q).mono fun _ t => t.1.inner ℝ t.2

theorem Sm.rmul {g : RF} (p : Sm b f) (q : Sm b g) : Sm b (f*g) :=
  (p.and q).mono fun _ t => t.1.mul t.2

theorem Sm.scale (p : Sm b f) (q : Sm b Y) : Sm b (f • Y) :=
  (p.and q).mono fun _ t => t.1.smul t.2

theorem Sm.cross (p : Sm b X) (q : Sm b Y) : Sm b (fun x => QS.cross (X x) (Y x)) := by
  filter_upwards [p,q] with x px qx
  simp_rw [← Frame.sk_eq]
  exact (Frame.sk.contDiff.contDiffAt.comp x px).clm_apply qx

end
end QS.CoreZero.Elim
