module

public import QS.Lib.ThreefoldFibreAxisJets
import QS.Lib.CertBranchSubstitution
import Mathlib.Tactic.Ring

/-! Soundness of the two Taylor coefficients and the exceptional remainder.
The comparison is in the actual quotient ring, including when v/a²
specializes to zero. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading Cert Cert.Place
noncomputable section

-- Compare the symbolic and ring evaluators through the two successive field substitutions.
set_option maxHeartbeats 800000 in
theorem axisRowRun_rep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (r : o.Represents A) (side : Bool) (mode : AxisExpansion)
    (w : ℕ → E) (v : ℕ → A) (h : ∀ j, r.rel (w j) (v j))
    (trim : Bool) (hn : trim = true → v 0^mode.order = 0) :
    r.rel (axisRowRun o (if trim then axisCheckedTable o side mode else axisTable o) side mode w) (axisValue side mode v) := by
  let q := v 0*v 1
  let x := (if mode = .exceptional then v 0 else v 0*v 0)*v 2
  let U := if mode = .exceptional then (1:A) else v 3
  let V := if mode = .exceptional then v (if side then 10 else 11) else v 5
  let R₂ := if mode = .exceptional then (0:A) else v 4
  let N := U*q+v 6*x
  let R := R₂*(q*q)+V*x+(v 7*(q*x)+v 8*(x*x))
  let env (e : A) (i : Fin 24) := if i=3 then q else if i=4 then (if side then 1 else N)
    else if i=5 then (if side then N else 1) else if i=6 then e else v (9+i.val)
  let Q := o.mul (w 0) (w 1)
  let X := o.mul (if mode = .exceptional then w 0 else o.mul (w 0) (w 0)) (w 2)
  let U' := if mode = .exceptional then o.rat 1 else w 3
  let V' := if mode = .exceptional then w (if side then 10 else 11) else w 5
  let R₂' := if mode = .exceptional then o.rat 0 else w 4
  let N' := o.add (o.mul U' Q) (o.mul (w 6) X)
  let R' := o.add (o.add (o.mul R₂' (o.mul Q Q)) (o.mul V' X)) (o.add (o.mul (w 7) (o.mul Q X)) (o.mul (w 8) (o.mul X X)))
  let env' (e : E) (i : Fin 24) := if i=3 then Q else if i=4 then (if side then o.rat 1 else N')
    else if i=5 then (if side then N' else o.rat 1) else if i=6 then e else w (9+i.val)
  have hQ : r.rel Q q := r.mul (h _) (h _)
  have hX : r.rel X x := by
    apply r.mul _ (h 2)
    split <;> first | exact h 0 | exact r.mul (h 0) (h 0)
  have h1 : r.rel (o.rat 1) 1 := by simpa only [map_one] using r.rat 1
  have h0 : r.rel (o.rat 0) 0 := by simpa only [map_zero] using r.rat 0
  have hU : r.rel U' U := by dsimp only [U,U']; split <;> first | exact h1 | exact h _
  have hV : r.rel V' V := by dsimp only [V,V']; split <;> exact h _
  have hR₂ : r.rel R₂' R₂ := by dsimp only [R₂,R₂']; split <;> first | exact h0 | exact h _
  have hN : r.rel N' N := r.add (r.mul hU hQ) (r.mul (h 6) hX)
  have hR : r.rel R' R := r.add (r.add (r.mul hR₂ (r.mul hQ hQ)) (r.mul hV hX))
    (r.add (r.mul (h 7) (r.mul hQ hX)) (r.mul (h 8) (r.mul hX hX)))
  have henv {e a} (he : r.rel e a) (j) : r.rel (env' e j) (env a j) := by
    dsimp only [env,env']
    split_ifs <;> first | exact hQ | exact h1 | exact hN | exact he | exact h _
  let run := if trim then axisCheckedTable o side mode else axisTable o
  have ht {e a} (he : r.rel e a) (d S : ℤ) (T : TermTable) :
      r.rel (run (env' e) X d S T) (axisRingTable (env a) x d S T) := by
    have std (T' : TermTable) := RowProgram.table_rep r (henv he) h1 hX d S T'
    by_cases tr : trim=true
    · by_cases mc : mode=.cubic
      · have hx : v 0^2 ∣ x := by refine ⟨v 2,?_⟩; simp [x,mc,sq]
        have hx' : v 0 ∣ x := (dvd_pow_self _ (by decide : 2 ≠ 0)).trans hx
        have hq : v 0 ∣ q := dvd_mul_right _ _
        have nn : v 0 ∣ N := dvd_add (dvd_mul_of_dvd_right hq _) (dvd_mul_of_dvd_right hx' _)
        have ord (j) : v 0^(axisWordOrder side j) ∣ env a j := by
          by_cases hj : j=3
          · subst j; change v 0^1 ∣ q; rw [pow_one]; exact hq
          by_cases hj' : j=(if side then 5 else 4)
          · subst j; cases side <;> simpa [axisWordOrder,env] using nn
          · simp [axisWordOrder,hj,hj']
        have adj := retained_value (v 0) x (env a) side 2 4 d S T (by simpa only [mc,AxisExpansion.order] using hn tr) hx ord
        have e' := std (retainedTable side 2 4 d T)
        rw [adj] at e'
        simp only [run,tr,ite_true,axisCheckedTable,mc]; exact e'
      · simp only [run,tr,ite_true,axisCheckedTable,mc,ite_false]; exact std T
    · simp only [run,tr,ite_false]; exact std T
  let G' := run (env' (o.rat 0)) X 2 2 (if side then Data.D_v else Data.D_u)
  let G := axisRingTable (env 0) x 2 2 (if side then Data.D_v else Data.D_u)
  have hG : r.rel G' G := ht h0 .. 
  let E' := if side then o.add (o.add G' (o.mul N' N')) (o.mul (o.rat (-1)) R')
    else o.add R' (o.mul (o.rat (-1)) (o.add G' (o.mul N' N')))
  let η := if side then (G+N*N)+(-1)*R else R+(-1)*(G+N*N)
  have neg : r.rel (o.rat (-1)) (-1) := by simpa only [map_neg,map_one] using r.rat (-1)
  have hη : r.rel E' η := by
    dsimp only [E',η]
    split
    · exact r.add (r.add hG (r.mul hN hN)) (r.mul neg hR)
    · exact r.add hR (r.mul neg (r.add hG (r.mul hN hN)))
  have eq0 := ht hη 4 8 Data.R0_Xi
  have eq1 := ht hη 5 8 Data.R1_W12
  let rc := (if side then 3 else 9 : ℚ)
  let e0 := run (env' E') X 4 8 Data.R0_Xi
  let e1 := run (env' E') X 5 8 Data.R1_W12
  let a0 := axisRingTable (env η) x 4 8 Data.R0_Xi
  let a1 := axisRingTable (env η) x 5 8 Data.R1_W12
  have small : r.rel (if mode=.cubic then o.add (o.mul (w 9) e1) (o.mul (o.rat rc) e0) else e0)
      (if mode=.cubic then v 9*a1+algebraMap ℚ A rc*a0 else a0) := by
    split
    · exact r.add (r.mul (h 9) eq1) (r.mul (r.rat _) eq0)
    · exact eq0
  change r.rel (if mode=.cubic then o.add (o.mul (w 9) e1) (o.mul (o.rat rc) e0) else e0) _
  convert small using 1
  simp (config := {maxSteps := 200000}) only [axisValue,axisRowRun,ringOps,map_one,map_zero,map_neg]
  rfl

theorem map_axisValue {A B : Type*} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B]
    (f : A →+* B) (side : Bool) (mode : AxisExpansion) (x : ℕ → A) :
    f (axisValue side mode x) = axisValue side mode (f ∘ x) := by
  have id := axisRowRun_rep (RowProgram.ringRepresentation (RingHom.id A)) side mode x x (fun _ => rfl) false (by simp)
  have map := axisRowRun_rep (RowProgram.ringRepresentation f) side mode x (f ∘ x) (fun _ => rfl) false (by simp)
  exact (congrArg f id.symm).trans map

abbrev axisQuadratic {A : Type*} [CommRing A] (t c d y Q W U R V : A) :=
  t^2*c*d*((18+24*U+16*U^2-16*R)*Q^2+16*(y-V)*W)

abbrev axisCubic {A : Type*} [CommRing A] (side : Bool) (t c d y Q W U R V : A) :=
  let z := R*Q^2+V*W
  let u := U*Q
  if side then t^2*c*d*(112*z*Q-45*Q^3+144*z*u-434*Q^2*u-424*Q*u^2-144*u^3-440*Q*y*W-400*u*y*W)
  else t^2*c*d*(176*z*Q+45*Q^3+48*z*u-630*Q^2*u-536*Q*u^2-48*u^3-1160*Q*y*W-816*u*y*W)

abbrev expectValue {A : Type*} [CommRing A] (side : Bool) (mode : AxisExpansion) (v : ℕ → A) :=
  let t := v 9
  let c := v 10
  let d := v 11
  let y := if side then c else d
  match mode with
  | .quadratic => v 0^2*axisQuadratic t c d y (v 1) (v 2) (v 3) (v 4) (v 5)
  | .cubic => v 0^3*axisCubic side t c d y (v 1) (v 2) (v 3) (v 4) (v 5)
  | .exceptional => v 0^2*(t^2*c*d*58*(v 1)^2)

-- Expanding the signed eight-term frozen combinations uses the ring hom ℚ → A on every coefficient.
set_option maxHeartbeats 1200000 in
theorem axisExpected_rep {E A : Type*} [CommRing A] [Algebra ℚ A] {o : TableOps E}
    (r : o.Represents A) (side : Bool) (mode : AxisExpansion)
    (w : ℕ → E) (v : ℕ → A) (h : ∀ j, r.rel (w j) (v j)) :
    r.rel (axisExpected o side mode w) (expectValue side mode v) := by
  have H : r.rel (axisExpected o side mode w) (axisExpected (ringOps A) side mode v) := by
    cases side <;> cases mode
    all_goals
      dsimp [axisExpected,TableOps.sum,List.zipWith]
      repeat' first | apply r.add | apply r.mul | exact r.rat _ | exact h _
  convert H using 1
  cases side <;> cases mode <;>
    norm_num [expectValue,axisExpected,axisCubic,axisQuadratic,TableOps.sum,ringOps,map_ofNat] <;>
    push_cast <;> ring

private theorem exceptional_term_zero {A : Type*} [CommRing A] (v : ℕ → A)
    (hz : v 0^2*v 2=0) (m : ℕ) (h0 : 2 ≤ digit m 0) (h2 : 1 ≤ digit m 2) : mono v m = 0 := by
  rw [Branch.mono_remove v h0]
  have he : digit (m-2*256^0) 2 = digit m 2 := by
    simp only [digit_zero] at h0
    simp only [digit,pow_zero,mul_one,show (256:ℕ)^2=65536 from rfl]
    omega
  rw [Branch.mono_remove v (he ▸ h2 : 1 ≤ digit (m-2*256^0) 2),pow_one,mul_assoc,mul_comm (v 2),hz,mul_zero]

theorem axis_jet_identity {A : Type*} [CommRing A] [Algebra ℚ A] (side : Bool) (mode : AxisExpansion)
    (checked : axisCheck side mode = true) (v : ℕ → A) (hp : ∀ i ∈ axisPairs, v i.1*v i.2=1) (hz : v 0^mode.order=0)
    (he : mode = .exceptional → v 0^2*v 2=0) : axisValue side mode v = expectValue side mode v := by
  let o := axisJetOps mode.order
  let r := axisJetRep v mode.order hz hp
  have var (j : ℕ) : r.rel (cpVar j) (v j) := ordinaryRep_var v j
  have H := r.add (axisRowRun_rep r side mode cpVar v var true (fun _ => hz))
    (r.mul (r.rat (-1)) (axisExpected_rep r side mode cpVar v var))
  let err := o.add (axisSymbolic side mode) (o.mul (o.rat (-1)) (axisExpected o side mode cpVar))
  have hc := checked
  change (match err with | none => false | some poly => _) = true at hc
  obtain ⟨p,hp'⟩ : ∃ p, err = some p := by cases e : err with
    | none => simp [e] at hc
    | some p => exact ⟨p,rfl⟩
  obtain ⟨_,hr⟩ := H p hp'
  have hnum : eval v p.num=0 := by
    unfold Cert.eval
    apply List.sum_eq_zero
    intro a ha
    obtain ⟨t,ht,rfl⟩ := List.mem_map.mp ha
    rw [hp'] at hc
    have H' := List.all_eq_true.mp hc t ht
    simp only [Bool.and_eq_true,beq_iff_eq,decide_eq_true_eq] at H'
    rw [exceptional_term_zero v (he H'.1.1) _ (digit_zero _ ▸ H'.1.2) H'.2,mul_zero]
  rw [Poly.qeval,hnum,mul_zero,map_neg,map_one,neg_one_mul,← sub_eq_add_neg] at hr
  exact sub_eq_zero.mp hr.symm

end
end QS.ThreefoldFibreProof
