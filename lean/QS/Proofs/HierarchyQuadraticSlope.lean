module

public import QS.Proofs.HierarchyQuadraticVolume

/-! The pure W constraints determine both pure G₂ coefficients since K and its
conjugate are invertible. The transverse trace of G₂ follows from transport. -/

public section

namespace QS.Hierarchy.TaylorAxis

open BishopTube ProfileJet.Fibre DirectionalJets Quadratic
open scoped Topology ComplexConjugate

variable {J : AxisSeries} {x : AxisLetters} {I : Set ℝ} (d : TaylorAxis J x I)

include d

theorem fieldG_mixed {s : ℝ} (hs : s ∈ I) : J .G 1 1 s = g11.value (x s) := by
  obtain ⟨f11,f02,f20⟩ := d.norm_quadratic hs
  obtain ⟨_,_,f01,f10,_,_⟩ := d.onAxis s hs
  obtain ⟨c12,c21⟩ := d.mixed_cubic hs
  have h0 := d.deriv_fixed (fun t ht => (d.onAxis t ht).1) hs
  have h := (d.transport_quadratic hs (d.along_F hs) h0).2.1
  rw [d.deriv_repr (fun t ht => (d.norm_quadratic ht).1) hs,
    d.deriv_repr (p := K false) (fun t ht => (d.onAxis t ht).2.2.1) hs,
    d.deriv_repr (p := K true) (fun t ht => (d.onAxis t ht).2.2.2.1) hs,f02,f20,f01,f10,c12,c21] at h
  exact h

omit d in
private theorem pure_solve (k r p y : ℂ) (hk : k ≠ 0) (h : p = r - 2 * k * y) :
    y = ((1/2 : ℚ) : ℂ) * k⁻¹ * (r-p) := by
  rw [h]
  push_cast
  field_simp
  ring

private theorem pure_bar {s : ℝ} (hs : s ∈ I) : J .W 1 0 s =
    -(2*Complex.I) * (delta true).value (x s) * (omF * K true + omG * g true).value (x s) := by
  obtain ⟨k,g',_,_,omF',omG'⟩ := d.realLetters s hs
  have h := congrArg conj (d.pureW s hs)
  rw [d.bar s hs] at h
  change J .W 1 0 s = conj (2*Complex.I * (x s 1*x s 6-x s 2*x s 5) * (x s 11*x s 1+x s 12*x s 5)) at h
  change J .W 1 0 s = -(2*Complex.I) * (x s 2*x s 5-x s 1*x s 6) * (x s 11*x s 2+x s 12*x s 6)
  rw [h]
  simp [k,g',omF',omG',map_ofNat]

theorem fieldG_pure {s : ℝ} (hs : s ∈ I) :
    J .G 0 2 s = (g02 false).value (x s) ∧ J .G 2 0 s = (g02 true).value (x s) := by
  obtain ⟨f11,f02,f20⟩ := d.norm_quadratic hs
  obtain ⟨hK,hKb,hKi,hKbi⟩ := d.curvature s hs
  obtain ⟨a,b⟩ := d.volume_linear hs
  rw [d.pureW s hs,d.fieldG_mixed hs,f11,f02] at a
  rw [d.pure_bar hs,d.fieldG_mixed hs,f11,f20] at b
  let rest (z : Bool) := (K z).value (x s) * g11.value (x s) +
    2 * (Quadratic.f02 z).value (x s) * (g (!z)).value (x s) - Quadratic.f11.value (x s) * (g z).value (x s) +
    ((1/2 : ℚ) : ℂ) * (K z).value (x s) * (delta z).value (x s)
  let prof (z : Bool) := (delta z).value (x s) * (omF * K z + omG * g z).value (x s)
  have eqA : prof false = rest false - 2 * x s 2 * J .G 0 2 s := by
    apply mul_left_cancel₀ (show 2*Complex.I ≠ 0 by norm_num)
    dsimp only [prof,rest]
    change 2*Complex.I * (_*_) = 2*Complex.I * (x s 1 * _ + 2 * _ * x s 6 - _ * x s 5 + ((1/2 : ℚ):ℂ) * x s 1 * _ - _)
    push_cast
    linear_combination a
  have eqB : prof true = rest true - 2 * x s 1 * J .G 2 0 s := by
    apply mul_left_cancel₀ (show -(2*Complex.I) ≠ 0 by norm_num)
    dsimp only [prof,rest]
    change -(2*Complex.I) * (_*_) = -(2*Complex.I) * (x s 2 * _ + 2 * _ * x s 5 - _ * x s 6 + ((1/2 : ℚ):ℂ) * x s 2 * _ - _)
    push_cast
    linear_combination b
  have ga := pure_solve _ _ _ _ hKb eqA
  have gb := pure_solve _ _ _ _ hK eqB
  rw [← hKbi] at ga
  rw [← hKi] at gb
  exact ⟨ga,gb⟩

theorem octupole_eq {s : ℝ} (hs : s ∈ I) : 2 * J .potential 0 3 s = (octupole false).value (x s) := by
  obtain ⟨f11,_,_⟩ := d.norm_quadratic hs
  obtain ⟨_,_,f01,f10,_,_⟩ := d.onAxis s hs
  have h0 := d.deriv_fixed (fun t ht => (d.onAxis t ht).1) hs
  have h := (d.transport_quadratic hs (d.along_F hs) h0).1
  rw [d.deriv_repr (fun t ht => (d.norm_quadratic ht).2.1) hs,
    d.deriv_repr (p := K false) (fun t ht => (d.onAxis t ht).2.2.1) hs,
    f11,f01,f10,(d.mixed_cubic hs).1,(d.fieldG_pure hs).1] at h
  have he : (g02 false).value (x s) = (g02Base false).value (x s) + 6 * x s 2 * J .potential 0 3 s := h
  change _ = ((1/3 : ℚ) : ℂ) * x s 4 * ((g02 false).value (x s) - (g02Base false).value (x s))
  rw [he,(d.curvature s hs).2.2.2]
  push_cast
  field_simp [(d.curvature s hs).2.1]
  ring

end QS.Hierarchy.TaylorAxis
