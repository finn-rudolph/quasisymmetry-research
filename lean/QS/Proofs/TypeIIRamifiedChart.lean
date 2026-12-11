module

public import QS.Proofs.TypeIICanonicalBounds
import QS.Proofs.Places
import QS.Lib.LaurentSubstitution
import Mathlib.Tactic

/-! Straightening the curvature before descent through the ramification. -/

public section
namespace QS.TStar.TypeIIJets

open LaurentSubstitution HahnSeries LaurentSeries
variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

private theorem power_lead (a : LaurentSeries K) (j : ℕ) :
    (a^j).leadingCoeff = a.leadingCoeff ^ j := by
  induction j with
  | zero => simp
  | succ j ih => rw [pow_succ,leadingCoeff_mul,ih,pow_succ]

private theorem power_order (a : LaurentSeries K) {i : ℤ} (hi : a.orderTop = (i : WithTop ℤ)) (j : ℕ) :
    (a^j).orderTop = (((j : ℤ)*i : ℤ) : WithTop ℤ) := by
  induction j with
  | zero => simp
  | succ j ih => rw [pow_succ,orderTop_mul,ih,hi,← WithTop.coe_add,Nat.cast_succ,add_mul,one_mul]

private theorem regular_at_zero (a : LaurentSeries K) (h : a.orderTop = 0) :
    RegularLead a a.leadingCoeff := by
  rw [leadingCoeff_at_order a (e := 0) h]
  exact regularLead_of_order a h.ge

/-- Choose the sign of the curvature root by arclength. The resulting degree-n
parameter has differential of residue one in the original Laurent field. -/
private theorem curvature_root (k : Constants ℂ) [IsAlgClosed K]
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) (hg : IsGerm k ψ V)
    (n : ℕ) (hn : 0 < n) (s : LaurentSeries K)
    (hs : s.orderTop = ((n : ℤ) : WithTop ℤ))
    (ht : (ψ (coord .t)).orderTop = ((2*(n : ℤ) : ℤ) : WithTop ℤ))
    (hl : (ψ (ell k)).orderTop = ((-(n : ℤ) : ℤ) : WithTop ℤ))
    (hsl : s.leadingCoeff * (ψ (ell k)).leadingCoeff = -2)
    (hst : 4 * (ψ (coord .t)).leadingCoeff = -s.leadingCoeff ^ 2) :
    ∃ q : PowerSeries K, q.constantCoeff = 0 ∧ PowerSeries.coeff 1 q ≠ 0 ∧
      let p := (ofPowerSeries ℤ K q)^n
      p^2 = -4*ψ (coord .t) ∧ RegularLead (V*derivative K p) 1 := by
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K _).injective
  let t := ψ (coord .t)
  let l := ψ (ell k)
  let A : LaurentSeries K := HahnSeries.C (-4 : K)
  have Aeq : A = -4 := by simp only [A,map_neg,map_ofNat]
  have Ao : A.orderTop = 0 := by simp [A,C_apply,orderTop_single]
  have Ac : A.leadingCoeff = (-4 : K) := by dsimp only [A]; rw [C_apply,leadingCoeff_eq,order_single] <;> norm_num
  obtain ⟨c,hc⟩ := IsAlgClosed.exists_pow_nat_eq s.leadingCoeff hn
  have hsn := leadingCoeff_ne_zero.mpr (orderTop_ne_top.mp (hs ▸ WithTop.coe_ne_top))
  have hcn : c ≠ 0 := fun h => hsn (by simp [← hc,h,hn.ne'])
  have ho : (A*t).orderTop = (((2*n : ℕ) : ℤ) : WithTop ℤ) := by
    rw [orderTop_mul,Ao,zero_add]; simpa only [Nat.cast_mul,Nat.cast_ofNat] using ht
  have hc' : c^(2*n) = (A*t).leadingCoeff := by
    rw [Nat.mul_comm,pow_mul,hc,leadingCoeff_mul,Ac]
    change _ = -4*(ψ (coord .t)).leadingCoeff
    linear_combination hst
  obtain ⟨q,hq0,hq1,hq⟩ := parameter_root (A*t) (2*n) (by omega) ho c hc'
  let Q := ofPowerSeries ℤ K q
  have Qc : Q.coeff 1 = c := by exact (ofPowerSeries_apply_coeff q 1).trans hq1
  have Qo : Q.orderTop = ((1 : ℤ) : WithTop ℤ) := by
    refine le_antisymm (orderTop_le_of_coeff_ne_zero (Qc ▸ hcn)) (le_orderTop_iff_forall.mpr ?_)
    intro j hj
    have hj' := WithTop.coe_lt_coe.mp hj
    rcases show j < 0 ∨ j = 0 by omega with h | rfl
    · exact coeff_ofPowerSeries_of_neg q h
    · exact (ofPowerSeries_apply_coeff q 0).trans ((PowerSeries.coeff_zero_eq_constantCoeff_apply _).trans hq0)
  let p := Q^n
  have p2 : p^2 = -4*t := by simpa only [p,Q,← pow_mul,Nat.mul_comm n 2,Aeq] using hq
  have pc : p.leadingCoeff = s.leadingCoeff := by dsimp only [p]; rw [power_lead,leadingCoeff_at_order Q Qo,Qc,hc]
  have po : p.orderTop = ((n : ℤ) : WithTop ℤ) := by simpa [p] using power_order Q Qo n
  have pn : p ≠ 0 := orderTop_ne_top.mp (po ▸ WithTop.coe_ne_top)
  have dt : -(t*l) = V * derivative K t := by
    rw [← hg.2.1]
    change -(ψ (coord .t)*ψ (ell k)) = ψ (D k (coord .t))
    rw [← map_mul,← map_neg]
    apply congrArg ψ
    rw [ell]
    linear_combination D k (coord .t)*coord_t_mul_curv
  have hD := congrArg (laurentDerivation K) p2
  rw [Derivation.leibniz_pow,Derivation.leibniz] at hD
  simp only [Nat.reduceSub,pow_one,nsmul_eq_mul,smul_eq_mul,map_neg,show laurentDerivation K (4 : LaurentSeries K) = 0 from (laurentDerivation K).map_natCast 4,
    neg_zero,mul_zero,add_zero,laurentDerivation_apply] at hD
  have da : V*derivative K p = (-1/2)*(p*l) := by
    apply mul_left_cancel₀ pn
    linear_combination V/2*hD + 2*dt + l/2*p2
  have hpl := regular_at_zero (p*l) (by rw [orderTop_mul,po,hl,← WithTop.coe_add,add_neg_cancel]; rfl)
  rw [leadingCoeff_mul,pc,hsl] at hpl
  refine ⟨q,hq0,hq1 ▸ hcn,p2,?_⟩
  change RegularLead (V*derivative K p) 1
  rw [da]
  have half : RegularLead (-1/2 : LaurentSeries K) (-1/2) := by
    simpa only [map_div₀,map_neg,map_one,map_ofNat] using regularLead_const (-1/2 : K)
  convert half.mul hpl using 1 <;> norm_num

/-- Straightening gives t = -τ^(2n)/4, with the differential of τ^n a
unit of residue one. Bounded coordinates retain their residues. -/
theorem ramified_chart (k : Constants ℂ) [IsAlgClosed K]
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) (hg : IsGerm k ψ V)
    (n : ℕ) (hn : 0 < n) (s : LaurentSeries K)
    (hs : s.orderTop = ((n : ℤ) : WithTop ℤ))
    (ht : (ψ (coord .t)).orderTop = ((2*(n : ℤ) : ℤ) : WithTop ℤ))
    (hl : (ψ (ell k)).orderTop = ((-(n : ℤ) : ℤ) : WithTop ℤ))
    (hsl : s.leadingCoeff * (ψ (ell k)).leadingCoeff = -2)
    (hst : 4 * (ψ (coord .t)).leadingCoeff = -s.leadingCoeff ^ 2)
    (hx : 0 ≤ (ψ (xMean k)).orderTop) (hy : 0 ≤ (ψ (coord .c - coord .d)).orderTop) :
    ∃ (φ : ChartRing →ₐ[ℂ] LaurentSeries K) (B : LaurentSeries K),
      IsGerm k φ B ∧ φ (coord .t) = (-1/4)*((par K)^n)^2 ∧
      RegularLead (B*derivative K ((par K)^n)) 1 ∧
      RegularLead (φ (xMean k)) ((ψ (xMean k)).coeff 0) ∧
      RegularLead (φ (coord .c - coord .d)) ((ψ (coord .c - coord .d)).coeff 0) := by
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K _).injective
  obtain ⟨q,h0,h1,htq,hW⟩ := curvature_root k ψ V hg n hn s hs ht hl hsl hst
  obtain ⟨L,v,hv,hq,hC,hL,hd⟩ := at_parameter q h0 h1
  let φ : ChartRing →ₐ[ℂ] LaurentSeries K := {
    __ := L.comp ψ.toRingHom
    commutes' := fun r => by
      change L (ψ (algebraMap ℂ ChartRing r)) = _
      rw [AlgHom.commutes,HahnSeries.algebraMap_apply',PowerSeries.algebraMap_apply,ofPowerSeries_C,hC] }
  let B := L V / v
  have hB : B ≠ 0 := div_ne_zero ((map_ne_zero L).mpr hg.2.2.1) hv
  have H := congrArg L htq
  change L (((ofPowerSeries ℤ K q)^n)^2) = _ at H
  rw [map_pow,map_pow,hq,map_mul,map_neg,map_ofNat] at H
  have htc : φ (coord .t) = (-1/4)*((par K)^n)^2 := by
    change L (ψ (coord .t)) = _
    linear_combination H/4
  refine ⟨φ,B,⟨fun f hf => by change L (ψ f) = 0; rw [hg.1 f hf,map_zero],?_,hB,?_⟩,htc,?_,
    hL _ _ (regularLead_of_order _ hx),hL _ _ (regularLead_of_order _ hy)⟩
  · intro f
    change L (ψ (D k f)) = B * derivative K (L (ψ f))
    rw [hg.2.1,map_mul,hd]
    dsimp only [B]
    field_simp
  · rw [htc]
    have hp := power_order (par K) (orderTop_single (a := (1 : ℤ)) (one_ne_zero : (1 : K) ≠ 0)) n
    have hq' : (-1/4 : LaurentSeries K) = C (-1/4 : K)  := by simp only [map_div₀,map_neg,map_one,map_ofNat]
    rw [hq',orderTop_mul,C_apply,orderTop_single (by norm_num),WithTop.coe_zero,zero_add,pow_two,orderTop_mul,hp,← WithTop.coe_add]
    exact WithTop.coe_pos.mpr (by omega)
  · have he := hd ((ofPowerSeries ℤ K q)^n)
    rw [map_pow,hq] at he
    change RegularLead (B*derivative K ((single 1 (1 : K) : LaurentSeries K)^n)) 1
    rw [he,show B*(L (derivative K ((ofPowerSeries ℤ K q)^n))*v) =
        L (V*derivative K ((ofPowerSeries ℤ K q)^n)) by rw [map_mul]; dsimp [B]; field_simp]
    exact hL _ _ hW

end QS.TStar.TypeIIJets
