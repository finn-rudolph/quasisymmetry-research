module

public import QS.Lib.CurveResidue

/-! The expansion of an integral curve function into a power series in the uniformizer. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}

theorem powerSeries_ext_of_derivative {k : Type*} [Field k] [CharZero k] {f g : PowerSeries k}
    (h0 : PowerSeries.coeff 0 f = PowerSeries.coeff 0 g)
    (hD : PowerSeries.derivative f = PowerSeries.derivative g) : f = g := by
  ext n
  cases n with
  | zero => exact h0
  | succ n =>
    have h := congrArg (PowerSeries.coeff n) hD
    rw [PowerSeries.coeff_derivative, PowerSeries.coeff_derivative] at h
    exact mul_right_cancel₀ (by exact_mod_cast Nat.succ_ne_zero n) h

/-- Reducing the integral Taylor expansion coefficientwise identifies the complex residues
with the coefficients. Its constant term detects units of the valuation ring. -/
theorem exists_integral_parameter_series (hp : IsPlace ν) (htr : Algebra.trdeg ℂ F = 1)
    {p : F} (hpv : ν p = 1) (d : Derivation ℂ F F) (hdp : d p = 1)
    (hd : ∀ x, 0 ≤ ν x → 0 ≤ ν (d x)) :
    ∃ H : valRing ν →+* PowerSeries ℂ,
      (∀ x : valRing ν, PowerSeries.coeff 0 (H x) ≠ 0 ↔ ν (x : F) = 0) ∧
      (∀ c, H (placeConstants hp c) = PowerSeries.C c) ∧
      H ⟨p, (mem_valRing _ _).mpr (by simp [hpv])⟩ = PowerSeries.X ∧
      ∀ (x y : valRing ν), (y : F) = d (x : F) → H y = PowerSeries.derivative (H x) := by
  let E := RingEquiv.ofBijective _ (residueConstants_bijective hp htr)
  let r := E.symm.toRingHom.comp (resMap ν)
  obtain ⟨T,_,hcoeff,hder⟩ := integral_taylor F d hp hd
  let H := (PowerSeries.map r).comp T
  have h0 (x : valRing ν) : PowerSeries.coeff 0 (H x) = r x := by
    change PowerSeries.coeff 0 (PowerSeries.map r (T x)) = _
    rw [PowerSeries.coeff_map]
    apply congrArg r
    apply Subtype.ext
    simpa using hcoeff x 0
  have hD (x y : valRing ν) (hy : (y : F) = d (x : F)) :
      H y = PowerSeries.derivative (H x) := by
    ext n
    simp [H, hder x y hy, PowerSeries.coeff_derivative]
  refine ⟨H, fun x => ?_, fun c => ?_, ?_, hD⟩
  · rw [h0, ← resMap_ne_zero_iff]
    exact E.symm.injective.ne_iff' (map_zero _)
  · apply powerSeries_ext_of_derivative
    · rw [h0, PowerSeries.coeff_zero_eq_constantCoeff, PowerSeries.constantCoeff_C]
      exact E.symm_apply_apply c
    · rw [← hD _ 0 (by change (0 : F) = d (algebraMap ℂ F c); simp), map_zero, PowerSeries.derivative_C]
  · let u : valRing ν := ⟨p,(mem_valRing _ _).mpr (by simp [hpv])⟩
    apply powerSeries_ext_of_derivative
    · rw [h0]
      change E.symm (resMap ν u) = _
      rw [(resMap_eq_zero_iff u).mpr (by change 0 < ν p; simp [hpv]), map_zero]
      simp
    · rw [← hD _ 1 hdp.symm, map_one, PowerSeries.derivative_X]

omit [Algebra ℂ F] in
/-- Any nonzero field element is a power of the uniformizer times an integral unit. -/
theorem exists_uniformizer_mul_unit {p : F} (hp : ν p = 1) {x : F} (hx : x ≠ 0) :
    ∃ (n : ℤ) (u : valRing ν), ν x = n ∧ ν (u : F) = 0 ∧ x = p^n * (u : F) := by
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hx)
  let u := normalizedAt hp n x hn.le
  have hu := (normalizedAt_residue_ne_zero_iff hp n x hn.le).mpr hn.symm
  refine ⟨n,u,hn.symm,(resMap_ne_zero_iff u).mp hu, ?_⟩
  change x = p^n * (p^(-n) * x)
  rw [← mul_assoc,← zpow_add₀ (uniformizer_ne_zero hp), add_neg_cancel,zpow_zero,one_mul]

end QS.TStar
