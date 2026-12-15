module

public import QS.Proofs.AlgFastBranchSlots
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Solve the two affine equations in succession on the actual
coordinate ring. The pivots are a nonzero scalar times 1+v², with
inverse supplied by the norm identity. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

open Symbols RowLift Cert

noncomputable section

variable {w : Polar} (u : Signed w)

def radial (e : u.ring) :=
  Tests.radial u.k₂ u.X u.l (e+u.A^2-u.β^2) u.v

def angular (e f z : u.ring) :=
  let H := e+u.A^2-u.β^2
  let N := u.σ+2*u.A*u.β
  Tests.angular u.k₂ u.l (H-N*u.v) u.v u.m (H*u.v+N)
    (f+3*e*u.β+3*u.A*u.σ+3*u.A^2*u.β-u.β^3) z

theorem radial_val (e : u.ring) :
    (u.radial e).val = Tests.radial w.coef w.x w.L (e.val+w.a^2-w.B^2) w.v := by
  unfold radial
  simp only [Tests.radial,Subalgebra.coe_add,Subalgebra.coe_sub,Subalgebra.coe_mul,
    Subalgebra.coe_pow,u.k_val,u.l_val,u.v_val,u.β_val]
  rfl

theorem angular_val {e : u.ring} (he : e.val = w.e) (f z : u.ring) :
    (u.angular e f z).val = Tests.angular w.coef w.L w.P w.v w.M w.U
      (f.val+3*w.e*w.B+3*w.a*w.S+3*w.a^2*w.B-w.B^3) z.val := by
  unfold angular
  simp only [Tests.angular,Subalgebra.coe_add,Subalgebra.coe_sub,Subalgebra.coe_mul,
    Subalgebra.coe_neg,Subalgebra.coe_pow,u.k_val,u.l_val,u.v_val,u.β_val,u.m_val,u.σ_val,he]
  rfl

private theorem solve {x : Germ} (n : ℕ) (hn : n ≠ 0) (b : u.ring)
    (h : (n:Germ)*(1+w.v^2)*x = b.val) : ∃ a : u.ring, a.val = x := by
  let a := algebraMap ℂ u.ring (n:ℂ)⁻¹*(u.R^2*u.Y)*b
  have he : (u.R^2*u.Y).val * (1+w.v^2) = 1 := by
    change (w.r^2*w.Y)*(1+w.v^2) = 1
    rw [mul_assoc,w.rq u.hp]
  have hc : algebraMap ℂ Germ (n:ℂ)⁻¹ * (n:Germ) = 1 := by
    rw [← map_natCast (algebraMap ℂ Germ) n,← map_mul,
      inv_mul_cancel₀ (Nat.cast_ne_zero.mpr hn),map_one]
  refine ⟨a,?_⟩
  change (algebraMap ℂ Germ (n:ℂ)⁻¹ * (u.R^2*u.Y).val) * b.val = x
  rw [← h,← mul_assoc,mul_mul_mul_comm,hc,he,one_mul,one_mul]

/-- Pass the polynomial identity through the filter while its
polynomial and input are abstract. This avoids normalizing the
entire pressure row in the kernel. -/
private theorem clearRest {p : CPoly} {L : List ℕ} {n : ℕ} {x : ℕ → Germ}
    {y z : Germ} (hp : Filtered.fits Tests.weight Tests.vanish n 2 p = true)
    (hl : suppOk L 39 (orAll p) = true)
    (hs : ∀ i ∈ L, Filtered u.coords.J u.C (Tests.weight i) (Tests.vanish i) (x i))
    (he : Cert.eval x p = -y) (hz : w.c^n*y = z) :
    ∃ r ∈ u.coords.J^2, (r : u.ring).val = -z := by
  obtain ⟨r,hr,hh⟩ := Filtered.eval u.cu hp hl hs
  refine ⟨r,hr,?_⟩
  change r.val = w.c^n * Cert.eval x p at hh
  rw [hh,he,← hz]
  ring

theorem radial_solution (hn : w.n ∈ u.ring) (d : ℕ → ℂ)
    (h : Cert.eval (w.input d) jet_Q2_0 = 0) :
    ∃ e : u.ring, e.val = w.e ∧ u.radial e ∈ u.coords.J^2 := by
  obtain ⟨r,hr,he⟩ := u.clearRest Tests.q_fits Tests.q_slots (u.base_slots hn d)
    (Tests.split_q _ h) (w.q_scaled u.hp d)
  have hlin : (8:Germ)*(1+w.v^2)*w.e = (-r - u.radial 0).val := by
    rw [Subalgebra.coe_sub,Subalgebra.coe_neg,u.radial_val,Subalgebra.coe_zero,he]
    unfold Tests.radial Polar.H
    ring
  obtain ⟨e,he'⟩ := u.solve 8 (by decide) (-r-u.radial 0) (by push_cast; exact hlin)
  refine ⟨e,he',?_⟩
  have hh : u.radial e = -r := by
    apply Subtype.ext
    rw [u.radial_val,he',Subalgebra.coe_neg,he]
    unfold Polar.H
    ring
  rw [hh]
  exact neg_mem hr

theorem profile (d : ℕ → ℂ) :
    ∃ z ∈ u.coords.J, (z : u.ring).val = w.c * Tests.profile (w.input d) := by
  let b := algebraMap ℂ u.ring (Tests.profile d)
  refine ⟨u.C*b,Ideal.mul_mem_right _ _ u.cu,?_⟩
  change w.c * algebraMap ℂ Germ _ = _
  unfold Tests.profile
  rw [map_add,map_mul,map_ofNat,map_mul,map_add,map_mul,map_mul,map_ofNat,map_ofNat]
  rfl

theorem angular_solution (hn : w.n ∈ u.ring) (d : ℕ → ℂ)
    (h : Cert.eval (w.input d) angularRow = 0) {e : u.ring} (he : e.val = w.e) :
    ∃ f : u.ring, f.val = w.f ∧ ∃ z ∈ u.coords.J, u.angular e f z ∈ u.coords.J^2 := by
  obtain ⟨r,hr,hh⟩ := u.clearRest Tests.c_fits Tests.c_slots (u.higher_slots hn d he)
    (Tests.split_c _ h) (w.c_scaled u.hp d)
  obtain ⟨z,hz,he'⟩ := u.profile d
  have hlin : (24:Germ)*(1+w.v^2)*w.f = (r + u.angular e 0 z).val := by
    rw [Subalgebra.coe_add,u.angular_val he,Subalgebra.coe_zero,hh,he']
    unfold Tests.angular Polar.crossTerm
    ring
  obtain ⟨f,hf⟩ := u.solve 24 (by decide) (r+u.angular e 0 z) (by push_cast; exact hlin)
  refine ⟨f,hf,z,hz,?_⟩
  have ha : u.angular e f z = -r := by
    apply Subtype.ext
    rw [u.angular_val he,hf,he',Subalgebra.coe_neg,hh]
    unfold Polar.crossTerm
    ring
  rw [ha]
  exact neg_mem hr

end

end QS.ParticularAlg.Fast.Branch.Signed
