module

public import QS.Proofs.AlgFastBranchSolve
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Extract the required tangent equations before choosing any
closed point over J. All product reductions take place modulo J². -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

private theorem cancel {R : Type} [CommRing R] [Algebra ℂ R] (n : ℕ) (hn : n ≠ 0)
    {x : R} (h : (n:R)*x = 0) : x = 0 := by
  have he : (n:ℂ) • x = 0 := by rw [Algebra.smul_def,map_natCast,h]
  exact (smul_eq_zero.mp he).resolve_left (Nat.cast_ne_zero.mpr hn)

variable {w : Polar} (u : Signed w)

def q := Ideal.Quotient.mkₐ ℂ (u.coords.J^2)
def q₀ := Ideal.Quotient.mkₐ ℂ u.coords.J

theorem q_eq {x : u.ring} : u.q x = 0 ↔ x ∈ u.coords.J^2 := Ideal.Quotient.eq_zero_iff_mem
theorem q₀_eq {x : u.ring} : u.q₀ x = 0 ↔ x ∈ u.coords.J := Ideal.Quotient.eq_zero_iff_mem

theorem q_sub (x y : u.ring) : u.q (x-y) = u.q x-u.q y := map_sub u.q x y
theorem q₀_sub (x y : u.ring) : u.q₀ (x-y) = u.q₀ x-u.q₀ y := map_sub u.q₀ x y

theorem q_neg (x : u.ring) : u.q (-x) = -u.q x := map_neg u.q x
theorem q₀_neg (x : u.ring) : u.q₀ (-x) = -u.q₀ x := map_neg u.q₀ x

theorem prod {x y : u.ring} (hx : x ∈ u.coords.J) (hy : y ∈ u.coords.J) :
    u.q x*u.q y = 0 := by
  rw [← map_mul,u.q_eq,_root_.sq]
  exact Ideal.mul_mem_mul hx hy

theorem square {x : u.ring} (hx : x ∈ u.coords.J) : u.q x^2 = 0 := by
  rw [_root_.sq (u.q x),u.prod hx hx]

theorem first_l : u.q u.l = u.q u.A := by
  rw [l,u.q_sub,map_mul,u.prod u.bu u.vu,sub_zero]

theorem first_k : u.q u.k₂ = u.q u.Y := by
  rw [k₂,map_mul,map_add,map_one,map_pow,u.square u.vu,add_zero,mul_one]

def deltaA (e : u.ring) := e-u.l*u.A

theorem first_a {e : u.ring} (h : u.radial e ∈ u.coords.J^2) :
    4*u.deltaA e + (8*u.X+12*(u.A-1)+(u.Y+4)) ∈ u.coords.J^2 := by
  have he := u.q_eq.mpr h
  have h₁ := u.prod u.yu u.au
  have h₂ := u.prod u.yu u.xu
  have h₃ := u.prod u.xu u.au
  have h₄ := u.square u.au
  rw [← u.q_eq]
  apply cancel 2 (by decide)
  simp only [radial,Tests.radial,deltaA,map_mul,u.q_sub,map_add,map_pow,map_ofNat,map_one,
    u.first_l,u.first_k,u.square u.vu,u.square u.bu] at he h₁ h₂ h₃ h₄ ⊢
  linear_combination he - 2*h₁ + 6*h₂ + 4*h₃ - 24*h₄

theorem e_at_F {e : u.ring} (h : u.radial e ∈ u.coords.J^2) : u.q₀ e = 1 := by
  have he := u.q₀_eq.mpr (Ideal.pow_le_self (by decide : 2 ≠ 0) h)
  have ha := sub_eq_zero.mp (show u.q₀ u.A-1 = 0 by
    rw [← map_one u.q₀,← u.q₀_sub,u.q₀_eq]; exact u.au)
  have hy := u.q₀_eq.mpr u.yu
  rw [map_add,map_ofNat] at hy
  simp only [radial,Tests.radial,k₂,l,map_add,u.q₀_sub,map_pow,map_one,map_mul,map_ofNat,ha,
    u.q₀_eq.mpr u.xu,u.q₀_eq.mpr u.vu,u.q₀_eq.mpr u.bu] at he
  rw [← sub_eq_zero]
  apply cancel 8 (by decide)
  linear_combination he - 2*hy

private theorem reduce {x y z : u.ring} (hx : x ∈ u.coords.J) (hy : u.q₀ y = u.q₀ z) :
    u.q x*u.q y = u.q x*u.q z := by
  rw [← sub_eq_zero,← mul_sub,← u.q_sub]
  apply u.prod hx
  rw [← u.q₀_eq,u.q₀_sub,hy,sub_self]

private theorem reduce' {x y z : u.ring} (hx : x ∈ u.coords.J) (hy : u.q₀ y = u.q₀ z) :
    u.q y*u.q x = u.q z*u.q x := by
  rw [mul_comm, u.reduce hx hy,mul_comm]

private theorem c_first {e f : u.ring} (he : u.q₀ e = 1) :
    u.q (f+3*e*u.β+3*u.A*u.σ+3*u.A^2*u.β-u.β^3) =
      u.q f+6*u.q u.β+3*u.q u.σ := by
  have ha : u.q₀ u.A = u.q₀ 1 := by rw [← sub_eq_zero,← u.q₀_sub,u.q₀_eq]; exact u.au
  have he' : u.q₀ e = u.q₀ 1 := he.trans (map_one _).symm
  have h₂ : u.q₀ (u.A^2) = u.q₀ 1 := by rw [map_pow,ha,map_one,one_pow]
  rw [u.q_sub,map_add,map_add,map_add,map_mul,map_mul,map_mul,map_mul,map_mul,map_mul,
    map_pow u.q u.β,show u.q u.β^3 = u.q u.β^2*u.q u.β from pow_succ _ 2,u.square u.bu,zero_mul]
  have h₂' := u.reduce' u.bu h₂
  rw [map_pow] at h₂'
  rw [map_pow,mul_assoc,u.reduce' u.bu he',mul_assoc,u.reduce' u.su ha,
    mul_assoc,h₂',map_one,map_ofNat]
  ring


-- Four reductions and the polynomial identity on the signed ring.
set_option maxHeartbeats 600000 in
private theorem angular_jet {k l p v m t e z : u.ring}
    (hv : v ∈ u.coords.J) (hm : m ∈ u.coords.J) (ht : t ∈ u.coords.J)
    (hz : z ∈ u.coords.J) (hk : u.q₀ k = -4) (hl : u.q₀ l = 1) (hp : u.q₀ p = 2) :
    u.q (Tests.angular k l p v m t e z) =
      -24*u.q e - 144*u.q v - 48*u.q m - 48*u.q t := by
  let a := k*48*(1+l)-192*l+144*(l^2+p)
  let b := k*12-48*l+24*p
  let c := -(k*6)-48-24*l
  let d := k*l-8*l+4*(l^2+p)
  have ha : u.q₀ a = u.q₀ (-144) := by
    simp only [a,u.q₀_sub,map_add,map_mul,map_pow,map_ofNat,u.q₀_neg,map_one,hk,hl,hp]
    ring
  have hb : u.q₀ b = u.q₀ (-48) := by
    simp only [b,u.q₀_sub,map_add,map_mul,map_pow,map_ofNat,u.q₀_neg,map_one,hk,hl,hp]
    ring
  have hc : u.q₀ c = u.q₀ (-48) := by
    simp only [c,u.q₀_sub,map_add,map_mul,map_pow,map_ofNat,u.q₀_neg,map_one,hk,hl,hp]
    ring
  have hd : u.q₀ d = u.q₀ 0 := by
    simp only [d,u.q₀_sub,map_add,map_mul,map_pow,map_ofNat,map_zero,hk,hl,hp]
    ring
  have id : Tests.angular k l p v m t e z =
      -24*(1+v^2)*e + v*a + m*b + t*c + z*d := by
    unfold Tests.angular a b c d
    ring
  rw [id,map_add,map_add,map_add,map_add,map_mul,map_mul,map_mul,map_mul,map_mul,map_mul,
    u.reduce hv ha,u.reduce hm hb,u.reduce ht hc,u.reduce hz hd]
  simp only [map_mul,map_add,map_pow,map_ofNat,u.q_neg,map_one,map_zero,u.square hv]
  ring

theorem first_s {e f z : u.ring} (he : u.q₀ e = 1) (hz : z ∈ u.coords.J)
    (h : u.angular e f z ∈ u.coords.J^2) :
    f-2*u.l*u.σ + (12*u.v+12*u.β+7*u.σ) ∈ u.coords.J^2 := by
  let H := e+u.A^2-u.β^2
  let N := u.σ+2*u.A*u.β
  have ha : u.q₀ u.A = 1 := by
    rw [← map_one u.q₀,← sub_eq_zero,← u.q₀_sub,u.q₀_eq]; exact u.au
  have hy := u.q₀_eq.mpr u.yu
  rw [map_add,map_ofNat] at hy
  have hk : u.q₀ u.k₂ = -4 := by
    rw [k₂,map_mul,map_add,map_one,map_pow,u.q₀_eq.mpr u.vu]
    linear_combination hy
  have hl : u.q₀ u.l = 1 := by rw [l,u.q₀_sub,map_mul,u.q₀_eq.mpr u.vu,mul_zero,sub_zero,ha]
  have hh : u.q₀ H = 2 := by
    rw [u.q₀_sub,map_add,map_pow,map_pow,he,ha,u.q₀_eq.mpr u.bu]
    ring
  have hp : u.q₀ (H-N*u.v) = 2 := by
    rw [u.q₀_sub,map_mul,u.q₀_eq.mpr u.vu,mul_zero,sub_zero,hh]
  have ht : H*u.v+N ∈ u.coords.J :=
    add_mem (Ideal.mul_mem_left _ _ u.vu) (add_mem u.su (Ideal.mul_mem_left _ _ u.bu))
  have hc := u.q_eq.mpr h
  unfold angular at hc
  rw [u.angular_jet u.vu u.mu ht hz hk hl hp,u.c_first he] at hc
  have ha' := ha.trans (map_one u.q₀).symm
  have hh' := hh.trans (map_ofNat u.q₀ 2).symm
  change -24*_-144*_ - 48*u.q (u.A*u.v+u.β) - 48*u.q (H*u.v+(u.σ+2*u.A*u.β)) = 0 at hc
  simp only [map_add,map_mul,u.reduce' u.vu ha',u.reduce' u.vu hh',map_one,map_ofNat] at hc
  rw [mul_assoc (2:_) (u.q u.A),u.reduce' u.bu ha',map_one] at hc
  rw [← u.q_eq]
  apply cancel 24 (by decide)
  simp only [u.q_sub,map_mul,map_add,map_ofNat]
  rw [mul_assoc (2:_) (u.q u.l),u.reduce' u.su (hl.trans (map_one u.q₀).symm),map_one]
  linear_combination -hc

end

end QS.ParticularAlg.Fast.Branch.Signed
