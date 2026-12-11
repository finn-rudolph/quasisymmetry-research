module

public import QS.Proofs.TypeIICanonicalBounds
import QS.Lib.CertChart
import QS.Proofs.StationaryHomogeneous
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets

open HahnSeries LaurentSeries ChartWords ChartCalc ChartCalc.QuadraticJet

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

noncomputable abbrev normalized (h : ℤ) (p : Row) (P : Fin 24 → PowerSeries K) :=
  scaled p weightOf (fun _ => 0) h 0 PowerSeries.X 1 P

theorem normalized_eq (h : ℤ) (p : Row) (hb : bounded p weightOf h)
    (P : Fin 24 → PowerSeries K) (x : Fin 24 → LaurentSeries K)
    (hx : ∀ i, ofPowerSeries ℤ K (P i) = (par K)^weightOf i * x i) :
    ofPowerSeries ℤ K (normalized h p P) = (par K)^h * val x p := by
  have eq := map_scaled (ofPowerSeries ℤ K) p weightOf (fun _ => 0) h 0 PowerSeries.X 1 P
  rw [map_one,show ofPowerSeries ℤ K PowerSeries.X = par K from PowerSeries.coe_X] at eq
  rw [eq]
  have h0 : bounded p (fun _ => 0) 0 := by
    apply List.all_eq_true.mpr
    intro t ht
    simp [weight]
  have e := scaled_eq p weightOf (fun _ => 0) h 0 (par K) 1 par_ne_zero one_ne_zero x hb h0
  simpa only [one_zpow,mul_one,Function.comp_def,hx] using e

theorem lead_normalized (h : ℤ) (p : Row) (hb : bounded p weightOf h)
    (x : Fin 24 → LaurentSeries K) (a : Fin 24 → K)
    (hx : ∀ i, RegularLead ((par K)^weightOf i*x i) (a i)) :
    RegularLead ((par K)^h*val x p) (val a (face p weightOf h)) := by
  choose P he ha using hx
  refine ⟨normalized h p P, normalized_eq h p hb P x he,?_⟩
  rw [normalized, map_scaled, PowerSeries.constantCoeff_X,map_one,scaled_zero_one _ _ _ _ _ _ hb]
  congr
  funext i
  exact ha _

def withoutEta := (words Data.D_u).filter (fun t => !t.2.contains 6)
theorem withoutEta_bound : bounded withoutEta weightOf 2 := by decide +kernel

theorem val_withoutEta {S : Type*} [CommRing S] [Algebra ℚ S] (x : Fin 24 → S) :
    val x (words Data.D_u) = val (Function.update x 6 0) withoutEta + x 6 := by
  have h : (words Data.D_u).filter (fun t => t.2.contains 6) = [(1,[6])] := by decide +kernel
  have eq := List.sum_map_filter_add_sum_map_filter_not
    (fun t : ℚ × Word => t.2.contains 6 = true) (fun t => algebraMap ℚ S t.1 * (t.2.map x).prod) (words Data.D_u)
  rw [add_comm] at eq
  simp only [List.contains_eq_mem] at h
  suffices hi : val x withoutEta = val (Function.update x 6 0) withoutEta by
    rw [← hi]
    simpa [val,withoutEta,h] using eq.symm
  unfold val
  apply congrArg List.sum
  apply List.map_congr_left
  rintro ⟨a,l⟩ hl
  have hn : (6 : Fin 24) ∉ l := by simpa [withoutEta] using (List.mem_filter.mp hl).2
  dsimp only
  congr 2
  apply List.map_congr_left
  intro i hi
  have hne : i ≠ 6 := fun he => hn (he ▸ hi)
  rw [Function.update_of_ne hne]

/-- Degree-zero normalized letters. The field component at η=0 has value one
at this balance, independently of every profile. -/
@[expose] noncomputable def leading (k : Constants ℂ) : Fin 24 → K :=
  symbols (-1/4) (1/2) (1/2) 0 (-1) (-1) 0 (-4) 2 2 (algebraMap ℂ K) k

theorem eta_face (k : Constants ℂ) : val (leading k : Fin 24 → K) (face withoutEta weightOf 2) = 1 := by
  let z : Fin 24 → Expr := ![.rat (-1/4),.rat (1/2),.rat (1/2),.rat 0,.rat (-1),.rat (-1),
    .rat 0,.rat (-4),.rat 2,.rat 2,.var 10,.var 11,.var 12,.var 13,.var 14,.var 15,.var 16,
    .var 17,.var 18,.var 19,.var 20,.var 21,.var 22,.var 23]
  let x : ℕ → K := fun n => (leading k : Fin 24 → K) ⟨n%24,Nat.mod_lt _ (by decide)⟩
  let e := (StationaryRows.wordExpr z (face withoutEta weightOf 2)).add (.rat (-1))
  have hc : e.zeroCheck 0 := by decide +kernel
  have he := Expr.value_zero_of_check x (B := 0) (by simp [Cert.mono_zero]) e hc
  have hz : (fun i => (z i).value x) = leading k := by
    funext i; fin_cases i <;> norm_num [z,x,leading,symbols,Expr.value]
  change (StationaryRows.wordExpr z (face withoutEta weightOf 2)).value x + ((-1 : ℚ) : K) = 0 at he
  rw [StationaryRows.wordExpr_value,hz] at he
  push_cast at he
  linear_combination he

-- The proof matches 24 frozen chart letters against their normalized series.
set_option maxHeartbeats 1200000 in
theorem normalized_leads (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (W : LaurentSeries K) (hg : IsGerm k φ W) (ht : φ (coord .t) = single (2 : ℤ) (-1/4))
    (hw : 0 ≤ W.orderTop) (hw0 : W.coeff 0 = 1) (hx : 0 ≤ (φ (xMean k)).orderTop)
    (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    let x := StationaryRows.inputs k φ
    ∀ i, RegularLead ((par K)^weightOf i*x i) ((leading k : Fin 24 → K) i) := by
  let p := par K
  let x := StationaryRows.inputs k φ
  let hp : p ≠ 0 := par_ne_zero
  let I : Algebra ℚ (LaurentSeries K) := inferInstance
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K (LaurentSeries K)).injective
  have algEq : (DivisionRing.toRatAlgebra : Algebra ℚ (LaurentSeries K)) = I := Subsingleton.elim _ _
  obtain ⟨lc,ld,la,lu,lv⟩ := low_leads k φ W hg ht hw hw0 hx hy
  have H (j : Fin 3) : φ (proj (xi j)) = (φ (coord (position j)))⁻¹ := by
    apply Eq.symm
    apply inv_eq_of_mul_eq_one_right
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have ht' : p^(-2 : ℤ)*φ (coord .t) = -1/4 := by
    rw [t_canonical ht,zpow_neg]; push_cast; field_simp <;> rfl
  have lt' : RegularLead (p^(-2 : ℤ)*φ (coord .t)) (-1/4 : K) := by
    rw [ht']; simpa only [map_neg,map_div₀,map_ofNat,map_one] using regularLead_const (-1/4 : K)
  have linv (e : ℤ) (f : LaurentSeries K) (a : K) (hf : RegularLead (p^e*f) a) (hn : a ≠ 0) :
      RegularLead (p^(-e)*f⁻¹) a⁻¹ := by
    simpa only [zpow_neg,mul_inv_rev,mul_comm] using hf.inv hn
  have noEta (i : Fin 24) (hi : i ≠ 6) : RegularLead (p^weightOf i*x i) ((leading k : Fin 24 → K) i) := by
    have low (f : LaurentSeries K) (a : K) (h : RegularLead (p*f) a) : RegularLead (p^(1 : ℤ)*f) a := by simpa using h
    have scalar (c : ℂ) : RegularLead (p^(0 : ℤ)*φ (algebraMap ℂ ChartRing c)) (algebraMap ℂ K c) := by
      rw [zpow_zero,one_mul,AlgHom.commutes]; exact const_lead _
    have tinv : RegularLead (p^(2 : ℤ)*φ (proj (xi 0))) (-4 : K) := by
      rw [H]; change RegularLead (p^(2 : ℤ)*(φ (coord .t))⁻¹) (-4 : K)
      convert linv (-2) _ _ lt' (by norm_num) using 1 <;> norm_num
    have cj (j : Fin 3) (hj : RegularLead (p*φ (coord (position j))) (1/2 : K)) :
        RegularLead (p^(-1 : ℤ)*φ (proj (xi j))) (2 : K) := by
      rw [H]; convert linv 1 _ _ (low _ _ hj) (by norm_num) using 1 <;> norm_num
    fin_cases i
    · exact lt'
    · exact low _ _ lc
    · exact low _ _ ld
    · exact low _ _ la
    · exact low _ _ lu
    · exact low _ _ lv
    · exact (hi rfl).elim
    · exact tinv
    · exact cj 1 lc
    · exact cj 2 ld
    all_goals exact scalar _
  dsimp only; intro i
  by_cases hi : i = 6
  · subst i
    have hz (i : Fin 24) : RegularLead (p^weightOf i*Function.update x 6 0 i) ((leading k : Fin 24 → K) i) := by
      by_cases h : i = 6
      · subst i
        simp only [Function.update_self,mul_zero]
        change RegularLead (0 : LaurentSeries K) (0 : K)
        simpa only [map_zero] using (regularLead_const (0 : K))
      · rw [Function.update_of_ne h]; exact noEta i h
    have hb := lead_normalized 2 withoutEta withoutEta_bound _ _ hz
    rw [eta_face] at hb
    have hrow := StationaryRows.field_at k φ .u
    rw [algEq] at hrow
    change val x (words Data.D_u) = φ (D k (coord .u)) at hrow
    rw [val_withoutEta,hg.2.1] at hrow
    have hE := zpow_scaled_derivative (p := p) rfl 1 (φ (coord .u))
    norm_num only [Int.reduceAdd,Int.cast_one,zpow_one,zpow_ofNat,pow_one,one_mul] at hE
    have hW := regularLead_of_order W hw
    rw [hw0] at hW
    have hdu : RegularLead (W*(p^2*derivative K (φ (coord .u)))) (1 : K) := by
      rw [hE]
      convert hW.mul (lu.euler.sub lu) using 1 <;> first | rfl | norm_num
    change RegularLead (p^(2 : ℤ)*x 6) (0 : K)
    rw [show p^(2 : ℤ)*x 6 = W*(p^2*derivative K (φ (coord .u)))-p^(2 : ℤ)*val (Function.update x 6 0) withoutEta by
      rw [show W*(p^2*derivative K (φ (coord .u))) = p^2*(W*derivative K (φ (coord .u))) by ring,
        ← hrow,mul_add,zpow_ofNat]; abel]
    simpa only [sub_self] using hdu.sub hb
  · exact noEta _ hi

end QS.TStar.TypeIIJets
