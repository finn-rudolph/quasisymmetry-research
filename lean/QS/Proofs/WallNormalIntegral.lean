module

public import QS.Proofs.WallNormalRaw
public import QS.Proofs.WallNormalMotion
public import QS.Proofs.ExceptionalWallProfile
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Identification of the conormal alphabet with the integral Frenet jet. -/
@[expose] public noncomputable section
namespace QS.TStar.WallNormal
open IntegerPolynomialIdentity Frenet.Expansion PolarFace

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

def integral (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x) (hb : 0 ≤ ν p.spinAmplitude)
    (hz : ν p.z < 0) : Coordinates (valRing ν) :=
  let j := p.polarJet hx hb
  let c := placeConstants p.place
  let t := c (1/3)
  let x := t*j.x
  ⟨x,t*c k.hF,t*c (-(k.dl/2)),c k.lGG,j.b-4,j.l-4*x,j.p-2*x,p.spinParameter hz⟩

theorem third_cancel {R : Type} [CommRing R] (c : ℂ →+* R) : 3*c (1/3) = 1 := by
  have h := congrArg c (show (3:ℂ)*(1/3)=1 by norm_num)
  simpa only [map_mul,map_ofNat,map_one] using h

theorem three_mul_third {R : Type} [CommRing R] (c : ℂ →+* R) (z : R) :
    3*(c (1/3)*z) = z := by rw [←mul_assoc,third_cancel,one_mul]

theorem integral_motion (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x) (hb : 0 ≤ ν p.spinAmplitude)
    (hz : ν p.z < 0) : RawMotion (integral p hx hb hz) (derivValRing δ p.regular) := by
  let j := p.polarJet hx hb
  let D := derivValRing δ p.regular
  let c := placeConstants p.place
  let t := c (1/3)
  let s := p.spinParameter hz
  have dc (u : ℂ) : D (c u)=0 := Subtype.ext (δ.map_algebraMap u)
  have dt : D t=0 := dc _
  have dx : D j.x = c k.hF-j.x^2 + c (-(k.dl/2))*j.b*s := p.polar_slope hx hb hz
  have db : D j.b = j.b*(2*j.p-j.l) := p.polar_amplitude_deriv hx hb hz
  have ds : D s = -s*j.p := by
    apply Subtype.ext
    change δ p.z⁻¹ = -p.z⁻¹*(δ p.z/p.z)
    rw [δ.leibniz_inv,smul_eq_mul,div_eq_mul_inv]; ring
  have hthird : 3*t=1 := third_cancel c
  constructor
  · change D (t*j.x) = t*c k.hF-3*(t*j.x)^2 + (t*c (-(k.dl/2)))*(4+(j.b-4))*s
    rw [D.leibniz,dt,dx]; simp only [smul_eq_mul,mul_zero,add_zero]
    linear_combination (t*j.x^2)*hthird
  · change D (t*c k.hF)=0; simp [D.leibniz,dt,dc]
  · change D (t*c (-(k.dl/2)))=0; simp [D.leibniz,dt,dc]
  · exact dc _
  · change D (j.b-4) = (4+(j.b-4))*(2*(j.p-2*(t*j.x))-(j.l-4*(t*j.x)))
    rw [map_sub,db,show D (4:valRing ν)=0 from D.map_natCast 4]; ring
  · change D s = -s*(2*(t*j.x)+(j.p-2*(t*j.x)))
    rw [ds]; ring

theorem integral_letters {R : Type} [CommRing R] (p : RegularChartPoint k δ ν)
    (hx : 0 ≤ ν p.x) (hb : 0 ≤ ν p.spinAmplitude) (hz : ν p.z < 0) (profile : WallProfile k)
    (q : valRing ν →+* R) (D : Derivation ℤ R R) (hd : ∀ u, D (q u)=q (derivValRing δ p.regular u))
    (m : Motion ((integral p hx hb hz).map q) D) :
    let v := (integral p hx hb hz).map q
    let y := fun i => q (integralLetters p hx hb hz i)
    ∀ i < 31, y i = (letter i).eval (fun j => v.env D y j.val) := by
  let j := p.polarJet hx hb
  let c := placeConstants p.place
  let C := q.comp c
  let T := c (1/3)
  let v := (integral p hx hb hz).map q
  let y := fun i => q (integralLetters p hx hb hz i)
  have three (z : valRing ν) : q z = 3*q (T*z) := by
    simpa only [map_mul,map_ofNat] using congrArg q (three_mul_third c z).symm
  have h0 : y 0 = 4+v.b := by change q j.b = 4+q (j.b-4); rw [map_sub,map_ofNat]; ring
  have h3 : y 3 = 4*v.X+v.n := by change q j.l = 4*q (T*j.x)+q (j.l-4*(T*j.x)); simp only [map_sub,map_mul,map_ofNat]; ring
  have h4 : y 4 = 2*v.X+v.r := by change q j.p = 2*q (T*j.x)+q (j.p-2*(T*j.x)); simp only [map_sub,map_mul,map_ofNat]; ring
  have hh : C k.hF = 3*v.H := three _
  have e7 : y 7=q j.dl := by
    apply congrArg q; apply Subtype.ext; change δ^[1] p.l=δ p.l; simp
  have e8 : y 8=q j.dp := by
    apply congrArg q; apply Subtype.ext; change δ^[1] p.spinLog=δ p.spinLog; simp
  have e9 : y 9=q j.ddl := by
    apply congrArg q; apply Subtype.ext; change δ^[2] p.l=δ (δ p.l)
    rw [Function.iterate_succ_apply']; simp
  have e10 : y 10=q j.ddp := by
    apply congrArg q; apply Subtype.ext; change δ^[2] p.spinLog=δ (δ p.spinLog)
    rw [Function.iterate_succ_apply']; simp
  have jet := m.jet_letters y h3 h4 (e7.trans (hd j.l).symm) (e8.trans (hd j.p).symm)
    (show y 9=D (D (y 3)) by rw [show D (y 3) = q j.dl from hd _]; exact e9.trans (hd j.dl).symm)
    (show y 10=D (D (y 4)) by rw [show D (y 4) = q j.dp from hd _]; exact e10.trans (hd j.dp).symm)
  obtain ⟨hff,hfff,hof,hog,hlfg,hffff,hmffg,hmfgg,hmggg,hm,hlff⟩ := profile
  have hmfff : k.mFFF = -(3*k.hF*k.lGG) := by rw [←hm,hlff]; ring
  have h2 : y 2=3*v.X := three j.x
  have h5 : y 5=3*v.H := hh
  have h6 : y 6=3*v.A := three (c (-(k.dl/2)))
  have c3 : C (3:ℂ) = (3:R) := map_ofNat C 3
  have cp (i : Fin 12) : y (i.val+19) = (letter (i.val+19)).eval (fun j => v.env D y j.val) := by
    fin_cases i
    all_goals
      change C _ = _
      simp [hff,hfff,hof,hog,hlfg,hffff,hmffg,hmfgg,hmggg,hmfff,hlff,hh,c3,
        letter,weighted,Coordinates.env,Expr.eval,show C k.lGG=v.g from rfl] <;> ring
  change ∀ i < 31, y i = (letter i).eval (fun j => v.env D y j.val)
  intro i hi
  interval_cases i
  exacts [by simpa [letter,Expr.eval,Coordinates.env] using h0,rfl,
    by simpa [letter,weighted,Expr.eval,Coordinates.env] using h2,
    by simpa [letter,weighted,Expr.eval,Coordinates.env] using h3,
    by simpa [letter,weighted,Expr.eval,Coordinates.env] using h4,
    by simpa [letter,weighted,Expr.eval,Coordinates.env] using h5,
    by simpa [letter,weighted,Expr.eval,Coordinates.env] using h6,
    jet 0,jet 1,jet 2,jet 3,rfl,rfl,rfl,rfl,rfl,rfl,rfl,rfl,
    cp 0,cp 1,cp 2,cp 3,cp 4,cp 5,cp 6,cp 7,cp 8,cp 9,cp 10,cp 11]

end QS.TStar.WallNormal
