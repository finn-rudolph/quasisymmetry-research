module

public import QS.Lib.CurveNoPoleIICompact
public import QS.Proofs.CurveNoPoleIIElimination
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open Cert
noncomputable section

def shifted (k : ℕ) (p : Elim) : Elim :=
  p.map fun t => (t.1,[t.2.headD 0 + k])

private theorem shifted_value (x : ℕ → ℂ) (k : ℕ) (p : Elim)
    (hp : p.all (fun t => t.2.length == 1) = true) :
    elimEval x (shifted k p) = x 0 ^ k * elimEval (fun _ => x 0) p := by
  induction p with
  | nil => simp [shifted,elimEval]
  | cons t p ih =>
    obtain ⟨c,es⟩ := t
    obtain ⟨ht,hs⟩ := Bool.and_eq_true_iff.mp hp
    have hlen : es.length = 1 := beq_iff_eq.mp ht
    obtain ⟨n,rfl⟩ := List.length_eq_one_iff.mp hlen
    change (c:ℂ)*emono x [n+k] + elimEval x (shifted k p) =
      x 0 ^ k * ((c:ℂ)*emono (fun _ => x 0) [n] + elimEval (fun _ => x 0) p)
    rw [ih hs]
    simp only [emono,List.zipIdx_cons',List.zipIdx_nil,List.map_nil,List.map_cons,List.prod_cons,
      List.prod_nil,mul_one,pow_add]
    ring

/-- Transport a zero of a stored descending eliminant into its ascending gcd operand,
after removing a known nonzero power of the surviving variable. -/
theorem terminal_root (x : ℕ → ℂ) (j k : ℕ) (e p : Elim)
    (hc : e.reverse = shifted k p) (hu : p.all (fun t => t.2.length == 1) = true)
    (hn : x j ^ k ≠ 0) (hz : elimEval (projectPoint x [j]) e = 0) :
    elimEval (fun _ => x j) p = 0 := by
  have h := shifted_value (projectPoint x [j]) k p hu
  rw [← hc] at h
  have hv : elimEval (projectPoint x [j]) e.reverse = elimEval (projectPoint x [j]) e := by
    simp [elimEval,List.map_reverse]
  rw [hv,hz] at h
  exact (mul_eq_zero.mp h.symm).resolve_left hn

end
end QS.CurveNoPoleIIProof
