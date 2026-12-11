module

public import QS.Lib.ThreefoldFibreAxisJets
public import QS.Lib.ThreefoldFibreAxisAcceleration
public import QS.Lib.ThreefoldFibreTiltedPoint
public import QS.Lib.BigradedWordUnits
import QS.Lib.CertChart
import QS.Proofs.Places
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The coordinate ρ is the actual nonpolar acceleration. Translating η by
a constant adds that constant in Dᵤ and subtracts it in Dᵥ. The homogeneous
table evaluators therefore recover the stated axis substitution exactly. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place RowProgram
noncomputable section

abbrev sideField (s : Bool) := if s then Data.D_v else Data.D_u
abbrev clearEta {A : Type*} [Zero A] (v : Fin 24 → A) (i : Fin 24) := if i=6 then 0 else v i

private theorem eta_symbolic (s : Bool) :
    let o := ordinaryOps
    let raw := fun j : Fin 24 => cpVar j
    let zero := fun j : Fin 24 => if j=6 then o.rat 0 else raw j
    samePoly (tableExpression o raw (sideField s)) (o.add (tableExpression o zero (sideField s))
      (o.mul (o.rat (if s then -1 else 1)) (raw 6))) = true := by
  cases s <;> decide +kernel

theorem field_translate_eta {R : Type*} [CommRing R] [Algebra ℚ R] (s : Bool) (raw : Fin 24 → R) :
    (sideField s).eval raw = (sideField s).eval (clearEta raw) + (if s then -1 else 1)*raw 6 := by
  let x (j : ℕ) := if h : j < 24 then raw ⟨j,h⟩ else 0
  let r := ordinaryRep x
  have hraw (j : Fin 24) : r.rel (cpVar j) (raw j) := by simpa [x,j.isLt] using ordinaryRep_var x j
  have hzero (j : Fin 24) : r.rel (if j=6 then ordinaryOps.rat 0 else cpVar j) (clearEta raw j) := by
    unfold clearEta
    split <;> first | exact hraw _ | simpa only [map_zero] using r.rat 0
  have H := samePoly_sound x (tableExpression_rep r _ _ hraw _) (r.add (tableExpression_rep r _ _ hzero _)
    (r.mul (r.rat (if s then -1 else 1)) (hraw 6))) (eta_symbolic s)
  cases s <;> simpa only [Bool.false_eq_true,ite_false,ite_true,map_neg,map_one] using H

theorem axis_scale_table {F : Type*} [Field F] [Algebra ℚ F] (T : TermTable) (n : ℕ) (S : ℤ)
    (hf : RowProgram.fits T n S) (raw v : Fin 24 → F) (x : F) (hx : x ≠ 0)
    (hv : ∀ i, v i = x^velocityWeight i*raw i) : axisRingTable v x n S T = x^n*T.eval raw := by
  let u := Units.mk0 x hx
  let o := ringOps F
  let r := ringRepresentation (RingHom.id F)
  have h := tableValue_units r (v := v) (x := v) (fun _ => rfl) 1 u rfl rfl T n S hf
  have h' := table_rep r (v := v) (x := v) (fun _ => rfl) (Z := (1:F)) (H := x) (z := (1:F)) (h := x) rfl rfl (n:ℤ) S T
  have hu : unscale 1 u v = raw := by
    funext i
    rw [unscale,hv]
    have hi : rowLetterWeight 0 i = (velocityWeight i : ℤ) := by fin_cases i <;> rfl
    rw [hi,scaleFactor,one_zpow,mul_one,zpow_neg,zpow_natCast,Units.val_inv_eq_inv_val,Units.val_pow_eq_pow_val]
    change (x^_)⁻¹*(x^_*raw i) = _
    rw [← mul_assoc,inv_mul_cancel₀ (pow_ne_zero _ hx),one_mul]
  rw [hu,scaleFactor,one_zpow,mul_one,zpow_natCast,Units.val_pow_eq_pow_val] at h
  exact h'.symm.trans h

private theorem fits_sideField (s : Bool) : RowProgram.fits (sideField s) 2 2 := by
  cases s
  · exact fits_field 4
  · exact fits_field 5

abbrev axisN (side : Bool) : Fin 24 := if side then 5 else 4
abbrev axisV (side : Bool) : Fin 24 := if side then 4 else 5

theorem axis_normalized_rows {F : Type*} [Field F] [Algebra ℚ F]
    (s : Bool) (mode : AxisExpansion) (w : ℕ → F) (raw : Fin 24 → F) (x q N R : F)
    (hx : x ≠ 0) (heat : w 0*w 1=q)
    (hscale : (if mode = .exceptional then w 0 else w 0*w 0)*w 2=x)
    (hN : (if mode = .exceptional then 1 else w 3)*q+w 6*x=N)
    (hR : (if mode = .exceptional then 0 else w 4)*(q*q)+(if mode = .exceptional then w (if s then 10 else 11) else w 5)*x+
      (w 7*(q*x)+w 8*(x*x))=R)
    (hq : q=x*raw 3) (hN' : N=x*raw (axisN s)) (hV : x*raw (axisV s)=1)
    (hR' : R=x^2*((sideField s).eval raw+(raw (axisN s))^2))
    (base : ∀ j : Fin 24, j ≠ 3 → j ≠ 4 → j ≠ 5 → j ≠ 6 → w (9+j.val)=raw j)
    (r0 : Data.R0_Xi.eval raw=0) (r1 : Data.R1_W12.eval raw=0) : axisValue s mode w=0 := by
  let env (e : F) (i : Fin 24) := if i=3 then q else if i=4 then (if s then 1 else N)
    else if i=5 then (if s then N else 1) else if i=6 then e else w (9+i.val)
  have hv (i : Fin 24) (e : F) :
      env (x^2*e) i = x^velocityWeight i*(if i=6 then e else raw i) := by
    by_cases ha : i=3
    · subst i; change q=x^1*raw 3; rw [pow_one]; exact hq
    by_cases hu : i=4
    · subst i; cases s <;> simp [env,velocityWeight,axisN,axisV] at hN' hV ⊢ <;> first | exact hN' | exact hV.symm
    by_cases hw : i=5
    · subst i; cases s <;> simp [env,velocityWeight,axisN,axisV] at hN' hV ⊢ <;> first | exact hN' | exact hV.symm
    by_cases he : i=6
    · subst i; rfl
    · have h0 : velocityWeight i=0 := by fin_cases i <;> simp_all [velocityWeight]
      simp only [env,ha,hu,hw,he,ite_false,h0,pow_zero,one_mul,base i ha hu hw he]
  have hF : axisRingTable (env 0) x 2 2 (sideField s) = x^2*(sideField s).eval (clearEta raw) := by
    apply axis_scale_table _ _ _ (fits_sideField s) _ _ _ hx
    intro j
    simpa only [mul_zero] using hv j 0
  have E : (if s then axisRingTable (env 0) x 2 2 (sideField s)+N*N-R
      else R-(axisRingTable (env 0) x 2 2 (sideField s)+N*N)) = x^2*raw 6 := by
    rw [hF,hR',hN',field_translate_eta s raw]
    cases s <;> simp only [Bool.false_eq_true,ite_false,ite_true] <;> ring
  have allraw (j : Fin 24) : env (x^2*raw 6) j = x^velocityWeight j*raw j := by
    rw [hv]
    by_cases e : j=6 <;> simp [e]
  have h0 := axis_scale_table Data.R0_Xi 4 8 (fits_lower 0) raw _ x hx allraw
  have h1 := axis_scale_table Data.R1_W12 5 8 (fits_lower 1) raw _ x hx allraw
  rw [r0,mul_zero] at h0
  rw [r1,mul_zero] at h1
  unfold axisValue axisRowRun
  dsimp only [ringOps]
  simp only [map_zero,map_one,map_neg,neg_one_mul,← sub_eq_add_neg,heat,hscale,hN,hR]
  change (if mode = .cubic then w 9*axisRingTable (env _) x 5 8 Data.R1_W12+
    _*axisRingTable (env _) x 4 8 Data.R0_Xi else axisRingTable (env _) x 4 8 Data.R0_Xi)=0
  change axisRingTable (env (x^2*raw 6)) x 4 8 Data.R0_Xi = 0 at h0
  change axisRingTable (env (x^2*raw 6)) x 5 8 Data.R1_W12 = 0 at h1
  rw [E,h0,h1]
  split <;> ring

end
end QS.ThreefoldFibreProof
