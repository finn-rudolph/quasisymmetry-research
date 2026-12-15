module

public import QS.Proofs.AlgFastBranchEquilibrium
public import QS.Proofs.AlgFastBranchTransfer
import Mathlib.Tactic.Ring

/-! The boundary differential equation of X158, §3 with a power
of 1+t included to clear the signed jet denominators. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} (u : Signed w)

def factor (m : ℕ) := (1+u.t₀)^m * u.ℓ * u.y₀ * u.c₀^5
def multiplier (m : ℕ) := 7*u.a₀-5*u.b₀*u.t₀-m*u.b₀*(u.t₀-1)

private theorem power {A : Type} [CommRing A] [Algebra ℂ A]
    (D : Derivation ℂ A A) {a b : A} (h : D a = b*a) (m : ℕ) :
    D (a^m) = m*b*a^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ,D.leibniz,smul_eq_mul,smul_eq_mul,ih,h,Nat.cast_succ]
    ring

variable {u}

theorem Regular.diff_factor (h : u.Regular) (m : ℕ) :
    h.δ (u.factor m) = -u.multiplier m * u.factor m := by
  have ht : h.δ (1+u.t₀) = (u.b₀*(u.t₀-1))*(1+u.t₀) := by
    rw [map_add,h.δ.map_one_eq_zero,h.dt]; ring
  unfold factor multiplier
  rw [h.δ.leibniz,h.δ.leibniz,h.δ.leibniz,power (A := u.horizon) h.δ ht m,power (A := u.horizon) h.δ h.dc 5,h.dl,h.dy]
  simp only [smul_eq_mul,rate₀,Nat.cast_ofNat]
  ring

/-- The polynomial lift has to agree with the original residual,
including all row subtractions. -/
def Lifted (u : Signed w) (N : Germ) (m : ℕ) (F : u.horizon) : Prop :=
  F.val = (u.factor m).val*N

def Equation (h : u.Regular) (P : Ideal u.horizon) (N : Germ) : Prop :=
  ∃ m : ℕ, ∃ F : u.horizon, u.Lifted N m F ∧ h.δ F + u.multiplier m * F ∈ P

theorem Section.equation {h : u.Regular} {P : Ideal u.horizon} {N : Germ}
    (s : Section h.δ P) (hv : PoleBound N) {m : ℕ} {F : u.horizon} (hl : u.Lifted N m F) :
    Equation h P N := by
  let _ := s.prime
  let χ : u.horizon →ₐ[ℂ] (u.horizon ⧸ P) := Ideal.Quotient.mkₐ ℂ P
  have he := transfer (A := u.horizon) hv h.δ u.c₀ (u.factor m) (u.multiplier m) F
    (fun a => w.apply a.val) (h.diff_factor m) hl χ
    (Ideal.Quotient.eq_zero_iff_mem.mpr s.c)
  refine ⟨m,F,hl,Ideal.Quotient.eq_zero_iff_mem.mp ?_⟩
  change χ (_ + _ * _) = 0
  rw [map_add,map_mul]
  exact he

end

end QS.ParticularAlg.Fast.Branch.Signed
