module

public import QS.Defs.Places
import QS.Proofs.Places
import QS.Proofs.SurfaceCoordinates
import QS.Lib.ValuationTaylor

namespace QS.TStar

/-- The centre derivative has just one potentially polar term at a place where t and x
are bounded. This identity is in the chart ring, before taking the prime quotient. -/
public theorem centre_polar_term (k : Constants ℂ) :
    algebraMap ℂ ChartRing k.hF - xMean k ^ 2 -
      (algebraMap ℂ ChartRing (k.dl / 2) * coord .t) ^ 2 - D k (xMean k) =
      algebraMap ℂ ChartRing k.dl * (coord .t * (coord .c - coord .d)) := by
  have hd : algebraMap ℂ ChartRing k.dl = 2 * algebraMap ℂ ChartRing (k.dl / 2) := by
    rw [← map_ofNat (algebraMap ℂ ChartRing) 2, ← map_mul]
    congr 1
    ring
  simp only [xMean, map_add, Derivation.leibniz, Derivation.map_algebraMap, smul_eq_mul,
    mul_zero, add_zero, D_coord_a, D_coord_t, hd]
  ring

/-- Multiplication by 1/(t(c-d)) exactly compensates the negative shift of D on the
logarithmic-pole branch. The resulting derivation preserves every valuation bound. -/
public theorem regular_scaled_log_pole (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (F : Type) [Field F] [Algebra ℂ F]
    [Algebra (FunctionField I) F] [IsScalarTower ℂ (FunctionField I) F]
    (δ : Derivation ℂ F F) (ν : AddValuation F (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 ≤ ν (toExt I F (coord .t))) (hx : 0 ≤ ν (toExt I F (xMean k)))
    (s : ℤ) (hs : (s : WithTop ℤ) = ν (toExt I F (D k (xMean k)))) (hs0 : s < 0)
    (shift : HasShift ν δ s) :
    let w := (toExt I F (coord .t * (coord .c - coord .d)))⁻¹
    0 < ν w ∧ ν w = ((-s : ℤ) : WithTop ℤ) ∧ ∀ f, ν f ≤ ν (w * δ f) := by
  let π := toExt I F
  let A := (valRing ν).toSubring.comap π
  have mem (f : ChartRing) : f ∈ A ↔ 0 ≤ ν (π f) := mem_valRing ν _
  have hc (b : ℂ) : algebraMap ℂ ChartRing b ∈ A := by
    apply (mem _).mpr
    change 0 ≤ ν (toExt I F (algebraMap ℂ ChartRing b))
    rw [toExt_const]
    exact (mem_valRing ν _).mp ((valuationRingConstants ν hν.trivial_on_const) b).property
  let b := algebraMap ℂ ChartRing k.hF - xMean k ^ 2 - (algebraMap ℂ ChartRing (k.dl / 2) * coord .t) ^ 2
  have hb : 0 ≤ ν (π b) := (mem _).mp (A.sub_mem (A.sub_mem (hc k.hF) (A.pow_mem ((mem _).mpr hx) 2))
    (A.pow_mem (A.mul_mem (hc _) ((mem _).mpr ht)) 2))
  let ty := coord .t * (coord .c - coord .d)
  have hty := congrArg π (centre_polar_term k)
  change π (b - D k (xMean k)) = π (algebraMap ℂ ChartRing k.dl * ty) at hty
  rw [map_sub, map_mul] at hty
  have hbase : ν (π (D k (xMean k))) < ν (π b) := hs ▸ lt_of_lt_of_le (WithTop.coe_lt_zero.mpr hs0) hb
  have he := congrArg ν hty
  have hc0 : ν (π (algebraMap ℂ ChartRing k.dl)) = 0 :=
    (toExt_const I F k.dl) ▸ hν.trivial_on_const k.dl hdl
  rw [ν.map_sub_eq_of_lt_right hbase, ν.map_mul, hc0, zero_add] at he
  have hw : ν (π ty)⁻¹ = ((-s : ℤ) : WithTop ℤ) := by
    rw [ν.map_inv, ← he, ← hs]
    rfl
  refine ⟨hw ▸ WithTop.coe_pos.mpr (neg_pos.mpr hs0), hw, fun f => ?_⟩
  rw [ν.map_mul, hw]
  calc
    ν f = ((-s : ℤ) : WithTop ℤ) + (ν f + (s : WithTop ℤ)) := by
      rw [add_left_comm, ← WithTop.coe_add, neg_add_cancel, WithTop.coe_zero, add_zero]
    _ ≤ _ := add_le_add le_rfl (shift f)

end QS.TStar
