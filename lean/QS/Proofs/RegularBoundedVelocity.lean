module

public import QS.Proofs.RegularVelocity
import Mathlib.Tactic.Ring

namespace QS.TStar.RegularChartPoint

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private def remainder {R : Type*} [CommRing R] (t c d x b U V W h o g : R) : R :=
  let S := c+d
  let Y := c-d
  let H := U+V
  b^2*t*(4-o-4*S*g) + b*Y*(4*o+4*g*x-18) +
    c*d*(-8*H^2+4*H*b*t-16*H*S-4*H*x-8*V*b*t-8*W+
      16*b^2*t^2-24*b*Y*t+8*S*x+4*h)

/-- The leading C₃ relation on bounded quadrupoles holds modulo t, including at a
ramified place. This uses the actual frozen field tables. -/
public theorem bounded_velocity (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) :
    ν p.t ≤ ν (δ (p.c+p.d) + 3*(p.c+p.d)*p.x +
      2*algebraMap ℂ F k.hF*algebraMap ℂ F k.omG*p.x -
      5*algebraMap ℂ F k.hF + algebraMap ℂ F k.hFF + (algebraMap ℂ F k.omF-4)*p.x^2) := by
  let b := placeConstants p.place (-(k.dl / 2))
  let h := placeConstants p.place k.hF
  let o := placeConstants p.place k.omF
  let g := placeConstants p.place k.omG
  let lift (v : F) (hv : 0 ≤ ν v) : valRing ν := ⟨v,(mem_valRing _ _).mpr hv⟩
  let U := lift _ (regular_log_derivative p.place δ p.regular p.c)
  let V := lift _ (regular_log_derivative p.place δ p.regular p.d)
  let W := lift _ (p.regular.1 _ (ν.map_le_add ((mem_valRing _ _).mp U.2) ((mem_valRing _ _).mp V.2)))
  let r := remainder (lift _ p.positive.le) (lift _ hc) (lift _ hd)
    (lift _ (p.x_bounded_of_quadrupoles hc hd)) b U V W h o g
  have he : δ (p.c+p.d) + 3*(p.c+p.d)*p.x +
      2*algebraMap ℂ F k.hF*algebraMap ℂ F k.omG*p.x -
      5*algebraMap ℂ F k.hF + algebraMap ℂ F k.hFF + (algebraMap ℂ F k.omF-4)*p.x^2 =
      -(p.t*(r : F)) := by
    have hder : δ (p.c+p.d) = p.c*p.logC + p.d*p.logD := by
      rw [map_add,logC,logD]; field_simp [p.c_ne,p.d_ne]
    rw [hder]
    have hz := p.velocityRow_zero
    dsimp only [velocityRow] at hz
    change _ = -(p.t*remainder p.t p.c p.d p.x p.beta p.logC p.logD (δ (p.logC+p.logD))
      (algebraMap ℂ F k.hF) (algebraMap ℂ F k.omF) (algebraMap ℂ F k.omG))
    dsimp only [remainder]
    linear_combination hz
  rw [he,ν.map_neg,ν.map_mul]
  exact le_add_of_nonneg_right ((mem_valRing _ _).mp r.2)

end QS.TStar.RegularChartPoint
