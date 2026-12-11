module

public import QS.Proofs.CurveNoPoleIIJets
public import QS.Proofs.CertCurveCoeffSound
import Mathlib.Tactic

@[expose] public section
namespace QS.CurveNoPoleIIProof
open TStar Cert.Place Cert.Data.M152CurveIiAlt2Series
noncomputable section
variable {k : Constants ℂ} (c : Canonical k)

/-- Simultaneous zeros of all coefficient polynomials in one accepted series window. -/
def WindowZeros (x : ℕ → ℂ) (s : SeriesCert) := ∀ p ∈ s.expected, p.value x = 0

theorem coeff_zero (s : SeriesCert) (hi : s.inputs = inputs) (hs : s.speed = speed)
    (hc : checkSeries .curve s = true) (hr : value c s.residual = 0) :
    WindowZeros (letters c) s := by
  have h := CertCurveCoeffSound.proof s (letters c) (args c) c.W
    (hi ▸ has_inputs c) (hs ▸ speed_value c)
  intro p hp
  obtain ⟨j,hj⟩ := List.mem_iff_getElem?.mp hp
  have hv := ((h.1 hc).2 j p hj).symm
  change p.value (letters c) = (value c s.residual).coeff _ at hv
  simpa only [hr,HahnSeries.coeff_zero] using hv

theorem field_residual {e f : Expr} {z : ChartRing} (he : Models c e (c.φ z))
    (hf : Models c f (c.φ (D k z))) : value c (.add (.deriv e) (.neg f)) = 0 := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  exact ((he.derivative c).add hf.neg).trans (add_neg_cancel _)

theorem row_coeff_zero (s : SeriesCert) (p : Cert.Place.Poly)
    (hi : s.inputs = inputs) (hs : s.speed = speed) (hr : s.residual = chartPolynomial images p)
    (hp : p.num.all (fun t => t.2 < 256^38) = true)
    (hc : checkSeries .curve s = true) (hz : p.value (rawValue c) = 0) :
    WindowZeros (letters c) s := by
  let : CharZero (LaurentSeries ℂ) := charZero_of_injective_algebraMap (algebraMap ℂ _).injective
  apply coeff_zero c s hi hs hc
  rw [hr,polynomial_value c images (rawValue c) (images_value c) p
    (fun t ht => of_decide_eq_true (List.all_eq_true.mp hp t ht)),hz]

theorem stored_row_zeros (p : Cert.Place.Poly) (lo : ℤ) (ps : List Cert.Place.Poly)
    (hp : p.num.all (fun t => t.2 < 256^38) = true)
    (hc : checkSeries .curve (series (chartPolynomial images p) lo ps) = true)
    (hz : p.value (rawValue c) = 0) :
    WindowZeros (letters c) (series (chartPolynomial images p) lo ps) :=
  row_coeff_zero c _ p rfl rfl rfl hp hc hz

end
end QS.CurveNoPoleIIProof
