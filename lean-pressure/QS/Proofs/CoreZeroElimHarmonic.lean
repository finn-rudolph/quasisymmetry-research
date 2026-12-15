module

public import QS.Proofs.CoreZeroElimTransfer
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

/-! Division by Δ is a telescoping sum of adjacent monomial exchanges. There is always a spare Z in the tested slot. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u v : F} {j h i k m n : ℕ}

def lapZ (b : Background) (u : F) :=
  op (zo b) (op (zo b) u) - op (zo b) (op (yo b) u)

def Adjacent (b : Background) (P : F → Prop) (j h i : ℕ) (u : F) :=
  ∀ (m n : ℕ), m+2+n = j → m+2 ≤ i → n < h →
    P (readout (powers b (m+2) n) u - readout (powers b (m+1) (n+1)) u)

theorem Adjacent.all (e : Adjacent b P j h i u) (c : Closed b P) (a : h < j)
    (d : m+n = j) (y : m ≤ i) (z : n ≤ h) :
    P (readout (powers b m n) u - readout (powers b (j-h) h) u) := by
  generalize eq : h-n = l
  induction l generalizing m n with
  | zero =>
    rw [show n = h by omega,show m = j-h by omega,sub_self]
    exact c.zero
  | succ l ih =>
    obtain ⟨r,rfl⟩ : ∃ r, m = r+2 := ⟨m-2,by omega⟩
    exact c.chain (e r n d y (by omega))
      (ih (m := r+1) (n := n+1) (by omega) (by omega) (by omega) (by omega))

theorem sig_probe (b : Background) (a : 15 ≤ j) (w : j ≤ 17) (p : j-7 ≤ h) (q : j-8 ≤ i) :
    Probe b j 0 h i 10 (sig b j) := by
  have g : ∀ r : Slot → Prop, r (zo b) → r (yo b) → r (basis (N b)) → ∀ x ∈ sig b j, r x := by
    intro r l u f x hx
    simp only [sig,List.mem_append,List.mem_replicate] at hx
    rcases hx with ⟨_,rfl⟩|⟨_,rfl⟩|⟨_,rfl⟩
    · exact l
    · exact u
    exact f
  have len : (sig b j).length = j := by simp [sig]; omega
  refine ⟨⟨⟨g _ ((Good.z b).up (by decide)) ((Good.y b).up (by decide))
    (.real ((rotN b).up (by decide))),?_,?_⟩,le_rfl,by omega,by omega⟩,
    g _ (.inl rfl) (.inr (.inl rfl)) (.inr (.inr rfl)),by omega⟩
  · have k (r : Word) (n : ℕ) : miss (zo b) (List.replicate n (zo b) ++ r) = miss (zo b) r := by
      induction n with
      | zero => rfl
      | succ n ih => simp [List.replicate_succ,miss,ih]
    rw [sig,k]
    apply (miss_le ..).trans
    simp only [List.length_append,List.length_replicate]
    omega
  have k (r : Word) (n : ℕ) :
      miss (yo b) (List.replicate n (zo b) ++ r) = miss (yo b) r + n := by
    induction n with
    | zero => rfl
    | succ n ih => simp [List.replicate_succ,miss,ih,zo_ne b,Nat.add_assoc]
  have g (r : Word) (n : ℕ) : miss (yo b) (List.replicate n (yo b) ++ r) = miss (yo b) r := by
    induction n with
    | zero => rfl
    | succ n ih => simp [List.replicate_succ,miss,ih]
  rw [sig,k,g]
  have x := miss_le (yo b) (List.replicate (j-15) (basis (N b)))
  rw [List.length_replicate] at x
  omega

theorem Adjacent.rep (e : Adjacent b P j h i u) (c : Closed b P)
    (t : Paid b P (j-1) 0 h i u) (a : h < j)
    (s : Probe b j 0 h i 10 (sig b j)) :
    Rep b P j 0 h i u (pick b j u) := by
  have r := powers_rep c t (fun _ _ d y z => e.all c a d y z)
  apply r.change c
  simpa only [neg_sub,pick,readout] using c.neg (r.eval s)

theorem lapZ_lead {l : Word} (c : Closed b P)
    (t : Paid b P (j-1) 0 (h+2) (i+2) u) (s : Test b j 2 h i k l) :
    P (fr l (lapZ b u) -
       (fr (zo b::zo b::l) u - fr (yo b::zo b::l) u)) := by
  have z := (Good.z b).up (by decide : 2 ≤ 10)
  have y := (Good.y b).up (by decide : 2 ≤ 10)
  have r := s.cons (z.up s.start)
  have m (a : Slot) (g : Good b 10 a) :=
    c.chain ((t.op c g).op_lead c s z) (t.op_lead c r g)
  have q := fr_sub (((t.op c z).op c z).order.sm (input _)) (((t.op c y).op c z).order.sm (input _)) l
  unfold lapZ
  apply c.eq _ (q.symm.sub (Same.refl _))
  rw [sub_sub_sub_comm]
  exact c.sub (m _ z) (m _ y)

theorem adjacent (c : Closed b P) (w : j ≤ 17)
    (t : Paid b P (j-1) 0 (h-1+2) (i-2+2) u)
    (e : ∀ {l}, Probe b j 2 (h-1) (i-2) 10 l → P (readout l (lapZ b u))) :
    Adjacent b P j h i u := by
  intro m n d y z
  have s := powers_probe (b := b) (m := m) (n := n) (d := 2) (j := j)
    (i := i-2) (h := h-1) (by omega) (by omega) (by omega) w
  have k := c.forward (lapZ_lead c t s.toTest) (c.unread (e s))
  rw [powers_z,powers_z]
  have p := powers_y b (m+1) n
  rw [powers_z b m n] at p
  apply c.eq _ ((Same.refl _).sub ((readout_perm (t.order.sm (input _)) p).symm))
  unfold readout
  exact c.scale k (factor_nat b)

end
end QS.CoreZero.Elim
