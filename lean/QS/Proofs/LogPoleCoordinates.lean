module

public import QS.Proofs.StationaryHomogeneous
public import QS.Proofs.LogPoleReduction
import QS.Lib.ValuationTaylor
import QS.Proofs.SurfaceCoordinates
import QS.Proofs.Places
import Mathlib.Tactic

/-! A bounded chart for logarithmic poles of the centre. We use the mean and
difference of the logarithmic velocities of the two positions. -/

@[expose] public section
namespace QS.TStar.LogPole

open ChartWords ChartCalc

/-- Coordinates at the pole. The last coordinate is the scaled derivative of h. -/
structure Coords (F : Type*) where
  t : F
  w : F
  x : F
  a : F
  b : F
  h : F
  z : F

namespace Coords
variable {F : Type*} [Field F] (v : Coords F)

def L := 1-(v.t*v.a)^2
def G := 2*(v.a-v.w*v.x)
def P := v.b+v.t^2*v.a*v.h
def H := -v.G-v.P
def J (dl : F) := v.t*v.h-2/v.t-dl*v.t*v.w
def etaNumerator (dl : F) :=
  v.t^2*v.z + v.t^2*v.h*(v.G-v.H+2*v.b)-2*(v.P+2*v.b)-dl*v.t^2*v.w*(v.G+2*v.b)

end Coords

private theorem velocity_difference (k : Constants ℂ) {F : Type*} [Field F] [Algebra ℂ F] [CharZero F]
    (φ : ChartRing →ₐ[ℂ] F) :
    φ (D k (coord .u)) - φ (D k (coord .v)) =
    2*φ (coord .eta) - (φ (coord .u))^2 + (φ (coord .v))^2 := by
  let x := StationaryRows.inputs k φ
  let z (i : Fin 24) := Expr.var i.val
  let y (j : ℕ) := x ⟨j%24,Nat.mod_lt _ (by decide)⟩
  let e := (StationaryRows.wordExpr z (words Data.D_u)).add
    ((StationaryRows.wordExpr z (words Data.D_v)).neg.add
      (((Expr.rat (-2)).mul (.var 6)).add (((Expr.var 4).pow 2).add ((Expr.var 5).pow 2).neg)))
  have hc : e.zeroCheck 0 := by decide +kernel
  have he := Expr.value_zero_of_check y (B := 0) (by simp [Cert.mono_zero]) e hc
  have hz : (fun i => (z i).value y) = x := by
    funext i; simp [z,Expr.value,y,Nat.mod_eq_of_lt i.isLt]
  simp only [e,Expr.value,StationaryRows.wordExpr_value,hz] at he
  rw [← StationaryRows.field_at k φ .u,← StationaryRows.field_at k φ .v]
  change val x (words Data.D_u)-val x (words Data.D_v) = 2*y 6-(y 4)^2+(y 5)^2
  push_cast at he
  linear_combination he

/-- All seven chart variables are integral for the valuation. These identities
determine the original seven field letters and the three inverted letters. -/
structure Chart {F : Type*} [Field F] [Algebra ℂ F] (k : Constants ℂ)
    (φ : ChartRing →ₐ[ℂ] F) (E : Derivation ℂ F F) (v : Coords F) : Prop where
  t_eq : φ (coord .t) = v.t
  a_eq : φ (coord .a) = v.x-algebraMap ℂ F (k.dl/2)*v.t
  c_eq : v.t*v.w*φ (coord .c) = (v.t*v.a+1)/2
  d_eq : v.t*v.w*φ (coord .d) = (v.t*v.a-1)/2
  u_eq : v.w*φ (coord .u) = v.b+v.J (algebraMap ℂ F k.dl)
  v_eq : v.w*φ (coord .v) = v.b-v.J (algebraMap ℂ F k.dl)
  eta_eq : v.t*v.w^2*φ (coord .eta) = v.etaNumerator (algebraMap ℂ F k.dl)
  Et : E v.t = v.t*v.G
  Ew : E v.w = v.w*v.H
  Ex : E v.x = -algebraMap ℂ F k.dl + v.w*(algebraMap ℂ F k.hF-v.x^2-(algebraMap ℂ F (k.dl/2)*v.t)^2)
  Ea : E v.a = v.a*(v.b+v.H)+v.h
  Eh : E v.h = v.z

/-- The two logarithmic rates determine h without a loss in t, by taking
the derivative of the ratio (1+ta)/(1-ta). -/
private theorem position_rates {F : Type*} [Field F] [Algebra ℂ F] [CharZero F]
    (E : Derivation ℂ F F) (t w a c d : F)
    (ht : t ≠ 0) (hw : w ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0)
    (C : t*w*c = (t*a+1)/2) (D : t*w*d = (t*a-1)/2) :
    let rc := E c/c
    let rd := E d/d
    let h := (rc-rd)/(2*t)
    (1-(t*a)^2)*h = (E t/t)*a+E a := by
  dsimp only
  have hC : 2*(t*w*c)=t*a+1 := by linear_combination 2*C
  have hD : 2*(t*w*d)=t*a-1 := by linear_combination 2*D
  let M := E (t*w)/(t*w)
  have rate (g : F) (hn : g ≠ 0) :
      (E g/g + M)*(2*(t*w*g)) = E (2*(t*w*g)) := by
    rw [E.leibniz 2,E.leibniz (t*w) g,show E (2:F)=0 from E.map_natCast 2]
    dsimp only [M]
    simp only [smul_eq_mul,mul_zero,add_zero]
    field_simp
  have hC' := rate c hc
  have hD' := rate d hd
  rw [hC,map_add,E.map_one_eq_zero,add_zero] at hC'
  rw [hD,map_sub,E.map_one_eq_zero,sub_zero] at hD'
  have eq : (1-(t*a)^2)*(E c/c-E d/d) = 2*E (t*a) := by
    linear_combination (1-t*a)*hC' + (1+t*a)*hD'
  rw [E.leibniz,smul_eq_mul,smul_eq_mul] at eq
  calc
    _ = ((1-(t*a)^2)*(E c/c-E d/d))/(2*t) := by ring
    _ = E t/t*a+E a := by rw [eq]; field_simp; ring


/-- The exact logarithmic-pole equations in the bounded chart. -/
theorem chart_of_pole {F : Type} [Field F] [Algebra ℂ F] [CharZero F] (k : Constants ℂ)
    (φ : ChartRing →ₐ[ℂ] F) (δ : Derivation ℂ F F) (he : ∀ f, δ (φ f) = φ (D k f))
    (ν : AddValuation F (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 < ν (φ (coord .t))) (hx : 0 ≤ ν (φ (xMean k)))
    (w : F) (hw : w = (φ (coord .t*(coord .c-coord .d)))⁻¹)
    (hwn : w ≠ 0) (hp : 0 < ν w) (hreg : ∀ f, ν f ≤ ν (w*δ f)) :
    ∃ v : Coords F, v.w = w ∧ v.t = φ (coord .t) ∧ Chart k φ (w • δ) v ∧
      0 ≤ ν v.x ∧ 0 ≤ ν v.a ∧ 0 ≤ ν v.b ∧ 0 ≤ ν v.h ∧ 0 ≤ ν v.z ∧ ν v.L = 0 := by
  let t := φ (coord .t)
  let c := φ (coord .c)
  let d := φ (coord .d)
  let u := φ (coord .u)
  let v := φ (coord .v)
  let x := φ (xMean k)
  let dl := algebraMap ℂ F k.dl
  let E : Derivation ℂ F F := w • δ
  have Ev (g : F) : E g = w*δ g := rfl
  let s := c+d
  let y := c-d
  let a := w*s
  have tny : t*y ≠ 0 := by simpa [hw,t,y,c,d,and_comm] using hwn
  have tn : t ≠ 0 := left_ne_zero_of_mul tny
  have yn : y ≠ 0 := right_ne_zero_of_mul tny
  have cn : c ≠ 0 := (Cert.isUnit_coord_c.map φ).ne_zero
  have dn : d ≠ 0 := (Cert.isUnit_coord_d.map φ).ne_zero
  have inv : t*w*y=1 := by
    have hh : w=(t*y)⁻¹ := by simpa [t,y,c,d] using hw
    rw [mul_right_comm,hh,mul_inv_cancel₀ tny]
  have C : t*w*c=(t*a+1)/2 := by
    dsimp only [a,s,y] at *
    linear_combination inv/2
  have D : t*w*d=(t*a-1)/2 := by
    dsimp only [a,s,y] at *
    linear_combination -inv/2
  let G := 2*(a-w*x)
  have Et : E t=t*G := by
    rw [Ev,he]
    simp only [D_coord_t,x,xMean,G,a,s,t,c,d,map_mul,map_sub,map_add,map_ofNat,AlgHom.commutes]
    rw [map_div₀,map_ofNat]
    ring
  let rc := E c/c
  let rd := E d/d
  let b := (rc+rd)/2
  let h := (rc-rd)/(2*t)
  have R : (1-(t*a)^2)*h=G*a+E a := by
    have hh := position_rates E t w a c d tn hwn cn dn C D
    simpa [Et, mul_div_cancel_left₀ _ tn] using hh
  have rates : rc=b+t*h ∧ rd=b-t*h := by
    dsimp only [b,h]
    constructor <;> field_simp <;> ring
  let P := b+t^2*a*h
  let H := -G-P
  have Ec : E c = c*(b+t*h) := by rw [← rates.1]; dsimp only [rc]; field_simp
  have Ed : E d = d*(b-t*h) := by rw [← rates.2]; dsimp only [rd]; field_simp
  have Ey : E y=y*P := by
    change E (c-d) = y*P
    rw [map_sub,Ec,Ed]
    dsimp only [y,P,a,s] at *
    linear_combination -(t*h*(c+d))*inv
  have Ew : E w=w*H := by
    have htwy : w*(t*y)=1 := by linear_combination inv
    have dh := congrArg E htwy
    rw [E.leibniz,E.leibniz,E.map_one_eq_zero,Et,Ey] at dh
    simp only [smul_eq_mul] at dh
    apply mul_left_cancel₀ tny
    dsimp only [H]
    linear_combination dh
  have Ea : E a=a*(b+H)+h := by
    change E (w*(c+d)) = _
    rw [E.leibniz,map_add,Ec,Ed,Ew]
    dsimp only [a,s,y] at *
    simp only [smul_eq_mul]
    linear_combination h*inv
  have eqσ : φ (sigma k) = dl*t + 2*y := by simp only [sigma,map_add,map_mul,map_sub,map_ofNat,AlgHom.commutes]; rfl
  have cVel : E c=w*(c*(u+φ (sigma k))) := by rw [Ev,he,D_coord_c,map_mul,map_add]
  have dVel : E d=w*(d*(v-φ (sigma k))) := by rw [Ev,he,D_coord_d,map_mul,map_sub]
  let J := t*h-2/t-dl*t*w
  have Wy : w*y=1/t := (eq_div_iff tn).mpr (by linear_combination inv)
  have U : w*u=b+J := by
    have e : c*(b+t*h)=w*(c*(u+φ (sigma k))) := Ec.symm.trans cVel
    rw [eqσ] at e
    apply mul_left_cancel₀ cn
    dsimp only [J]
    linear_combination -e - 2*c*Wy
  have V : w*v=b-J := by
    have e : d*(b-t*h)=w*(d*(v-φ (sigma k))) := Ed.symm.trans dVel
    rw [eqσ] at e
    apply mul_left_cancel₀ dn
    dsimp only [J]
    linear_combination -e + 2*d*Wy
  let z := E h
  let q : Coords F := ⟨t,w,x,a,b,h,z⟩
  have dJ : E J=t*z+t*h*G+(2/t)*G-dl*t*w*(G+H) := by
    dsimp only [J]
    rw [map_sub,map_sub,E.leibniz t h,E.leibniz_div 2 t,E.leibniz (dl*t),E.leibniz dl t,
      show E (2:F)=0 from E.map_natCast 2,E.map_algebraMap,Et,Ew]
    dsimp only [z,dl]
    simp only [smul_eq_mul,mul_zero,zero_mul,zero_sub,add_zero]
    field_simp
    ring
  have eVel : δ u-δ v=2*φ (coord .eta)-u^2+v^2 := by
    change δ (φ _) - δ (φ _) = _
    rw [he,he]
    exact velocity_difference k φ
  have eta : t*w^2*φ (coord .eta)=q.etaNumerator dl := by
    have eq : w*(u-v)=2*J := by linear_combination U-V
    have dh := congrArg E eq
    rw [E.leibniz,E.leibniz 2,map_sub,Ev u,Ev v,Ew,dJ,show E (2:F)=0 from E.map_natCast 2] at dh
    simp only [smul_eq_mul,mul_zero,add_zero] at dh
    have sum : w*(u+v)=2*b := by linear_combination U+V
    have HJ : 2*(t*w^2*φ (coord .eta)) =
        2*t*(t*z+t*h*G+(2/t)*G-dl*t*w*(G+H)) - 2*t*J*H + 4*t*J*b := by
      linear_combination t*dh - t*w^2*eVel + (t*w*(u+v)-t*H)*eq + 2*t*J*sum
    change _ = t^2*z+t^2*h*(G-H+2*b)-2*(P+2*b)-dl*t^2*w*(G+2*b)
    dsimp only [J,H] at HJ ⊢
    field_simp at HJ
    linear_combination HJ/2
  have Ex : E x = -dl+w*(algebraMap ℂ F k.hF-x^2-(algebraMap ℂ F (k.dl/2)*t)^2) := by
    have h := congrArg φ (centre_polar_term k)
    simp only [map_sub,map_mul,map_pow,AlgHom.commutes] at h
    change _-x^2-(algebraMap ℂ F (k.dl/2)*t)^2-φ (TStar.D k (xMean k)) = dl*(t*y) at h
    change w*δ (φ _) = _
    rw [he]
    linear_combination -w*h - dl*inv
  have logBound (f : F) (fn : f ≠ 0) : 0 ≤ ν (E f/f) := by
    obtain ⟨i,hi⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr fn)
    by_cases ef : E f = 0
    · simp [ef]
    obtain ⟨j,hj⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr ef)
    have hf : ν f ≤ ν (E f) := hreg f
    rw [← hi,← hj,WithTop.coe_le_coe] at hf
    rw [ν.map_div,← hi,← hj]
    exact WithTop.coe_nonneg.mpr (sub_nonneg.mpr hf)
  let O := (valRing ν).toSubring
  have mem (f : F) : f ∈ O ↔ 0 ≤ ν f := mem_valRing _ _
  have half : (1/2 : F) ∈ O := by
    have hh := (valuationRingConstants ν hν.trivial_on_const (1/2 : ℂ)).property
    change algebraMap ℂ F (1/2 : ℂ) ∈ O at hh
    simpa only [map_div₀,map_one,map_ofNat] using hh
  have Gm : G ∈ O := (mem _).mpr (by simpa [Et,mul_div_cancel_left₀ _ tn] using logBound t tn)
  have am : a ∈ O := by
    rw [show a = G*(1/2)+w*x by dsimp only [G]; ring]
    exact O.add_mem (O.mul_mem Gm half) (O.mul_mem ((mem _).mpr hp.le) ((mem _).mpr hx))
  have bm : b ∈ O := by
    rw [show b = (rc+rd)*(1/2) by dsimp only [b]; ring]
    exact O.mul_mem (O.add_mem ((mem _).mpr (logBound c cn)) ((mem _).mpr (logBound d dn))) half
  have Lunit : ν q.L = 0 := by
    have hta : 0 < ν (t*a) := by
      rw [ν.map_mul]
      exact add_pos_of_pos_of_nonneg ht ((mem _).mp am)
    change ν (1-(t*a)^2) = 0
    rw [ν.map_sub_eq_of_lt_left,ν.map_one]
    rw [pow_two,ν.map_mul,ν.map_one]
    exact hta.trans_le (le_add_of_nonneg_right hta.le)
  have Lm : q.L⁻¹ ∈ O := (mem _).mpr (by rw [ν.map_inv,Lunit]; simp)
  have hnL : q.L ≠ 0 := ν.ne_top_iff.mp (Lunit ▸ WithTop.zero_ne_top)
  have hm : h ∈ O := by
    change q.L*h=_ at R
    rw [show h=q.L⁻¹*(G*a+E a) by rw [← R,inv_mul_cancel_left₀ hnL]]
    exact O.mul_mem Lm (O.add_mem (O.mul_mem Gm am) ((mem _).mpr (((mem _).mp am).trans (hreg a))))
  refine ⟨q,rfl,rfl,⟨rfl,?_,C,D,U,V,eta,Et,Ew,Ex,Ea,rfl⟩,hx,(mem _).mp am,(mem _).mp bm,
    (mem _).mp hm,((mem _).mp hm).trans (hreg h),Lunit⟩
  simp [q,x,xMean,t]

end QS.TStar.LogPole
