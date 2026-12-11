module

public import QS.Statements.NoLogPoleTX
import QS.Proofs.LogPoleExclusion
import QS.Proofs.PlaceShiftTX
import QS.Proofs.SurfaceCoordinates
import Mathlib.Algebra.CharP.Algebra

namespace QS

open TStar

/-- The weighted-row exclusion in the bounded chart. The three required rows and
the field expansions for the scaled derivatives are worked out in swarm/X127/log_pole.md. -/
theorem logPole_normalized_rows (k : Constants ℂ) (hdl : k.dl ≠ 0)
    {F : Type} [Field F] [Algebra ℂ F] [CharZero F]
    (φ : ChartRing →ₐ[ℂ] F) (δ : Derivation ℂ F F)
    (hi : ∀ f, δ (φ f) = φ (D k f))
    (hr : ∀ j : Fin 4, φ (row k j) = 0)
    (ν : AddValuation F (WithTop ℤ)) (hν : IsPlace ν)
    (q : LogPole.Coords F) (hc : LogPole.Chart k φ (q.w • δ) q)
    (hn : q.w ≠ 0) (hw : 0 < ν q.w) (ht : 0 < ν q.t)
    (hx : 0 ≤ ν q.x) (ha : 0 ≤ ν q.a) (hb : 0 ≤ ν q.b)
    (hh : 0 ≤ ν q.h) (hz : 0 ≤ ν q.z) (hL : ν q.L = 0)
    (hreg : ∀ f, ν f ≤ ν (q.w * δ f)) : False :=
  LogPole.exclude k hdl φ δ hi hr ν hν.trivial_on_const q hc hn hw ht hx ha hb hh hz hL hreg

/-- A logarithmically regular scale supplies the bounded chart at a position pole. -/
theorem scaledLogPole_rows (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I)
    (F : Type) [Field F] [Algebra ℂ F] [Algebra (FunctionField I) F]
    [IsScalarTower ℂ (FunctionField I) F] (δ : Derivation ℂ F F) (hi : IsInduced k I δ)
    (ν : AddValuation F (WithTop ℤ)) (hν : IsPlace ν)
    (ht : 0 < ν (toExt I F (coord .t))) (hx : 0 ≤ ν (toExt I F (xMean k)))
    (w : F) (hw : w = (toExt I F (coord .t * (coord .c - coord .d)))⁻¹)
    (hwn : w ≠ 0) (hp : 0 < ν w) (hreg : ∀ f, ν f ≤ ν (w * δ f)) : False := by
  let : CharZero F := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  let φ : ChartRing →ₐ[ℂ] F := { __ := toExt I F, commutes' := toExt_const I F }
  obtain ⟨q,qw,qt,hc,x0,a0,b0,h0,z0,L0⟩ :=
    LogPole.chart_of_pole k φ δ hi ν hν ht hx w hw hwn hp hreg
  have hr (j : Fin 4) : φ (row k j) = 0 :=
    (toExt_eq_zero_iff I F _).mpr (hJ (Ideal.subset_span ⟨(0,j),rfl⟩))
  exact logPole_normalized_rows k hdl φ δ hi hr ν hν q (qw ▸ hc)
    (qw ▸ hwn) (qw ▸ hp) (qt ▸ ht) x0 a0 b0 h0 z0 L0 (qw ▸ hreg)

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
