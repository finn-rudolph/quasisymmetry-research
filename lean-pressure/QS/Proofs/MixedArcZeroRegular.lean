module

public import QS.Proofs.MixedArcZeroLimits
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! At a simple pole subtract the polar parts of y and m. The remaining angular variables are bounded. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

variable {v : Place K} {I w iw m f x y : K} {D : K → K} {c : Profile}
variable {F : IntermediateField ℝ K} {d : ℚ}
variable {T J G g k : K}

namespace SpinPole

variable (s : SpinPole v I c w iw m f x y F d T J G g k)

include s

theorem ri : v.Exact I 0 := by
  have hn : I ≠ 0 := by
    intro he; have h := s.z.sys.hC.I_sq; rw [he] at h; norm_num at h
  exact ⟨hn,s.z.place.unit I (IntermediateField.subset_adjoin ℝ _ (by simp)) hn⟩

theorem sign : ∃ i, (i=I ∨ i= -I) ∧ i^2 = -1 ∧ s.p.Van (y*x⁻¹-i) := by
  have hr : s.p.Reg I := ⟨s.z.field.mi,s.ri.bound⟩
  have h1 := s.hy.sub hr
  have h2 := s.hy.sub hr.neg
  have h3 : s.p.Van ((y*x⁻¹-I)*(y*x⁻¹- -I)) := by
    convert s.yy using 1
    linear_combination -s.z.sys.hC.I_sq
  rcases vanish_or h1 h2 h3 with hs|hs
  · exact ⟨I,.inl rfl,s.z.sys.hC.I_sq,hs⟩
  · exact ⟨-I,.inr rfl,by rw [neg_sq,s.z.sys.hC.I_sq],hs⟩

theorem primitive {a : K} (ma : a ∈ F) (ha : v.Bound (v.D a) 0) : s.p.Reg a :=
  s.eu.primitive ma ((ha.div s.hx).mono (by linarith [s.hd])) le_rfl

variable {i : K} (hi : i=I ∨ i= -I) (hs : i^2 = -1) (hy : s.p.Van (y*x⁻¹-i))

theorem rsign (hi : i=I ∨ i= -I) : s.p.Reg i := by
  have hh : s.p.Reg I := ⟨s.z.field.mi,s.ri.bound⟩
  rcases hi with h|h <;> rw [h]
  exacts [hh,hh.neg]

include hi hs hy

theorem small_part : v.Exact (y-i*x) (-d) := by
  have hh : v.Exact i 0 := by
    rcases hi with h|h <;> rw [h]
    exacts [s.ri,s.ri.neg]
  have hv : v.Exact (y+i*x) d := by
    have h2 : v.Exact (2*i*x) d := by simpa only [zero_add] using ((v.num 2).mul hh).mul s.hx
    apply h2.of_diff
    have hsm : v.Small (y*x⁻¹-i) 0 := hy.sm
    convert (hsm.mul s.hx.bound).mono (q := d) (by linarith) using 1
    have := s.hx.ne
    field_simp <;> ring
  have hm : v.Exact ((y+i*x)*(y-i*x)) 0 := by
    convert s.z.hg using 1
    linear_combination -x^2*hs
  simpa using hm.of_mul hv

variable (hd : d = -1)

include hd

theorem regular_mass : s.p.Reg (m+i*iw) := by
  have di : v.D i = 0 := by
    rcases hi with h|h <;> rw [h]
    · exact s.z.sys.hC.deriv_I
    · rw [v.hd.neg,s.z.sys.hC.deriv_I,neg_zero]
  have dw : v.D iw = -2*x*iw := by
    rw [eq_inv_of_mul_eq_one_right s.z.sys.arc.inv,v.hd.inv s.z.sys.hw,s.z.sys.arc.dw]
    have := s.z.sys.hw
    field_simp
  have miw : iw ∈ F := by rw [eq_inv_of_mul_eq_one_right s.z.sys.arc.inv]; exact inv_mem s.z.field.mw
  apply s.primitive (add_mem s.z.field.mm (mul_mem (s.rsign hi).mem miw))
  rw [v.hd.add,v.hd.mul,di,dw,s.z.sys.arc.dm]
  have h1 := s.small_part hi hs hy
  convert v.one.bound.add (((v.num 2).bound.mul (h1.bound.mul s.z.place.pole.bound)).mono
    (by linarith)) using 1
  ring

theorem bounded_phi : s.p.Reg (fφ c w iw m x y) := by
  have h0 : s.p.Reg (w*y) := ⟨mul_mem s.z.field.mw s.z.field.my,
    (s.z.hw.bound.mul (s.z.yb s.hd.le s.hx.bound)).mono (by linarith)⟩
  have r1 := (s.hw.term.prod (s.p.real (c.higher 2 2/2))).add
    (((s.p.real (3*c.higher 1 3)).prod s.hm).prod (s.p.real (2:ℝ)⁻¹))
  have r2 := (s.p.real (3*c.higher 0 4)).prod
    ((s.regular_mass hi hs hy hd).prod (s.hm.sub (s.rsign hi)))
  have r3 := (((s.p.num 2).prod h0).add
    (s.hw.term.prod (s.p.real (2*c.I+c.P/2-1/2)))).sub (s.p.real (c.I^2))
  have r4 := ((s.p.real c.e).prod (r3.add s.rg)).prod (s.p.real (4:ℝ)⁻¹)
  convert (r1.add r2).add r4 using 1
  rw [fφ,fG,s.state.norm]
  linear_combination algebraMap ℝ K (3*c.higher 0 4) *
    (iw*hs - i*m*s.z.sys.arc.inv)

theorem bounded_A : v.Bound (v.D (fS v.D w x y)) 0 := by
  have ha := s.bounded_phi hi hs hy hd
  rw [← s.z.sys.arc.da] at ha
  have hb := s.primitive (s.z.field.mA c) ha.bd
  have h1 := (s.small_part hi hs hy).bound.mono (q := 0) (by linarith)
  have h2 := (s.z.hw.bound.mul (s.z.yb s.hd.le s.hx.bound)).mono (q := 0) (by linarith)
  have hp : v.Bound (w*m*y-x) 0 := by
    have h3 : v.Bound ((m+i*iw)*(w*y)) (0+0) := (s.regular_mass hi hs hy hd).bd.mul h2
    have h4 : v.Bound (i*(y-i*x)) (0+0) := (s.rsign hi).bd.mul h1
    convert (h3.sub h4).mono (q := 0) (by norm_num) using 1
    linear_combination -x*hs - i*y*s.z.sys.arc.inv
  have h5 := hb.bd.sub (((v.real (3*c.e/2)).mul hp).mono (by norm_num))
  unfold fa at h5
  rwa [add_sub_cancel_right] at h5

theorem bounded_T : v.Bound T 0 := by
  have h1 := s.primitive s.z.field.mS (s.bounded_A hi hs hy hd)
  have h2 := ((s.z.hw.bound.mul (s.z.yb s.hd.le s.hx.bound)).div (v.num 2)).mono
    (q := 0) (by linarith)
  have h3 := h1.bd.sub h2
  rw [s.state.flow.S,s.state.norm,add_sub_cancel_right] at h3
  exact (h3.cancel s.hG).mono (by norm_num)

end SpinPole

end
end QS.RankMixed.MixedArc
