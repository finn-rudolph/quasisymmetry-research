module

public import QS.Proofs.GermPoleFaceCheck

@[expose] public section
namespace QS.GermPole
variable {K : Type*} [Field K] [CharZero K]

theorem scale_iff {a b c : K} (h : a = c*b) (hc : c ≠ 0) : a = 0 ↔ b = 0 :=
  by rw [h, mul_eq_zero]; exact or_iff_right hc

def RegularResult (p : Point K) : Prop :=
  (p.q = 0 ∧ p.X ^ 2 - p.param 1 = 0 ∧ (p.L-p.X)*(p.L-2*p.X)^2 = 0) ∨
  (p.q = 1 ∧ p.X ^ 2 - p.param 1 = 0 ∧ (p.L-2*p.X)*(3*p.L-4*p.X) = 0 ∧
    (p.L-2*p.X)*(p.P^2-4) = 0)

def MeanResult (p : Point K) : Prop := p.m = -1 ∧ p.X - 2 * p.param 1 * p.L = 0

def PolarResult (p : Point K) : Prop :=
  (p.m = 1 ∧ p.q = 0 ∧ p.L+2*p.X = 0 ∧ (9*p.X^2+1)*(583*p.X^2-5) = 0) ∨
  (p.m = 1 ∧ p.q = 1 ∧ p.L+2*p.X = 0 ∧ 57904*p.X^2+3711 = 0 ∧
    14476*p.P^2+119795 = 0) ∨
  (p.m > 1 ∧ p.q = p.m ∧ (p.m:K)*p.L+2*p.X = 0 ∧ p.P^2-(2*p.X-p.L)^2 = 0)

end QS.GermPole
