module

public import QS.Statements.NoLogPoleTX
import QS.Proofs.LogPoleReduction
import QS.Proofs.PlaceShiftTX

namespace QS

open TStar

/-- Weighted raw-row exclusion in the logarithmically regular scaled field.
The rows force the residues of the normalized position sum and its jets to vanish,
and the trace difference and two differentiated rows exclude the remaining scale. -/
theorem scaledLogPole_rows (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I)
    (F : Type) [Field F] [Algebra ℂ F] [Algebra (FunctionField I) F]
    [IsScalarTower ℂ (FunctionField I) F] (δ : Derivation ℂ F F) (hi : IsInduced k I δ)
    (ν : AddValuation F (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 < ν (toExt I F (coord .t))) (hx : 0 ≤ ν (toExt I F (xMean k)))
    (w : F) (hw : w = (toExt I F (coord .t * (coord .c - coord .d)))⁻¹)
    (hwn : w ≠ 0) (hp : 0 < ν w) (hreg : ∀ f, ν f ≤ ν (w * δ f)) : False := sorry

public theorem NoLogPoleTX.proof : NoLogPoleTX := by
  intro k hdl I hI hJ hD hm hdim F _ _ _ _ _ δ hi ν hν val ht hx hdx hle
  obtain ⟨s, hs, hshift, _⟩ := PlaceShiftTX.proof k I hI hJ hD hm hdim F δ hi ν hν ht hx
  change (s : WithTop ℤ) = min _ _ at hs
  rw [min_eq_right hle] at hs
  have hs0 := WithTop.coe_lt_zero.mp (hs.trans_lt hdx)
  have hx0 : 0 ≤ ν (toExt I F (xMean k)) := hx.1 0
  obtain ⟨hp, hwv, hreg⟩ := regular_scaled_log_pole k hdl I F δ ν hν ht.le hx0 s hs hs0 hshift.1
  have hwn : (toExt I F (coord .t * (coord .c - coord .d)))⁻¹ ≠ 0 := by
    intro hz
    rw [hz,ν.map_zero] at hwv
    exact WithTop.coe_ne_top hwv.symm
  exact scaledLogPole_rows k hdl I hJ F δ hi ν hν ht hx0 _ rfl hwn hp hreg

end QS
