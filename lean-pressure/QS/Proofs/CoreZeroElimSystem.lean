module

public import QS.Proofs.CoreZeroElimRemoval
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

/-! The physical transverse block and the unprolonged MHD equations (49)–(51). -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def xx (u : F) := act (N b) u
def yy (u : F) := act (L b) u
def dd (u : F) := act b.B u

def nn := liftR (dot (N b) (D (N b) b.B))
def nl := liftR (dot (N b) (D (L b) b.B))
def ln := liftR (dot (L b) (D (N b) b.B))
def ll := liftR (dot (L b) (D (L b) b.B))

def vel (v w : F) := fixed (nn b) * xx b v + fixed (nl b) * xx b w +
  fixed (ln b) * yy b v + fixed (ll b) * yy b w

def stress (u : F) := vel b (xx b u) (yy b u)
def lam := shear b.B

def U (j : ℕ) := pick b j (phi b)
def Vj (j : ℕ) := pick b j b.projected

theorem nnn : Natural b 3 (nn b) :=
  ((rotN b).up (by decide : 2 ≤ 3)).dot ((rotN b).dir ((rotB b).up (by decide)) (by decide))
theorem nnl : Natural b 3 (nl b) :=
  ((rotN b).up (by decide : 2 ≤ 3)).dot ((rotL b).dir ((rotB b).up (by decide)) (by decide))
theorem nln : Natural b 3 (ln b) :=
  ((rotL b).up (by decide : 2 ≤ 3)).dot ((rotN b).dir ((rotB b).up (by decide)) (by decide))
theorem nll : Natural b 3 (ll b) :=
  ((rotL b).up (by decide : 2 ≤ 3)).dot ((rotL b).dir ((rotB b).up (by decide)) (by decide))

theorem stress_factor :
    fixed (nn b) + fixed (nl b)*fixed ii + fixed (ln b)*fixed ii +
      fixed (ll b)*fixed ii*fixed ii = fixed (lam b) := by
  funext z x
  simp only [nn,nl,ln,ll,lam,shear_eq,liftR,ii,fixed,Pi.mul_apply,Pi.add_apply,
    Complex.ofReal_add,Complex.ofReal_sub,mul_assoc,Complex.I_mul_I]
  ring

/-- Transport and divergence, then the two Laplacian relations.
All equations are on the full tube, with coefficients common to all z. -/
structure System : Prop where
  magU : Lin b 10 0 (dd b (phi b))
  magZ : Lin b 10 0 (dd b (psi b))
  magV : Lin b 10 0 (dd b b.projected + xx b (phi b))
  magW : Lin b 10 0 (dd b (eta b) + yy b (phi b))
  divU : Lin b 10 0 (op (yo b) (psi b) - fixed (ii*(c b)⁻¹)*xx b (phi b))
  divV : Lin b 10 0 (op (yo b) (eta b) - fixed ii*xx b b.projected)
  lapU : Lin b 10 1 (lapZ b (phi b))
  lapD : Lin b 10 1 (lapZ b (dd b (phi b)) - stress b (phi b))
  d : ∃ a g, Natural b 10 a ∧ Natural b 10 g ∧
    Same b (dd b (phi b)) (fixed (c b)*b.projected + fixed a*phi b + fixed g*psi b)

variable {b} {j d h i : ℕ} {P : F → Prop} {u v w r : F}

theorem Rep.vel (p : Rep b P j d (h+1) (i+1) v r)
    (q : Rep b P j d (h+1) (i+1) w (fixed ii*r)) (a : Closed b P) :
    Rep b P j (d+1) h i (vel b v w) (fixed (lam b)*r) := by
  have m := ((((p.normal a).mul a ((nnn b).up (by decide))).add a
    ((q.normal a).mul a ((nnl b).up (by decide)))).add a
      ((p.side a).mul a ((nln b).up (by decide)))).add a
        ((q.side a).mul a ((nll b).up (by decide)))
  rw [← stress_factor]
  convert m using 1 <;> first | rfl | ring

theorem Rep.stress (p : Rep b P j d (h+2) (i+2) u r) (a : Closed b P) :
    Rep b P j (d+2) h i (stress b u) (fixed (lam b)*r) :=
  (p.normal a).vel (p.side a) a

end
end QS.CoreZero.Elim
