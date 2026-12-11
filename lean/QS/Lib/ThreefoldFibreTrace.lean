module

public import QS.Lib.ThreefoldFibreSurface
public import QS.Proofs.RegularVelocity
import Mathlib.Tactic.Ring

/-! M148 Lemma 2. Substitute s=λτ into the frozen velocity trace.
The only term containing m=u-v is linear. The remainder is quadratic in a. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading TStar.RegularChartPoint
noncomputable section

structure TraceData (R : Type) where
  t : R
  c : R
  d : R
  dl : R
  hF : R
  hFF : R
  omF : R
  omG : R
  lam : R
  lam₁ : R

namespace TraceData
variable {R S : Type} [Field R] [CharZero R] [Field S] [CharZero S]

@[expose] def map (f : R →+* S) (p : TraceData R) : TraceData S :=
  ⟨f p.t,f p.c,f p.d,f p.dl,f p.hF,f p.hFF,f p.omF,f p.omG,f p.lam,f p.lam₁⟩

abbrev speed (p : TraceData R) (a : R) := 2*(p.c+p.d-a)-p.dl*p.t
abbrev offset (p : TraceData R) := p.dl*p.t+2*(p.c-p.d)
abbrev acceleration (p : TraceData R) (a : R) := p.hF-a^2-2*p.dl*p.t*p.c

@[expose] def equation (p : TraceData R) (a m : R) : R :=
  let τ := p.speed a
  let s := p.lam*τ
  let U := (s+m)/2+p.offset
  let V := (s-m)/2-p.offset
  let W := p.lam*(2*p.c*U+2*p.d*V-2*p.acceleration a-p.dl*p.t*τ)+p.lam₁*τ^2
  velocityRow p.t p.c p.d (a+p.dl/2*p.t) (-(p.dl/2)) U V W p.hF p.hFF p.omF p.omG

abbrev coefficient (p : TraceData R) :=
  (p.c-p.d)/2 + p.c*p.d*p.t*(-2*p.dl*p.t-8*p.lam*(p.c-p.d))

theorem map_equation (f : R →+* S) (p : TraceData R) (a m : R) :
    f (p.equation a m) = (p.map f).equation (f a) (f m) := by
  simp only [equation,speed,offset,acceleration,velocityRow,map,map_div₀,
    map_neg,map_mul,map_add,map_sub,map_pow,map_ofNat]

theorem map_coefficient (f : R →+* S) (p : TraceData R) :
    f p.coefficient = (p.map f).coefficient := by
  simp only [coefficient,map,map_div₀,map_neg,map_mul,map_add,map_sub,map_ofNat]

theorem linear_difference (p : TraceData R) (a m : R) :
    p.equation a m = p.equation a 0 + m*p.coefficient := by
  unfold equation velocityRow coefficient speed acceleration offset
  ring

theorem quadratic_remainder (p : TraceData R) (a : R) :
    p.equation a 0 = p.equation 0 0 + ((p.equation 1 0-p.equation (-1) 0)/2)*a +
      ((p.equation 1 0+p.equation (-1) 0)/2-p.equation 0 0)*a^2 := by
  unfold equation velocityRow speed acceleration offset
  ring

end TraceData

end
end QS.ThreefoldFibreProof
