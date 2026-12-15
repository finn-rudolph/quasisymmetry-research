module

public import QS.Proofs.AlgFastBranchFirst
public import QS.Proofs.AlgFastBranchConstruction
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The polar field on the p chart is regular at all nine
generators. It has exactly the required linearization at F. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

open Pressure

noncomputable section

variable {w : Polar} (u : Signed w)

def deltaX (n : u.ring) :=
  u.X^2 + u.C^2*(-(u.C*u.R)^4*n^2+n^2) + 2*(u.C*u.R)^2*n*(u.C*u.v)-u.l*u.X

theorem Xval (n : u.ring) (hn : n.val = w.n) : (u.deltaX n).val = w.D w.x := by
  simp only [deltaX,Subalgebra.coe_sub,Subalgebra.coe_add,Subalgebra.coe_mul,
    Subalgebra.coe_neg,Subalgebra.coe_pow,hn,u.v_val,u.l_val]
  rw [Polar.x,w.D.leibniz,smul_eq_mul,smul_eq_mul,w.dc u.hp,w.apply w.X,w.dx,Tilt.W,u.ik]
  change (w.X*w.c)^2 + w.c^2*(-(w.c*w.r)^4*w.n^2+w.n^2) +
    2*(w.c*w.r)^2*w.n*(w.c*w.v) - w.L*(w.X*w.c) = _
  unfold Polar.L Polar.v
  ring

theorem first_x (n : u.ring) : u.deltaX n + u.X ∈ u.coords.J^2 := by
  have he := u.prod u.au u.xu
  rw [u.q_sub,map_one] at he
  rw [← u.q_eq]
  simp only [deltaX,map_add,u.q_sub,map_mul,map_pow,u.q_neg,map_ofNat,u.first_l,
    u.square u.xu,u.square u.cu,u.prod u.cu u.vu]
  linear_combination -he

def deltaS (f : u.ring) := -u.j₀*(f-2*u.l*u.σ)

theorem Sval (f : u.ring) (hf : f.val = w.f) : (u.deltaS f).val = w.D u.s := by
  simp only [deltaS,Subalgebra.coe_mul,Subalgebra.coe_neg,Subalgebra.coe_sub,
    u.σ_val,u.l_val,hf]
  rw [s,w.D.leibniz,J,map_neg,w.D.map_algebraMap,neg_zero,smul_zero,add_zero,smul_eq_mul,
    w.ds u.hp]
  rfl

theorem first_signed {e f z : u.ring} (hr : u.radial e ∈ u.coords.J^2)
    (hz : z ∈ u.coords.J) (ha : u.angular e f z ∈ u.coords.J^2) :
    u.deltaS f + (-12*u.T+12*u.B+7*u.S) ∈ u.coords.J^2 := by
  have h := u.first_s (u.e_at_F hr) hz ha
  have hj : u.j₀^2 = -1 := Subtype.ext u.sign
  have id : u.deltaS f + (-12*u.T+12*u.B+7*u.S) =
      -u.j₀ * (f-2*u.l*u.σ + (12*u.v+12*u.β+7*u.σ)) := by
    unfold deltaS v β σ
    linear_combination (-12*u.T+12*u.B+7*u.S)*hj
  rw [id]
  exact Ideal.mul_mem_left _ _ h

include u in
theorem Ival : w.i^2 * w.D w.x = w.D w.i := by
  have hi : w.i*(1-w.x) = 1 := inv_mul_cancel₀ (w.shift u.hp)
  have hh := congrArg w.D hi
  rw [w.D.leibniz,map_sub,w.D.map_one_eq_zero,smul_eq_mul,smul_eq_mul] at hh
  linear_combination w.D w.i*hi - w.i*hh

/-- Keep the coefficientwise module structure of Laurent series
on the ambient side. Only multiplication is needed to restrict. -/
def chartD (w : Polar) (R : Subalgebra ℂ Germ) (h : ∀ x ∈ R, w.D x ∈ R) :
    Derivation ℂ R R where
  toFun x := ⟨w.D x,h x x.property⟩
  map_add' x y := Subtype.ext (map_add w.D x.val y.val)
  map_smul' c x := by
    apply Subtype.ext
    change w.D (↑(c • x)) = (↑(c • (⟨w.D x,h x x.property⟩ : R)) : Germ)
    rw [Algebra.smul_def,Algebra.smul_def]
    change w.D (algebraMap ℂ Germ c * x.val) = algebraMap ℂ Germ c * w.D x.val
    rw [w.D.leibniz,w.D.map_algebraMap,smul_zero,add_zero,smul_eq_mul]
  map_one_eq_zero' := Subtype.ext (w.D.map_one_eq_zero)
  leibniz' x y := Subtype.ext (by
    change w.D (x.val*y.val) = x.val*w.D y.val+y.val*w.D x.val
    rw [w.D.leibniz,smul_eq_mul,smul_eq_mul])

theorem closedOn (w : Polar) {R : Subalgebra ℂ Germ} {S : Set Germ}
    (hg : R = Algebra.adjoin ℂ S) (h : ∀ x ∈ S, w.D x ∈ R) : ∀ x ∈ R, w.D x ∈ R := by
  subst R
  intro x hx
  induction hx using Algebra.adjoin_induction with
  | mem x hx => exact h x hx
  | algebraMap c => rw [w.D.map_algebraMap]; exact zero_mem _
  | add _ _ _ _ ih jh => rw [map_add]; exact add_mem ih jh
  | mul _ _ hx hy ih jh =>
    rw [w.D.leibniz, smul_eq_mul, smul_eq_mul]
    exact add_mem (mul_mem hx jh) (mul_mem hy ih)

theorem stable {e f : u.ring} (he : e.val = w.e) (hf : f.val = w.f) (hn : w.n ∈ u.ring) :
    ∀ x ∈ u.ring, w.D x ∈ u.ring := by
  have hx : w.D w.x ∈ u.ring := u.Xval ⟨w.n,hn⟩ rfl ▸ (u.deltaX ⟨w.n,hn⟩).property
  have hl : w.L ∈ u.ring := u.l_val ▸ u.l.property
  apply closedOn w (show u.ring = Algebra.adjoin ℂ u.gens from rfl)
  intro x h
  simp only [gens,Set.mem_insert_iff,Set.mem_singleton_iff] at h
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact hx
  · rw [u.dt]
    exact mul_mem u.B.property (sub_mem (pow_mem u.T.property 2) (one_mem _))
  · rw [w.da u.hp,← he]
    exact sub_mem e.property (mul_mem hl u.A.property)
  · rw [u.db,u.rate]
    exact sub_mem u.S.property (mul_mem hl u.B.property)
  · rw [← u.Sval f hf]
    exact (u.deltaS f).property
  · rw [w.dy u.hp]
    exact (2*(1-u.X-u.A)*u.Y).property
  · rw [w.dc u.hp]
    exact mul_mem (neg_mem hl) u.C.property
  · rw [w.dr u.hp]
    exact mul_mem (sub_mem hl (sub_mem (one_mem _) u.X.property)) u.R.property
  · rw [← u.Ival]
    exact mul_mem (pow_mem u.I.property 2) hx

theorem flow (h : ∀ x ∈ u.ring, w.D x ∈ u.ring)
    {e f z : u.ring} (he : e.val = w.e) (hf : f.val = w.f) (hn : w.n ∈ u.ring)
    (hr : u.radial e ∈ u.coords.J^2)
    (hz : z ∈ u.coords.J) (ha : u.angular e f z ∈ u.coords.J^2) :
    u.coords.Flow (chartD w u.ring h) := by
  let δ := chartD w u.ring h
  refine ⟨?_,Subtype.ext u.dt,?_,Subtype.ext u.db,?_,Subtype.ext (w.dy u.hp),?_,?_⟩
  · have hx : δ u.X = u.deltaX ⟨w.n,hn⟩ := Subtype.ext (u.Xval _ rfl).symm
    change δ u.X + u.X ∈ u.coords.J^2
    rw [hx]
    exact u.first_x _
  · have hd : δ u.A = u.deltaA e := by
      apply Subtype.ext
      change w.D w.a = (u.deltaA e).val
      rw [deltaA,Subalgebra.coe_sub,Subalgebra.coe_mul,he,u.l_val,w.da u.hp]
      rfl
    change 4*δ u.A + _ ∈ _
    rw [hd]
    exact u.first_a hr
  · have hd : δ u.S = u.deltaS f := Subtype.ext (u.Sval f hf).symm
    change δ u.S + _ ∈ _
    rw [hd]
    exact u.first_signed hr hz ha
  · apply Subtype.ext
    change w.D w.c = -(w.a-u.b*u.t)*w.c
    rw [u.rate,w.dc u.hp]
  · apply Subtype.ext
    change w.D w.r = (w.a-u.b*u.t-(1-w.x))*w.r
    rw [u.rate,w.dr u.hp]


variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}

theorem invariant (h : Chart d J s) (u : Signed (polar h)) :
    ∃ hD : ∀ x ∈ u.ring, (polar h).D x ∈ u.ring,
      u.coords.Flow (chartD (polar h) u.ring hD) := by
  have hn : (polar h).n ∈ u.ring := u.ring.algebraMap_mem (d.profiles.n : ℂ)
  obtain ⟨hq,ha⟩ := lift_rows h.regular h.center h.particular h.rows
  obtain ⟨e,he,hr⟩ := u.radial_solution hn (constants d s) hq
  obtain ⟨f,hf,z,hz,h₀⟩ := u.angular_solution hn (constants d s) ha he
  exact ⟨u.stable he hf hn,u.flow _ he hf hn hr hz h₀⟩

def chartLift (u : Signed (polar h)) (hD : ∀ x ∈ u.ring, (polar h).D x ∈ u.ring) :
    Coordinates.Lift d s u.coords (chartD (polar h) u.ring hD) where
  ι := u.ring.val
  inj := Subtype.val_injective
  j := u.j
  sign := u.sq
  r := div_mul_cancel₀ _ (polar h).hk.ne_zero
  c := (polar h).cp u.hp
  x := mul_comm _ _
  t := by
    change u.J * ((polar h).T * (polar h).c) = u.J * (polar h).c * (polar h).T
    ring
  deriv := fun a => (polar h).apply a.val

end

end QS.ParticularAlg.Fast.Branch.Signed
