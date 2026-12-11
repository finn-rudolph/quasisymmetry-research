module

public import QS.Proofs.LogPoleExpressions
import Mathlib.Tactic

/-! Relate the integral expressions to the field and row polynomials. -/

@[expose] public section
namespace QS.TStar.LogPole.Symbolic
open ChartCalc ChartWords Cert

section Ring
variable {A : Type*} [CommRing A] [Algebra ℚ A] (y : ℕ → A)

private theorem sum_value (p : List Expr) : (sumExpr p).inRing y = (p.map (Expr.inRing y)).sum := by
  have pair : ∀ es, ((Expr.pairSum es).map (Expr.inRing y)).sum = (es.map (Expr.inRing y)).sum := by
    intro es
    induction es using Expr.pairSum.induct <;> simp [Expr.pairSum,Expr.inRing, *,add_assoc]
  suffices ∀ n, ∀ l : List Expr, (Expr.sumAux n l).inRing y = (l.map (Expr.inRing y)).sum from this _ _
  intro n
  induction n with
  | zero =>
    intro l
    induction l with
    | nil => simp [Expr.sumAux,Expr.inRing]
    | cons a l ih => simpa [Expr.sumAux,Expr.inRing] using congrArg (a.inRing y + ·) ih
  | succ n ih =>
    rintro (_ | ⟨a,_ | ⟨b,l⟩⟩)
    · simp [Expr.sumAux,Expr.inRing]
    · simp [Expr.sumAux]
    · simp [Expr.sumAux,ih,pair,Expr.inRing,add_assoc]

private theorem prod_value (as : List Expr) :
    (as.foldr Expr.mul (.rat 1)).inRing y = (as.map (Expr.inRing y)).prod := by
  induction as with
  | nil => simp [Expr.inRing]
  | cons a as ih => simp [Expr.inRing,ih]

theorem scaled_value (i j : ℕ) (p : Row) :
    (scaledExpr i j p).inRing y =
    scaled p tWeight wWeight i j (y 0) (y 1) (fun a => (letter a).inRing y) := by
  simp only [scaledExpr,sum_value,scaled,List.map_map,Function.comp_def]
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨c,l⟩ _
  simp [scaledTerm,offset,Expr.inRing,prod_value,List.map_map,Function.comp_def]
  ring

theorem kept_value (i j : ℕ) (T : TermTable) (hy : y 0 ^ 2 * y 1 = 0) :
    (scaledExpr i j (words T)).inRing y = (scaledExpr i j (kept i j T)).inRing y := by
  suffices ∀ p : Row, (scaledExpr i j p).inRing y = (scaledExpr i j (p.filter (keep i j))).inRing y
    from this _
  intro p
  simp only [scaledExpr,sum_value,List.map_map]
  induction p with
  | nil => rfl
  | cons u us ih =>
    cases e : keep i j u
    · have ⟨h₁,h₂⟩ : 2 ≤ offset i tWeight u.2 ∧ 0 < offset j wWeight u.2 := by
        simp [keep] at e
        omega
      have hu : (scaledTerm i j u).inRing y = 0 := by
        have hp : y 0 ^ offset i tWeight u.2 * y 1 ^ offset j wWeight u.2 =
            (y 0 ^ 2 * y 1) * (y 0 ^ (offset i tWeight u.2 - 2) * y 1 ^ (offset j wWeight u.2 - 1)) := by
          conv_lhs =>
            rw [← Nat.add_sub_of_le h₁,← Nat.add_sub_of_le (show 1 ≤ offset j wWeight u.2 from h₂)]
          rw [pow_add,pow_add,pow_one]
          ring
        simp [scaledTerm,Expr.inRing,hp,hy]
      simp [e,ih,Function.comp_def,hu] at *
    · simp [e,ih]

end Ring

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F]

/-- Values of the six valuation variables, the bounded centre, the unit inverse,
and the fourteen profile constants in the expression alphabet. -/
noncomputable def env (k : Constants ℂ) (q : Coords F) : ℕ → F
  | 0 => q.t | 1 => q.w | 2 => q.a | 3 => q.b | 4 => q.h | 5 => q.z
  | 6 => q.x | 7 => q.L⁻¹
  | j+8 => algebraMap ℂ F (![k.dl,k.hF,k.hFF,k.hFFF,k.hFFFF,k.omF,k.omG,k.lFF,k.lFG,
      k.lGG,k.mFFF,k.mFFG,k.mFGG,k.mGGG] ⟨j%14,Nat.mod_lt _ (by decide)⟩)

theorem recip_at (k : Constants ℂ) (q : Coords F) (hn : q.L ≠ 0) :
    recip.inRing (env k q) = q.L⁻¹ := by
  simp only [recip,Expr.inRing,env,map_one]
  field_simp
  simp only [Coords.L]
  ring

theorem en_at (k : Constants ℂ) (q : Coords F) :
    en.inRing (env k q) = q.etaNumerator (algebraMap ℂ F k.dl) := by
  simp [en,G,P,H,sub,env,Expr.inRing,Coords.etaNumerator,Coords.G,Coords.P,Coords.H]
  ring

theorem letters_at (k : Constants ℂ) (q : Coords F) (φ : ChartRing →ₐ[ℂ] F)
    {E : Derivation ℂ F F} (c : Chart k φ E q) (ht : q.t ≠ 0) (hw : q.w ≠ 0) (hL : q.L ≠ 0) :
    (fun i => (letter i).inRing (env k q)) =
      fun i => q.t ^ tWeight i * q.w ^ wWeight i * StationaryRows.inputs k φ i := by
  have inv (j : Fin 3) : φ (coord (position j)) * φ (proj (xi j)) = 1 := by
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have it : q.t * φ (proj (xi 0)) = 1 := c.t_eq ▸ inv 0
  have ic : φ (coord .c) * φ (proj (xi 1)) = 1 := inv 1
  have id' : φ (coord .d) * φ (proj (xi 2)) = 1 := inv 2
  have lc : q.L * φ (proj (xi 1)) = 2*q.t*q.w*(1-q.t*q.a) := by
    change (1 - (q.t*q.a)^2) * _ = _
    linear_combination -2*(1-q.t*q.a)*φ (proj (xi 1))*c.c_eq + 2*q.t*q.w*(1-q.t*q.a)*ic
  have ld : q.L * φ (proj (xi 2)) = -2*q.t*q.w*(1+q.t*q.a) := by
    change (1 - (q.t*q.a)^2) * _ = _
    linear_combination 2*(1+q.t*q.a)*φ (proj (xi 2))*c.d_eq - 2*q.t*q.w*(1+q.t*q.a)*id'
  have hu := c.u_eq
  have hv := c.v_eq
  dsimp only [Coords.J] at hu hv
  funext i
  fin_cases i
  · change algebraMap ℚ F 1 = q.t^(-1:ℤ)*q.w^(0:ℤ)*φ (coord .t)
    simp [c.t_eq,ht]
  · change algebraMap ℚ F (1/2) * (q.t*q.a+algebraMap ℚ F 1) =
        q.t^(1:ℤ)*q.w^(1:ℤ)*φ (coord .c)
    simp [c.c_eq]; ring
  · change algebraMap ℚ F (1/2) * (q.t*q.a + -algebraMap ℚ F 1) =
        q.t^(1:ℤ)*q.w^(1:ℤ)*φ (coord .d)
    simp [c.d_eq]; ring
  · change q.x + -(algebraMap ℚ F (1/2) * (algebraMap ℂ F k.dl*q.t)) =
        q.t^(0:ℤ)*q.w^(0:ℤ)*φ (coord .a)
    simp [c.a_eq,map_div₀,map_ofNat]; ring
  · change q.t*q.b + (q.t^2*q.h + -algebraMap ℚ F 2 + -(algebraMap ℂ F k.dl*q.t^2*q.w)) =
        q.t^(1:ℤ)*q.w^(1:ℤ)*φ (coord .u)
    simp
    field_simp [ht] at hu
    linear_combination -hu
  · change q.t*q.b + -(q.t^2*q.h + -algebraMap ℚ F 2 + -(algebraMap ℂ F k.dl*q.t^2*q.w)) =
        q.t^(1:ℤ)*q.w^(1:ℤ)*φ (coord .v)
    simp
    field_simp [ht] at hv
    linear_combination -hv
  · change en.inRing _ = q.t^(1:ℤ)*q.w^(2:ℤ)*φ (coord .eta)
    simpa [en_at] using c.eta_eq.symm
  · change algebraMap ℚ F 1 = q.t^(1:ℤ)*q.w^(0:ℤ)*φ (proj (xi 0))
    simpa using it.symm
  · change (algebraMap ℚ F 2*(algebraMap ℚ F 1 + -(q.t*q.a)))*recip.inRing _ =
        q.t^(-1:ℤ)*q.w^(-1:ℤ)*φ (proj (xi 1))
    rw [recip_at]
    · simp
      field_simp [ht,hw,hL]
      linear_combination -lc
    · exact hL
  · change (algebraMap ℚ F (-2)*(algebraMap ℚ F 1 + q.t*q.a))*recip.inRing _ =
        q.t^(-1:ℤ)*q.w^(-1:ℤ)*φ (proj (xi 2))
    rw [recip_at]
    · simp
      field_simp [ht,hw,hL]
      linear_combination -ld
    · exact hL
  all_goals
    change algebraMap ℂ F _ = q.t^(0:ℤ)*q.w^(0:ℤ)*φ (algebraMap ℂ ChartRing _)
    simp

end QS.TStar.LogPole.Symbolic
