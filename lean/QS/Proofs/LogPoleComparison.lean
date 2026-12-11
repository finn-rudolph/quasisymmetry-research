module

public import QS.Proofs.LogPoleCutoff
public import QS.Proofs.LogPoleFieldEvaluation
public import QS.Proofs.LogPoleOrder
import Mathlib.Tactic

/-! Transfer the ordinary and weighted kernel comparisons from the finite
quotient algebra to valuations of the original chart rows. -/

public section
namespace QS.TStar.LogPole.Symbolic
open ChartCalc ChartWords Cert

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F] (k : Constants ℂ)
    (q : Coords F) (v : AddValuation F (WithTop ℤ))
    (vc : ∀ c : ℂ, c ≠ 0 → v (algebraMap ℂ F c) = 0)

omit [CharZero F] in
include vc in
theorem env_integral (ht : 0 ≤ v q.t) (hw : 0 ≤ v q.w) (ha : 0 ≤ v q.a) (hb : 0 ≤ v q.b)
    (hh : 0 ≤ v q.h) (hz : 0 ≤ v q.z) (hx : 0 ≤ v q.x) (hL : v q.L=0) (i : ℕ) :
    0 ≤ v (env k q i) := by
  obtain hi | hi := lt_or_ge i 8
  · interval_cases i <;> first | assumption | (change 0 ≤ v q.L⁻¹; rw [v.map_inv,hL]; simp)
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hi
    rw [Nat.add_comm]
    apply (mem_valRing _ _).mp
    exact (valuationRingConstants v vc _).2

omit [CharZero F] in
theorem prices_le (T W n s : ℤ) (vt : v q.t = T) (vw : v q.w = W)
    (a : (↑(n+s) : WithTop ℤ) ≤ v q.a) (b : (↑(n+s) : WithTop ℤ) ≤ v q.b)
    (h : (↑(2*n+s) : WithTop ℤ) ≤ v q.h) (z : (↑(3*n+s) : WithTop ℤ) ≤ v q.z) :
    ∀ i < 6, (prices T W n s i : WithTop ℤ) ≤ v (env k q i) := by
  intro i hi
  interval_cases i <;> first | assumption | exact vt.ge | exact vw.ge

omit [Algebra ℂ F] [CharZero F] in
theorem cancel_t (T : ℤ) (vt : v q.t = T) (d : ℕ) (r : ℤ) (f : F) :
    Above v ((d:ℤ)*T+r) (q.t^d*f) ↔ Above v r f := by
  rw [Above,Above,v.map_mul,v.map_pow,vt,← WithTop.coe_nsmul,nsmul_eq_mul,WithTop.coe_add]
  exact WithTop.add_lt_add_iff_left WithTop.coe_ne_top

private theorem killed_scale {A : Type} [CommRing A] (y : ℕ → A) (r : ℕ)
    (hd : ∀ m, rowDrop 2 r m = true → mono y m = 0) : y 0^2*y 1 = 0 := by
  have h := hd 258 (by rfl)
  rw [Expr.mono_uncons] at h
  change y 0^2 * mono (fun i => y (i+1)) 1 = 0 at h
  rwa [show (1:ℕ) = 256^0 from rfl,mono_unit] at h

include vc in
theorem row_estimate (φ : ChartRing →ₐ[ℂ] F) {E : Derivation ℂ F F} (c : Chart k φ E q)
    (htn : q.t ≠ 0) (hwn : q.w ≠ 0) (hLn : q.L ≠ 0)
    (T W n : ℤ) (vt : v q.t = T) (Tpos : 0 < T) (n0 : 0 ≤ n)
    (hy : ∀ i, 0 ≤ v (env k q i)) (hp : ∀ i < 6, (prices T W n 0 i : WithTop ℤ) ≤ v (env k q i))
    (r i j : ℕ) (row : TermTable) (f : Expr) (wpos : (r:ℤ)*n < W)
    (bt : bounded (words row) tWeight i) (bw : bounded (words row) wWeight j)
    (chk : rowCheck i j r row f) (van : φ (proj (specialize k row)) = 0) :
    Above v ((r:ℤ)*n) (f.inRing (env k q)) := by
  let p := sub (scaledExpr i j (words row)) ((t.pow 2).mul f)
  have H := ValuationCutoff.of_quotients v vc (env k q) hy _ (rowDrop 2 r)
    (row_drop_bound v _ T W n Tpos n0 2 r wpos hy hp) p (by
      intro A _ _ y hd
      have he := Truncate.zero_spec y hd _ chk
      simpa only [p,sub,Expr.inRing,kept_value y i j row (killed_scale y r hd)] using he)
  simp only [p,sub,Expr.inRing,env,scaled_at k q φ c htn hwn hLn row i j bt bw,van,
    mul_zero,zero_add,v.map_neg] at H
  exact (cancel_t q v T vt 2 _ _).mp H

include vc in
theorem last_estimate (δ : Derivation ℂ F F) (φ : ChartRing →ₐ[ℂ] F)
    (hi : ∀ f, δ (φ f) = φ (D k f)) (c : Chart k φ (q.w • δ) q)
    (htn : q.t ≠ 0) (hwn : q.w ≠ 0) (hLn : q.L ≠ 0) (hdl : k.dl ≠ 0)
    (T W n : ℤ) (vt : v q.t = T) (vw : v q.w = W)
    (Tpos : 0 < T) (Wpos : 0 < W) (n0 : 0 ≤ n)
    (hy : ∀ i, 0 ≤ v (env k q i)) (hp : ∀ i < 6, (prices T W n 1 i : WithTop ℤ) ≤ v (env k q i))
    (ez : Above v (4*n) ((q.w • δ : Derivation ℂ F F) q.z))
    (chk : Truncate.zero zDrop (sub ezScaled traceLead)) : 2*T+4*n < W := by
  by_contra! wle
  have H := ValuationCutoff.certify v vc (env k q) hy _ zDrop
    (z_drop_bound v _ T W n Tpos Wpos n0 wle hy hp) _ chk
  let lead := (algebraMap ℚ F (5/2)*algebraMap ℂ F k.dl)*q.t^2*q.w
  let A := q.t^4 * (q.w • δ : Derivation ℂ F F) q.z
  have near : Above v (2*T+W) (A-lead) := by
    simpa [Above,A,lead,sub_eq_add_neg,sub,traceLead,Expr.inRing,env,
      ez_at k q φ htn hwn hLn δ hi c] using H
  have hz : Above v (2*T+W) A :=
    ((cancel_t q v T vt 4 _ _).mpr ez).lower (by omega)
  have hc : v ((algebraMap ℚ F (5/2))*(algebraMap ℂ F k.dl)) = 0 := by
    rw [v.map_mul,vc _ hdl,add_zero,← RingHom.map_rat_algebraMap (algebraMap ℂ F)]
    exact vc _ (by norm_num)
  have L : Above v (2*T+W) lead := by simpa using hz.sub near
  have value : v lead = ↑(2*T+W) := by
    dsimp only [lead]
    rw [v.map_mul,v.map_mul,hc,zero_add,v.map_pow,vt,vw,← WithTop.coe_nsmul,
      ← WithTop.coe_add,nsmul_eq_mul]; norm_num
  exact (lt_irrefl _) (L.trans_eq value)

end QS.TStar.LogPole.Symbolic
