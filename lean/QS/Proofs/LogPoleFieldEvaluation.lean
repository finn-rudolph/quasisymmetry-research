module

public import QS.Proofs.LogPoleFieldExpressions
public import QS.Proofs.LogPoleWordEvaluation
import Mathlib.Tactic

/-! Exact field identities for the symbolic trace test. -/

public section
namespace QS.TStar.LogPole.Symbolic
open ChartCalc ChartWords

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F] (k : Constants ℂ)
    (q : Coords F) (φ : ChartRing →ₐ[ℂ] F) {E : Derivation ℂ F F}
    (c : Chart k φ E q) (ht : q.t ≠ 0) (hw : q.w ≠ 0) (hL : q.L ≠ 0)

include c ht hw hL in
theorem scaled_at (T : TermTable) (i j : ℕ)
    (bt : bounded (words T) tWeight i) (bw : bounded (words T) wWeight j) :
    (scaledExpr i j (words T)).inRing (env k q) =
      q.t^i*q.w^j*φ (proj (specialize k T)) := by
  rw [scaled_value,letters_at k q φ c ht hw hL]
  change scaled _ _ _ _ _ q.t q.w _ = _
  rw [scaled_eq _ _ _ _ _ _ _ ht hw _ bt bw,StationaryRows.words_at]
  simp

theorem G_at : G.inRing (env k q) = q.G := by simp [G,Coords.G,sub,Expr.inRing,env,sub_eq_add_neg]
theorem H_at : H.inRing (env k q) = q.H := by
  simp [H,G,P,sub,Expr.inRing,env,Coords.H,Coords.G,Coords.P,sub_eq_add_neg]
include c in
theorem ea_at : ea.inRing (env k q) = E q.a := by
  rw [c.Ea]; simp [ea,Expr.inRing,H_at,env]
include c in
theorem ex_at : ex.inRing (env k q) = E q.x := by
  rw [c.Ex]
  norm_num [ex,sub,Expr.inRing,env,map_div₀,map_ofNat]
  left; ring

variable (δ : Derivation ℂ F F) (hi : ∀ f, δ (φ f) = φ (D k f))
    (c' : Chart k φ (q.w • δ) q)

include hi c' in
private theorem eb_eq :
    (q.w • δ : Derivation ℂ F F) q.b =
      q.b*q.H + q.w^2*(φ (D k (coord .u)) + φ (D k (coord .v)))/2 := by
  let E := (q.w • δ : Derivation ℂ F F)
  have s : q.w*(φ (coord .u)+φ (coord .v)) = 2*q.b := by linear_combination c'.u_eq + c'.v_eq
  have dh := congrArg E s
  rw [E.leibniz,E.leibniz,map_add,show E (2:F) = 0 from E.map_natCast 2,c'.Ew] at dh
  change q.w*(q.w*δ (φ (coord .u))+q.w*δ (φ (coord .v))) +
      (φ (coord .u)+φ (coord .v))*(q.w*q.H) = 2*(E q.b)+q.b*0 at dh
  rw [hi,hi] at dh
  change E q.b = _
  linear_combination -dh/2 + q.H*s/2

include ht hw hL hi c' in
theorem eb_at :
    ebScaled.inRing (env k q) = q.t^2*(q.w • δ : Derivation ℂ F F) q.b := by
  rw [eb_eq k q φ δ hi c']
  simp only [ebScaled,Expr.inRing,env,H_at]
  rw [scaled_at k q φ c' ht hw hL Data.D_u 2 2 (by decide +kernel) (by decide +kernel),
      scaled_at k q φ c' ht hw hL Data.D_v 2 2 (by decide +kernel) (by decide +kernel)]
  rw [D,chartDerivation_coord,chartDerivation_coord,field,field]
  change _ = q.t ^ 2 * (q.b*q.H +
    q.w^2*(φ (proj (specialize k Data.D_u)) + φ (proj (specialize k Data.D_v)))/2)
  norm_num; ring

omit [Algebra ℂ F] in
private theorem mulTerm_inRing (y : ℕ → F) (a b : Expr) :
    (Expr.mulTerm a b).inRing y = a.inRing y*b.inRing y := by
  unfold Expr.mulTerm
  split <;> (try split_ifs) <;> simp_all [Expr.inRing]

omit [Algebra ℂ F] in
private theorem addTerm_inRing (y : ℕ → F) (a b : Expr) :
    (Expr.addTerm a b).inRing y = a.inRing y+b.inRing y := by
  unfold Expr.addTerm
  split <;> (try split_ifs) <;> simp_all [Expr.inRing]

include ht hw hL hi c' in
private theorem diff_en :
    (en.diff speed).inRing (env k q) =
      q.t^2 * (q.w • δ : Derivation ℂ F F) (q.etaNumerator (algebraMap ℂ F k.dl)) -
        q.t^4 * (q.w • δ : Derivation ℂ F F) q.z := by
  let E := (q.w • δ : Derivation ℂ F F)
  change _ = q.t^2 * E _ - q.t^4 * E _
  have two : E (2:F) = 0 := E.map_natCast 2
  have Et : E q.t = q.t*q.G := c'.Et
  have Ew : E q.w = q.w*q.H := c'.Ew
  have Eh : E q.h = q.z := c'.Eh
  have db := eb_at k q φ ht hw hL δ hi c'
  change _ = q.t^2*E q.b at db
  have sa : ea.inRing (env k q) = E q.a := ea_at k q φ c'
  have sx : ex.inRing (env k q) = E q.x := ex_at k q φ c'
  simp only [en,sub,G,P,H,Expr.diff,mulTerm_inRing,addTerm_inRing,Expr.inRing,
    speed,db,sa,sx,env,Coords.etaNumerator,Coords.H,Coords.P,Coords.G,
    map_add,map_neg,map_sub,E.leibniz,E.leibniz_pow,E.map_algebraMap,two,
    smul_eq_mul,nsmul_eq_mul,Eh,Ew,Et]
  norm_num
  ring

include ht hw hL hi c' in
theorem ez_at :
    ezScaled.inRing (env k q) = q.t^4 * (q.w • δ : Derivation ℂ F F) q.z := by
  let E := (q.w • δ : Derivation ℂ F F)
  let N := q.etaNumerator (algebraMap ℂ F k.dl)
  have de : E N = (q.G+2*q.H)*N + q.t*q.w^3*φ (D k (coord .eta)) := by
    dsimp only [N]
    rw [← c'.eta_eq,E.leibniz,E.leibniz,E.leibniz_pow,c'.Ew,c'.Et]
    rw [show E (φ (coord .eta)) = q.w*φ (D k (coord .eta)) by change q.w*δ _ = _; rw [hi]]
    simp [smul_eq_mul,nsmul_eq_mul]; ring
  simp only [ezScaled,sub,Expr.inRing,env,G_at,H_at,en_at,map_ofNat,
    diff_en k q φ ht hw hL δ hi c']
  rw [scaled_at k q φ c' ht hw hL Data.D_e 3 3 (by decide +kernel) (by decide +kernel)]
  have he : D k (coord .eta) = proj (specialize k Data.D_e) := chartDerivation_coord _ _
  rw [← he]
  change q.t^3*q.w^3*φ (D k (coord .eta)) + q.t^2*(q.G+2*q.H)*N +
      -(q.t^2*E N-q.t^4*E q.z) = q.t^4*E q.z
  rw [de]; ring

end QS.TStar.LogPole.Symbolic
