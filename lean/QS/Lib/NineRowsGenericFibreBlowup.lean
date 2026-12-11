module

public import QS.Lib.NineRowsGenericFibreValuation
public import Mathlib.FieldTheory.IsAlgClosed.Basic

/-! Normalize two positive weighted coordinates by a common element of
the maximal ideal. This works for valuation rings of any rank. -/

public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

private theorem root_in_ring {E : Type} [Field E] [IsAlgClosed E] (V : ValuationSubring E)
    (z : V) (hz : z ≠ 0) (w : ℕ) (hw : 0 < w) : ∃ r : V, r^w=z := by
  obtain ⟨r,hr⟩ := IsAlgClosed.exists_pow_nat_eq (z : E) hw
  have hr0 : r ≠ 0 := by
    intro H; rw [H,zero_pow (Nat.ne_of_gt hw)] at hr
    exact hz (Subtype.ext hr.symm)
  have hv : r ∈ V := by
    rcases V.mem_or_inv_mem r with H | H
    · exact H
    · obtain ⟨n,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hw)
      have he : (z:E)*(r⁻¹)^n = r := by rw [← hr,pow_succ',inv_pow,mul_assoc,mul_inv_cancel₀ (pow_ne_zero n hr0),mul_one]
      exact he ▸ V.toSubring.mul_mem z.property (pow_mem H n)
  exact ⟨⟨r,hv⟩,Subtype.ext hr⟩

theorem weighted_chart {E : Type} [Field E] [IsAlgClosed E] (V : ValuationSubring E) (z h : V)
    (hz : z ≠ 0) (hh : h ≠ 0) (w v : ℕ) (hw : 0<w) (hv : 0<v)
    (z0 : IsLocalRing.residue V z = 0) (h0 : IsLocalRing.residue V h = 0) :
    ∃ r Z H : V, r ≠ 0 ∧ IsLocalRing.residue V r = 0 ∧ z = r^w*Z ∧ h = r^v*H ∧ (Z=1 ∨ H=1) := by
  obtain ⟨a,ha⟩ := root_in_ring V z hz w hw
  obtain ⟨b,hb⟩ := root_in_ring V h hh v hv
  have ha0 : a ≠ 0 := by intro H; apply hz; rw [← ha,H,zero_pow (Nat.ne_of_gt hw)]
  have hb0 : b ≠ 0 := by intro H; apply hh; rw [← hb,H,zero_pow (Nat.ne_of_gt hv)]
  have ha' : IsLocalRing.residue V a = 0 := by
    exact eq_zero_of_pow_eq_zero (n := w) (by rw [← map_pow,ha,z0])
  have hb' : IsLocalRing.residue V b = 0 := by
    exact eq_zero_of_pow_eq_zero (n := v) (by rw [← map_pow,hb,h0])
  rcases ValuationRing.dvd_total a b with ⟨c,hc⟩ | ⟨c,hc⟩
  · exact ⟨a,1,c^v,ha0,ha',by rw [ha,mul_one],by rw [← hb,hc,mul_pow],Or.inl rfl⟩
  · exact ⟨b,c^w,1,hb0,hb',by rw [← ha,hc,mul_pow],by rw [hb,mul_one],Or.inr rfl⟩

end
end QS.NineRowsGenericFibreProof
