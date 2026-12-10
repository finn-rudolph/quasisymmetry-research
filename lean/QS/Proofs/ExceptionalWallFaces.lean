module

public import QS.Proofs.RegularPolarFaces
import Mathlib.Tactic.LinearCombination

public section
namespace QS.TStar.PolarFace

/-- Motion of the residue jet on the wall, in the original scaling. -/
structure WallMotion {K : Type} [Field K] (j : Jet K) where
  d : Derivation ℤ K K
  dx : d j.x = j.k.hF - j.x^2
  dl : d j.l = j.dl
  ddl : d j.dl = j.ddl
  dp : d j.p = j.dp
  ddp : d j.dp = j.ddp
  db : d j.b = j.b*(2*j.p-j.l)
  dh : d j.k.hF = 0

variable {K : Type} [Field K] [CharZero K] {j : Jet K}

/-- At any nonzero constant amplitude the first three spin jets are half the speed jets. -/
theorem WallMotion.half_jets (m : WallMotion j) (hb : j.b ≠ 0) (hc : m.d j.b = 0) :
    j.p = j.l/2 ∧ j.dp = j.dl/2 ∧ j.ddp = j.ddl/2 := by
  have e := (mul_eq_zero.mp (m.db.symm.trans hc)).resolve_left hb
  have h2 : m.d (2 : K) = 0 := by simpa only [Nat.cast_ofNat] using m.d.map_natCast 2
  have h := sub_eq_zero.mp e
  have h' := congrArg m.d h
  simp only [m.d.leibniz,h2,m.dp,m.dl,smul_zero,mul_zero,add_zero,smul_eq_mul] at h'
  have h'' := congrArg m.d h'
  simp only [m.d.leibniz,h2,m.ddp,m.ddl,smul_zero,mul_zero,add_zero,smul_eq_mul] at h''
  exact ⟨by linear_combination h/2, by linear_combination h'/2, by linear_combination h''/2⟩

private theorem deriv_num (d : Derivation ℤ K K) (n : ℕ) [n.AtLeastTwo] : d (ofNat(n) : K) = 0 :=
  d.map_natCast n

/-- The two mixed equations after the unit-amplitude pivot. -/
theorem unit_amplitude_faces (m : WallMotion j) (hb : j.b = 1)
    (hw : value j .w11 = 0) (h30 : value j .w30 = 0) (h31 : value j .w31 = 0) :
    j.l^2-2*j.l*j.x+2*j.x^2-2*j.k.hF = 0 ∧
    4*j.l^3-18*j.l^2*j.x+28*j.l*j.x^2-4*j.k.hF*j.l-17*j.x^3+9*j.k.hF*j.x = 0 := by
  obtain ⟨hp,hp',hp''⟩ := m.half_jets (hb ▸ one_ne_zero) (hb ▸ m.d.map_one_eq_zero)
  simp only [value,w11,w30,w31,hb,hp,hp',hp''] at hw h30 h31
  have hu : 2*j.dl = -3*j.l^2+9*j.l*j.x-10*j.x^2+4*j.k.hF := by linear_combination 2*hw/3
  have hdu := congrArg m.d hu
  simp only [map_add,map_sub,map_neg,m.d.leibniz,m.d.leibniz_pow,deriv_num,m.dx,m.dl,m.ddl,m.dh,
    smul_zero,mul_zero,add_zero,zero_add,smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one] at hdu
  constructor <;> grobner

end QS.TStar.PolarFace
