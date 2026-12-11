module

public import QS.Lib.BigradedJetRep

public import QS.Lib.BigradedFieldUnits
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

public section
namespace QS.TStar.Grading.RowProgram
open MvPolynomial

private theorem unscale_jet {A : Type*} [CommRing A] [Algebra ℚ A] (x : Fin 24 → A) (z h : Aˣ) :
    let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
    let g := unscale z h x
    let slope i := scaleFactor z h (rowLetterWeight 0 i+1) (rowLetterWeight 1 i+1) *
      aeval g (universalD (letter i))
    unscale (Units.map f.toMonoidHom z) (Units.map f.toMonoidHom h) (fun i => tangentPair (x i) (slope i)) =
      fun i => tangentPair (g i) (scaleFactor z h 1 1*aeval g (universalD (letter i))) := by
  dsimp only
  funext i
  let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
  unfold unscale
  rw [← map_factor f]
  apply TrivSqZeroExt.ext
  · rfl
  · change scaleFactor z h _ _ * (scaleFactor z h _ _ * _) + 0 * x i = _
    rw [zero_mul,add_zero,← mul_assoc,← factor_add]
    simp [tangentPair]

private theorem scaled_connection {A : Type*} [CommRing A] (x : Fin 24 → A) (z h : Aˣ) :
    scaleFactor z h 1 1 * (unscale z h x 3 - 2*unscale z h x 1) = x 3 - 2*(h:A)*x 1 := by
  have hA : scaleFactor z h 1 1 * unscale z h x 3 = x 3 := by
    unfold unscale; rw [← mul_assoc,← factor_add]; simp [rowLetterWeight,velocityWeight,scaleFactor,Matrix.cons_val]
  have hC : scaleFactor z h 1 1 * unscale z h x 1 = (h:A)*x 1 := by
    unfold unscale; rw [← mul_assoc,← factor_add]; simp [rowLetterWeight,velocityWeight,scaleFactor,Matrix.cons_val]
  linear_combination hA - 2*hC

universe u

theorem evaluate_units (p : RowProgram) (hp : p.Valid) {E A : Type u} [CommRing A] [Algebra ℚ A]
    {o : TableOps E} (r : o.Represents A) {v : Fin 24 → E} {x : Fin 24 → A}
    (hx : ∀ i, r.rel (v i) (x i)) (z h : Aˣ) {Z H : E} (hz : r.rel Z ↑z) (hh : r.rel H ↑h) :
    r.rel (p.evaluate o v Z H) (scaleFactor z h (p.degree 0) (p.degree 1) *
      aeval (unscale z h x) p.original) := by
  induction p generalizing E A with
  | zero V S => simpa only [original,map_zero,mul_zero,evaluate] using r.rat 0
  | table T V S =>
    rw [original,eval_table]
    exact tableValue_units r hx z h hz hh T V S hp
  | add p q ip iq =>
    obtain ⟨hp,hq,hv,hs⟩ := hp
    have h1 := ip hp r hx z h hz hh
    have h2 := iq hq r hx z h hz hh
    rw [← hv,← hs] at h2
    simpa only [evaluate,original,degree,map_add,mul_add] using r.add h1 h2
  | mul p q ip iq =>
    have h1 := ip hp.1 r hx z h hz hh
    have h2 := iq hp.2 r hx z h hz hh
    simp only [original,degree,map_mul,factor_add,evaluate]
    rw [mul_mul_mul_comm]
    exact r.mul h1 h2
  | diff m p ih =>
    let f := (TrivSqZeroExt.inlAlgHom A A A).toRingHom
    let g := unscale z h x
    let S (i : Fin 24) := scaleFactor z h (rowLetterWeight 0 i+1) (rowLetterWeight 1 i+1) *
      aeval g (universalD (letter i))
    let x' := fun i => tangentPair (x i) (S i)
    let v' := fun i => (v i,slope o v Z H i)
    have hv' (i : Fin 24) : r.jetRep.rel (v' i) (x' i) := ⟨hx i,slope_units r hx z h hz hh i⟩
    have hz' : r.jetRep.rel (Z,o.rat 0) ((Units.map f.toMonoidHom z : (DualNumber A)ˣ) : DualNumber A) :=
      ⟨hz,by change r.rel (o.rat 0) 0; simpa only [map_zero] using r.rat 0⟩
    have hh' : r.jetRep.rel (H,o.rat 0) ((Units.map f.toMonoidHom h : (DualNumber A)ˣ) : DualNumber A) :=
      ⟨hh,by change r.rel (o.rat 0) 0; simpa only [map_zero] using r.rat 0⟩
    have hj := (ih hp r.jetRep hv' _ _ hz' hh').2
    rw [show unscale _ _ x' = _ from unscale_jet x z h,scaled_derivative_jet,← map_factor f] at hj
    let s := scaleFactor z h (p.degree 0) (p.degree 1)
    let s1 := scaleFactor z h 1 1
    change r.rel _ (s*(s1*aeval g (universalD p.original))+0*(aeval g p.original)) at hj
    rw [zero_mul,add_zero] at hj
    have hm : r.rel (o.rat m) (m : A) := by simpa only [map_intCast] using r.rat (m:ℚ)
    have hn : r.rel (o.rat (-2)) (-2 : A) := by simpa only [map_neg,map_ofNat] using r.rat (-2)
    have HC := r.mul (r.mul hm (r.add (hx 3) (r.mul hn (r.mul hh (hx 1))))) (ih hp r hx z h hz hh)
    have HE : scaleFactor z h ((diff m p).degree 0) ((diff m p).degree 1) * aeval g (diff m p).original =
        s*(s1*aeval g (universalD p.original))+((m:A)*(x 3+(-2)*((h:A)*x 1)))*(s*aeval g p.original) := by
      simp only [original,map_add,map_mul,map_sub,map_intCast,map_ofNat,letter,aeval_X,degree,factor_add]
      change s*s1*(aeval g (universalD p.original)+(m:A)*(g 3-2*g 1)*aeval g p.original) = _
      have hc := scaled_connection x z h
      change s1*(g 3-2*g 1) = _ at hc
      linear_combination s*(m:A)*aeval g p.original*hc
    change r.rel _ (scaleFactor z h _ _ * aeval g _)
    rw [HE]
    exact r.add hj HC

end QS.TStar.Grading.RowProgram
