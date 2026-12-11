module

public import QS.Proofs.LogPoleComparison
import QS.Proofs.LogPoleInduction
import QS.Proofs.LogPoleRowChecks
import QS.Proofs.LogPoleFieldChecks
import Mathlib.Tactic

/-! The weighted log-pole obstruction. The zero threshold and all positive
thresholds use the same finite quotient tests. -/

public section
namespace QS.TStar.LogPole
open ChartCalc ChartWords Symbolic

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F]

private theorem succ_bound {x : WithTop ℤ} {n : ℤ} (h : (n : WithTop ℤ) < x) :
    (↑(n+1) : WithTop ℤ) ≤ x := by
  cases x using WithTop.recTopCoe with
  | top => exact le_top
  | coe i => exact WithTop.coe_le_coe.mpr (by have := WithTop.coe_lt_coe.mp h; omega)

private theorem first_at (k : Constants ℂ) (q : Coords F) :
    Q.inRing (env k q) = first q.a q.b q.h := by
  norm_num [Q,form,Expr.inRing,env,first,quad]; ring

private theorem second_at (k : Constants ℂ) (q : Coords F) :
    Q₁.inRing (env k q) = second q.a q.b q.h := by
  norm_num [Q₁,form,Expr.inRing,env,second]; ring

private theorem fourth_at (k : Constants ℂ) (q : Coords F) :
    Q₃.inRing (env k q) = fourth q.a q.b q.h := by
  norm_num [Q₃,form,Expr.inRing,env,fourth]; ring

private theorem improve (k : Constants ℂ) (hdl : k.dl ≠ 0) (q : Coords F)
    (φ : ChartRing →ₐ[ℂ] F) (δ : Derivation ℂ F F) (hi : ∀ f, δ (φ f) = φ (D k f))
    (hr : ∀ j : Fin 4, φ (row k j) = 0) (c : Chart k φ (q.w • δ) q)
    (v : AddValuation F (WithTop ℤ)) (vc : ∀ c : ℂ, c ≠ 0 → v (algebraMap ℂ F c) = 0)
    (htn : q.t ≠ 0) (hwn : q.w ≠ 0) (hLn : q.L ≠ 0) (hx : 0 ≤ v q.x) (hL : v q.L=0)
    (reg : ∀ f, v f ≤ v ((q.w • δ : Derivation ℂ F F) f))
    (T W n : ℤ) (n0 : 0 ≤ n) (Tpos : 0 < T) (vt : v q.t=T) (vw : v q.w=W)
    (w0 : 4*n < W) (a0 : (n:WithTop ℤ) ≤ v q.a) (b0 : (n:WithTop ℤ) ≤ v q.b)
    (h0 : (↑(2*n):WithTop ℤ) ≤ v q.h) (z0 : (↑(3*n):WithTop ℤ) ≤ v q.z) :
    Above v n q.a ∧ Above v n q.b ∧ Above v (2*n) q.h ∧ Above v (3*n) q.z ∧ 2*T+4*n < W := by
  let E := (q.w • δ : Derivation ℂ F F)
  have Wpos : 0 < W := by omega
  have hy := env_integral k q v vc (vt ▸ WithTop.coe_nonneg.mpr Tpos.le)
    (vw ▸ WithTop.coe_nonneg.mpr Wpos.le) ((WithTop.coe_nonneg.mpr n0).trans a0)
    ((WithTop.coe_nonneg.mpr n0).trans b0) ((WithTop.coe_nonneg.mpr (by omega)).trans h0)
    ((WithTop.coe_nonneg.mpr (by omega)).trans z0) hx hL
  have hp := prices_le k q v T W n 0 vt vw
    (by simpa using a0) (by simpa using b0) (by simpa using h0) (by simpa using z0)
  have rows := row_estimate k q v vc φ c htn hwn hLn T W n vt Tpos n0 hy hp
  obtain ⟨t0,s0,p0⟩ := Symbolic.row0_verified
  obtain ⟨t1,s1,p1⟩ := Symbolic.row1_verified
  obtain ⟨t3,s3,p3⟩ := Symbolic.row3_verified
  have u := rows 4 4 6 Data.R0_Xi Q w0 t0 s0 p0 (hr 0)
  have u1 := rows 2 6 7 Data.R1_W12 Q₁ (by omega) t1 s1 p1 (hr 1)
  have u3 := rows 2 5 8 Data.R3_H04 Q₃ (by omega) t3 s3 p3 (hr 3)
  rw [first_at] at u
  rw [second_at] at u1
  rw [fourth_at] at u3
  obtain ⟨a,b,h⟩ := face_improvement vc a0 (u.lower (by omega)) u1 u3
  have compare (d : ℕ) (f : Expr) (chk : Truncate.zero (rowDrop d 4) f) :
      Above v ((d:ℤ)*T+4*n) (f.inRing (env k q)) :=
    ValuationCutoff.certify v vc _ hy _ _ (row_drop_bound v _ T W n Tpos n0 d 4 w0 hy hp) f chk
  have da := compare 0 _ ea_check
  have db := compare 2 _ eb_check
  have da' : Above v (4*n) (E q.a-(q.h-2*q.a^2)) := by
    simpa [E,sub,Expr.inRing,aLead,ea_at k q φ c,env,sub_eq_add_neg] using da
  have db' : Above v (4*n) (E q.b-(-4*q.a*q.b-3*q.b^2)) := by
    apply (cancel_t q v T vt 2 _ _).mp
    simp only [sub,bLead,Expr.inRing,env,eb_at k q φ htn hwn hLn δ hi c] at db
    convert db using 1
    norm_num [E]
    ring
  obtain ⟨z,ez⟩ := differential_improvement vc E reg n0 c.Eh a b h u da' db'
  exact ⟨a,b,h,z,last_estimate k q v vc δ φ hi c htn hwn hLn hdl T W n vt vw Tpos Wpos n0 hy
    (prices_le k q v T W n 1 vt vw (succ_bound a) (succ_bound b) (succ_bound h) (succ_bound z))
    ez ez_check⟩

theorem exclude (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (φ : ChartRing →ₐ[ℂ] F) (δ : Derivation ℂ F F) (hi : ∀ f, δ (φ f) = φ (D k f))
    (hr : ∀ j : Fin 4, φ (row k j) = 0)
    (ν : AddValuation F (WithTop ℤ)) (vc : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0)
    (q : Coords F) (c : Chart k φ (q.w • δ) q)
    (hn : q.w ≠ 0) (hw : 0 < ν q.w) (ht : 0 < ν q.t)
    (hx : 0 ≤ ν q.x) (ha : 0 ≤ ν q.a) (hb : 0 ≤ ν q.b)
    (hh : 0 ≤ ν q.h) (hz : 0 ≤ ν q.z) (hL : ν q.L = 0)
    (reg : ∀ f, ν f ≤ ν (q.w*δ f)) : False := by
  have htn : q.t ≠ 0 := c.t_eq ▸ (Cert.isUnit_coord_t.map φ).ne_zero
  have hLn : q.L ≠ 0 := ν.ne_top_iff.mp (hL ▸ WithTop.zero_ne_top)
  apply exclude_of_improvement ν q hn htn hw ht ha hb hh hz
  apply improve k hdl q φ δ hi hr c (rescale ν) _ htn hn hLn (integral_rescale ν hx)
  · exact (rescale_coe ν hL).trans (by norm_num)
  · exact fun f => twelve.monotone' (reg f)
  · exact fun c hc => (rescale_coe ν (vc c hc)).trans (by norm_num)

end QS.TStar.LogPole
