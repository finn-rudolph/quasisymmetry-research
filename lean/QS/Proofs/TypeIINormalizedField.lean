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

theorem scaled_parameter_eq (s : PowerSeries K) {π : LaurentSeries K}
    (hs : ofPowerSeries ℤ K s = π) (hn : π ≠ 0) (h : ℤ) (p : Row) (hb : bounded p weightOf h)
    (P : Fin 24 → PowerSeries K) (x : Fin 24 → LaurentSeries K)
    (hx : ∀ i, ofPowerSeries ℤ K (P i) = π^weightOf i * x i) :
    ofPowerSeries ℤ K (scaled p weightOf (fun _ => 0) h 0 s 1 P) = π^h * val x p := by
  have eq := map_scaled (ofPowerSeries ℤ K) p weightOf (fun _ => 0) h 0 s 1 P
  rw [map_one,hs] at eq
  rw [eq]
  have h0 : bounded p (fun _ => 0) 0 := by
    apply List.all_eq_true.mpr
    intro t ht
    simp [weight]
  have e := scaled_eq p weightOf (fun _ => 0) h 0 π 1 hn one_ne_zero x hb h0
  simpa only [one_zpow,mul_one,Function.comp_def,hx] using e

theorem lead_scaled_parameter (s : PowerSeries K) {π : LaurentSeries K}
    (hs : ofPowerSeries ℤ K s = π) (hn : π ≠ 0) (h0 : s.constantCoeff = 0) (h : ℤ) (p : Row) (hb : bounded p weightOf h)
    (x : Fin 24 → LaurentSeries K) (a : Fin 24 → K)
    (hx : ∀ i, RegularLead (π^weightOf i*x i) (a i)) :
    RegularLead (π^h*val x p) (val a (face p weightOf h)) := by
  choose P he ha using hx
  refine ⟨scaled p weightOf (fun _ => 0) h 0 s 1 P, scaled_parameter_eq s hs hn h p hb P x he,?_⟩
  rw [map_scaled, h0,map_one,scaled_zero_one _ _ _ _ _ _ hb]
  congr
  funext i
  exact ha _

theorem normalized_eq (h : ℤ) (p : Row) (hb : bounded p weightOf h)
    (P : Fin 24 → PowerSeries K) (x : Fin 24 → LaurentSeries K)
    (hx : ∀ i, ofPowerSeries ℤ K (P i) = (par K)^weightOf i * x i) :
    ofPowerSeries ℤ K (normalized h p P) = (par K)^h * val x p :=
  scaled_parameter_eq PowerSeries.X PowerSeries.coe_X par_ne_zero h p hb P x hx

theorem lead_normalized (h : ℤ) (p : Row) (hb : bounded p weightOf h)
    (x : Fin 24 → LaurentSeries K) (a : Fin 24 → K)
    (hx : ∀ i, RegularLead ((par K)^weightOf i*x i) (a i)) :
    RegularLead ((par K)^h*val x p) (val a (face p weightOf h)) :=
  lead_scaled_parameter PowerSeries.X PowerSeries.coe_X par_ne_zero PowerSeries.constantCoeff_X h p hb x a hx

@[expose] def withoutEta := (words Data.D_u).filter (fun t => !t.2.contains 6)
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
theorem parameter_leads (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (B p W : LaurentSeries K) (hg : IsGerm k φ B)
    (hp : p ≠ 0) (Lp : RegularLead p 0) (ht : φ (coord .t) = (-1/4)*p^2)
    (hWdef : B*derivative K p = W) (Lw : RegularLead W 1)
    (hE : ∀ g a, RegularLead g a → RegularLead (p*B*derivative K g) 0)
    (hx : 0 ≤ (φ (xMean k)).orderTop) (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    let x := StationaryRows.inputs k φ
    ∀ i, RegularLead (p^weightOf i*x i) ((leading k : Fin 24 → K) i) := by
  let x := StationaryRows.inputs k φ
  let I : Algebra ℚ (LaurentSeries K) := inferInstance
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K (LaurentSeries K)).injective
  have algEq : (DivisionRing.toRatAlgebra : Algebra ℚ (LaurentSeries K)) = I := Subsingleton.elim _ _
  obtain ⟨lc,ld,la,lu,lv⟩ := low_leads_in_parameter k φ B p W hg hp Lp ht hWdef Lw hE hx hy
  have H (j : Fin 3) : φ (proj (xi j)) = (φ (coord (position j)))⁻¹ := by
    apply Eq.symm
    apply inv_eq_of_mul_eq_one_right
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have ht' : p^(-2 : ℤ)*φ (coord .t) = -1/4 := by
    rw [ht,zpow_neg]; push_cast; field_simp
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
    obtain ⟨S,hS,hS0⟩ := Lp
    have hb := lead_scaled_parameter S hS hp hS0 2 withoutEta withoutEta_bound _ _ hz
    rw [eta_face] at hb
    have hrow := StationaryRows.field_at k φ .u
    rw [algEq] at hrow
    change val x (words Data.D_u) = φ (D k (coord .u)) at hrow
    rw [val_withoutEta,hg.2.1] at hrow
    have hdu : RegularLead (B*(p^2*derivative K (φ (coord .u)))) (1 : K) := by
      have he : B*(p^2*derivative K (φ (coord .u))) =
          p*B*derivative K (p*φ (coord .u))-W*(p*φ (coord .u)) := by
        rw [laurentDerivative_mul,← hWdef]; ring
      rw [he]
      simpa using (hE _ _ lu).sub (Lw.mul lu)
    change RegularLead (p^(2 : ℤ)*x 6) (0 : K)
    rw [show p^(2 : ℤ)*x 6 = B*(p^2*derivative K (φ (coord .u)))-p^(2 : ℤ)*val (Function.update x 6 0) withoutEta by
      rw [show B*(p^2*derivative K (φ (coord .u))) = p^2*(B*derivative K (φ (coord .u))) by ring,
        ← hrow,mul_add,zpow_ofNat]; abel]
    simpa only [sub_self] using hdu.sub hb
  · exact noEta _ hi

theorem normalized_leads (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (W : LaurentSeries K) (hg : IsGerm k φ W) (ht : φ (coord .t) = single (2 : ℤ) (-1/4))
    (hw : 0 ≤ W.orderTop) (hw0 : W.coeff 0 = 1) (hx : 0 ≤ (φ (xMean k)).orderTop)
    (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    let x := StationaryRows.inputs k φ
    ∀ i, RegularLead ((par K)^weightOf i*x i) ((leading k : Fin 24 → K) i) := by
  let p := par K
  have hp : derivative K p = 1 := by simp [p,par,derivative_apply,hasseDeriv_single]
  have Lw := regularLead_of_order W hw
  rw [hw0] at Lw
  apply parameter_leads k φ W p W hg par_ne_zero regularLead_p (t_canonical ht)
    (by rw [hp,mul_one]) Lw _ hx hy
  intro g a hg
  convert Lw.mul hg.euler using 1 <;> first | ring | simp

/-- The two normalized position inverses and all fixed letters, in any curvature parameter. -/
theorem normalized_relations (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (p : LaurentSeries K) (pn : p ≠ 0) (ht : φ (coord .t) = (-1/4)*p^2)
    (P : Fin 24 → PowerSeries K)
    (hp : ∀ i, ofPowerSeries ℤ K (P i) = p^weightOf i*StationaryRows.inputs k φ i) :
    (∀ i : Fin 24, i = 0 ∨ i = 7 ∨ 10 ≤ i.val → P i = PowerSeries.C (leading k i)) ∧
    P 1*P 8=1 ∧ P 2*P 9=1 := by
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K _).injective
  let x := StationaryRows.inputs k φ
  have invs (j : Fin 3) : φ (proj (xi j)) = (φ (coord (position j)))⁻¹ := by
    apply Eq.symm; apply inv_eq_of_mul_eq_one_right
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have ht0 : p^(-2 : ℤ)*φ (coord .t) = -1/4 := by
    rw [ht,zpow_neg]; push_cast; field_simp
  have ht7 : p^(2 : ℤ)*φ (proj (xi 0)) = -4 := by
    rw [invs]; change _ * (φ (coord .t))⁻¹ = _
    rw [ht]; push_cast; field_simp
  have eq0 (i : Fin 24) (hi : i = 0 ∨ i = 7 ∨ 10 ≤ i.val) : P i = PowerSeries.C (leading k i) := by
    apply ofPowerSeries_injective (Γ := ℤ)
    rw [hp,ofPowerSeries_C]
    rcases hi with rfl | rfl | hi
    · change p^(-2 : ℤ)*φ (coord .t) = HahnSeries.C (-1/4 : K)
      rw [ht0,map_div₀,map_neg,map_one,map_ofNat]
    · change p^(2 : ℤ)*φ (proj (xi 0)) = HahnSeries.C (-4 : K)
      rw [ht7,map_neg,map_ofNat]
    · fin_cases i <;> norm_num at hi <;>
        simp [x,StationaryRows.inputs,Cert.chartSymbols,symbols,weightOf,leading,
          HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C]
  have mulInv (i j : Fin 24) (he : weightOf i + weightOf j = 0) (hh : x i*x j=1) :
      P i * P j = 1 := by
    apply ofPowerSeries_injective (Γ := ℤ)
    rw [map_mul,map_one,hp,hp,mul_mul_mul_comm,← zpow_add₀ pn,he,hh,zpow_zero,mul_one]
  have hci : P 1*P 8 = 1 := mulInv 1 8 rfl (by change φ (coord .c)*φ (proj (xi 1))=1; rw [← map_mul,Cert.coord_c_mul_inv,map_one])
  have hdi : P 2*P 9 = 1 := mulInv 2 9 rfl (by change φ (coord .d)*φ (proj (xi 2))=1; rw [← map_mul,Cert.coord_d_mul_inv,map_one])
  exact ⟨eq0,hci,hdi⟩

end QS.TStar.TypeIIJets
