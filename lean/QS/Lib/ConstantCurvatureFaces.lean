module

public import QS.Lib.ConstantCurvatureSystem
public import QS.Lib.ChartExpressions
public import QS.Data.ConstantCurvatureFaces
import QS.Lib.CertElimGcd
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Evaluation of the two chart rows at c/x = 2, d/x = -1 and 1/x = 0.
The remaining velocity coordinates are homogeneous, including their hyperplane at infinity. -/

@[expose] public section
namespace QS.TStar.FixedCurvature

open ChartCalc

def faceExpr (T : TermTable) (n m : ℤ) (y : Fin 24 → Expr) (g : Expr) : Expr :=
  .mul (.rat T.scale) (.sum ((T.chunks.flatten.filter fun t => wt horizontal t.2 == n).map
    fun t => .mul (.mul (.rat t.1) (Expr.chartMon y t.2)) (.pow g (m - wt velocity t.2).toNat)))

private theorem mon_value {F : Type*} [Field F] [CharZero F] (a : ℕ → F) (y : Fin 24 → Expr) (code : ℕ) :
    (Expr.chartMon y code).value a = ((factors code).map (fun i => (y i).value a)).prod := by
  unfold Expr.chartMon
  induction factors code with
  | nil => simp [Expr.value]
  | cons i l ih => simp [Expr.value, ih]

theorem face_value {F : Type*} [Field F] [CharZero F] (a : ℕ → F) (T : TermTable)
    {n m : ℤ} (hb : bounded T n m = true) (y : Fin 24 → Expr) (g : Expr) :
    (faceExpr T n m y g).value a = scaled (algebraMap ℚ F) T n m 0 (g.value a)
      (fun i => (y i).value a) := by
  simp only [faceExpr, Expr.value, Expr.sum_value, List.map_map, Function.comp_def,
    Rat.cast_intCast, mon_value, scaled]
  congr 1
  unfold bounded at hb
  generalize T.chunks.flatten = L at hb ⊢
  have hw : ∀ t ∈ L, wt horizontal t.2 ≤ n := by
    intro t ht
    exact of_decide_eq_true (Bool.and_eq_true_iff.mp (List.all_eq_true.mp hb t ht)).1
  clear hb
  induction L with
  | nil => simp
  | cons t l ih =>
    have h := hw t List.mem_cons_self
    by_cases he : wt horizontal t.2 = n
    · simp [he, ih (fun v hv => hw v (.tail _ hv))]
    · have hz : (n - wt horizontal t.2).toNat ≠ 0 := by omega
      simp [he, hz, ih (fun v hv => hw v (.tail _ hv))]

/-- Assign slots 0,1,2,3 to the velocity U, projective scale g, curvature t and eta.
Unconstrained parameters have individual evaluation slots above 10. -/
def pointExpr (v e : Expr) (i : Fin 24) : Expr :=
  match i.val with
  | 0 => .var 2
  | 1 => .rat 2
  | 2 => .rat (-1)
  | 3 => .rat 1
  | 4 => .var 0
  | 5 => v
  | 6 => e
  | 8 => .rat (1/2)
  | 9 => .rat (-1)
  | j => .var (j+10)

def vExpr : Expr := .add (.mul (.rat 2) (.var 0)) (.mul (.rat 19) (.var 1))

def eExpr : Expr := .mul (.rat (1/12))
  (.add (.mul (.rat 8) (.pow (.var 0) 2)) (.add (.mul (.rat (-197)) (.mul (.var 0) (.var 1)))
    (.mul (.rat (-1555)) (.pow (.var 1) 2))))

def horner (u g : Expr) : List ℤ → Expr
  | [] => .rat 0
  | c :: cs => .add (.mul (.rat c) (.pow g cs.length)) (.mul u (horner u g cs))


private theorem check_xi :
    ((faceExpr Data.R0_Xi 6 4 (pointExpr vExpr eExpr) (.var 1)).add
      (.mul (.rat (2/9)) (.mul (.pow (.var 2) 2) (horner (.var 0) (.var 1) quartic)))).zeroCheck 0 = true := by
  decide +kernel

private theorem check_w21 :
    ((faceExpr Data.R2_W21 7 5 (pointExpr vExpr eExpr) (.var 1)).add
      (.mul (.rat (1/3)) (horner (.var 0) (.var 1) quintic))).zeroCheck 0 = true := by
  decide +kernel

private def accExpr : Expr :=
  let u := Expr.var 0
  let g := Expr.var 1
  let z := pointExpr vExpr (.var 3)
  let c' := Expr.mul (.rat 2) (.add u (.mul (.rat 6) g))
  let d' := Expr.neg (.add vExpr (.mul (.rat (-6)) g))
  .sum [.mul (.rat 2) (.pow g 2),
    .neg (.mul c' (.add u (.mul (.rat 6) g))),
    .neg (.mul d' (.add vExpr (.mul (.rat (-6)) g))),
    .mul (.rat (-2)) (faceExpr Data.D_u 2 2 z g),faceExpr Data.D_v 2 2 z g,
    .mul (.rat (-6)) (.mul g (.add c' (.neg d')))]

private theorem check_acc :
    (accExpr.add (.mul (.rat 3) (.add (.var 3) (.neg eExpr)))).zeroCheck 0 = true := by
  decide +kernel

private theorem bezout {F : Type*} [Field F] [CharZero F] (a : ℕ → F) (g u : Expr)
    (hg : g.value a ≠ 0) (h₄ : (horner u g quartic).value a = 0)
    (h₅ : (horner u g quintic).value a = 0) : False := by
  let φ := Polynomial.eval₂RingHom (algebraMap ℚ F) (u.value a / g.value a)
  let ψ := Int.castRingHom ℚ
  have he (cs : List ℤ) :
      (horner u g cs).value a = (g.value a)^(cs.length-1) * φ ((Cert.upoly cs).map ψ) := by
    induction cs with
    | nil => simp [horner,Expr.value,Cert.upoly]
    | cons c cs ih =>
      cases cs with
      | nil => simp [φ,ψ,horner,Expr.value,Cert.upoly]
      | cons d cs =>
        rw [horner,Expr.value,Expr.value,Expr.value,Expr.value,Expr.value,ih]
        simp only [Cert.upoly, List.foldr_cons, Polynomial.map_add, Polynomial.map_mul,
          Polynomial.map_C, Polynomial.map_X, map_add, map_mul, Polynomial.coe_eval₂RingHom,
          Polynomial.eval₂_C, Polynomial.eval₂_X, φ, ψ, Int.coe_castRingHom, map_intCast,
          Rat.cast_intCast, List.length_cons, Nat.add_sub_cancel, pow_succ]
        field_simp
        <;> ring
  have hc := Cert.coprime_cofactors (p := 101) (by decide +kernel) quartic quintic
    (by decide +kernel) 160 (by decide +kernel)
  obtain ⟨p,q,hpq⟩ := hc
  rw [he] at h₄ h₅
  have e := congrArg φ hpq
  rw [map_add,map_mul,map_mul,map_one,
    (mul_eq_zero.mp h₄).resolve_left (pow_ne_zero _ hg),
    (mul_eq_zero.mp h₅).resolve_left (pow_ne_zero _ hg),mul_zero,mul_zero,add_zero] at e
  exact zero_ne_one e

/-- The normalized fibre over (1/x,c/x)=(0,2) has no projective velocity. -/
theorem empty_double_position {F : Type*} [Field F] [CharZero F] (y : Fin 24 → F) (g : F)
    (h : Equations (algebraMap ℚ F) 0 g y)
    (hc : y 1 = 2) (hd : y 2 = -1) (ha : y 3 = 1)
    (hci : y 8 = 1/2) (hdi : y 9 = -1) (ht : y 0 ≠ 0)
    (hn : g ≠ 0 ∨ y 4 ≠ 0 ∨ y 5 ≠ 0 ∨ y 6 ≠ 0) : False := by
  let a (j : ℕ) : F := if j = 0 then y 4 else if j = 1 then g else if j = 2 then y 0
    else if j = 3 then y 6 else y ⟨(j-10)%24,Nat.mod_lt _ (by decide)⟩
  have v : y 5 = 2 * y 4 + 19*g := by
    have e := h.first
    simp only [tangency,fa,fc,fd,sig,hc,hd,ha] at e
    linear_combination e
  have pt {e : Expr} (he : e.value a = y 6) :
      (fun i => (pointExpr vExpr e i).value a) = y := by
    funext i
    fin_cases i <;> first | exact he | rfl | norm_num [pointExpr, vExpr, Expr.value, a, hc, hd, ha, hci, hdi, v]
  have acc := Expr.value_zero_of_check a (B := 0) (by simp [Cert.mono_zero]) _ check_acc
  have hacc : accExpr.value a = 0 := by
    simp only [accExpr,Expr.sum_value,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,Expr.value,
      face_value a Data.D_u bounded_du,face_value a Data.D_v bounded_dv,pt (e := .var 3) (by simp [Expr.value,a])]
    have e := h.second
    simp only [acceleration,fa,fc,fd,sig,hc,hd,ha] at e
    norm_num [vExpr,Expr.value,a,v] at e ⊢
    linear_combination e
  have he : eExpr.value a = y 6 := by
    simp only [Expr.value, hacc,zero_add] at acc
    change _ * (y 6 + -eExpr.value a) = 0 at acc
    linear_combination -acc / 3
  have rows (T : TermTable) (n m : ℤ) (hb : bounded T n m = true)
      (hz : scaled (algebraMap ℚ F) T n m 0 g y = 0) :
      (faceExpr T n m (pointExpr vExpr eExpr) (.var 1)).value a = 0 := by
    rw [face_value _ _ hb,pt he]
    exact hz
  have eq₄ := Expr.value_zero_of_check a (B := 0) (by simp [Cert.mono_zero]) _ check_xi
  have eq₅ := Expr.value_zero_of_check a (B := 0) (by simp [Cert.mono_zero]) _ check_w21
  have h₄ : (horner (.var 0) (.var 1) quartic).value a = 0 := by
    simp only [Expr.value, rows _ _ _ bounded_xi h.xi,zero_add] at eq₄
    exact (mul_eq_zero.mp ((mul_eq_zero.mp eq₄).resolve_left (by norm_num))).resolve_left
      (pow_ne_zero _ ht)
  have h₅ : (horner (.var 0) (.var 1) quintic).value a = 0 := by
    simp only [Expr.value, rows _ _ _ bounded_w21 h.w21,zero_add] at eq₅
    exact (mul_eq_zero.mp eq₅).resolve_left (by norm_num)
  by_cases hg : g = 0
  · have hu : y 4 = 0 := by
      simp [quartic,horner,Expr.value,a,hg] at h₄
      aesop
    have hv : y 5 = 0 := by simp [v,hu,hg]
    have hη : y 6 = 0 := by rw [← he]; simp [eExpr,Expr.value,a,hu,hg]
    simp [hg,hu,hv,hη] at hn
  · exact bezout a (.var 1) (.var 0) hg h₄ h₅

end QS.TStar.FixedCurvature
