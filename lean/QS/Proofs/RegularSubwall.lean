module

public import QS.Statements.RegularSubwall
import QS.Proofs.RegularChart
import QS.Proofs.EightRowsAreFour
import QS.Lib.ValuationLinearSystem
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace QS
namespace TStar.RegularChartPoint

open Matrix Polynomial

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private noncomputable abbrev normal (p : RegularChartPoint k δ ν) := p.l - 2*p.x
private noncomputable abbrev amp (p : RegularChartPoint k δ ν) := p.t*p.z^2
private noncomputable abbrev rate (p : RegularChartPoint k δ ν) := δ p.z / p.z

/-- Leading spin-linear combination of R₁, the trace obtained from the η equation,
and the cleared sum of the two velocity equations (M154 REVIEW, item 1). -/
private theorem subwall_mixed_product (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p)) :
    0 < ν (normal p * (3*p.l - 4*p.x)) := sorry

/-- Leading R₁ − t R₂ face on the second root of the mixed product. -/
private theorem subwall_second_root (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p))
    (hL : 0 < ν (3*p.l-4*p.x)) : 0 < ν (3*algebraMap ℂ F k.hF - 5*p.x^2) := sorry

private theorem subwall_normal_pos (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p)) :
    0 < ν (normal p) := by
  by_contra! h
  have hh := subwall_mixed_product p hd hx hz hB
  rw [ν.map_mul] at hh
  have hL : 0 < ν (3*p.l-4*p.x) := by
    by_contra! h'
    exact hh.not_ge (add_nonpos h h')
  let P : Polynomial ℂ := C (3*k.hF) - C 5*X^2
  have hP : P ≠ 0 := by
    intro he
    have hh := congrArg (fun f : Polynomial ℂ => f.coeff 2) he
    simp only [P,coeff_sub,coeff_C,coeff_C_mul,coeff_X_pow,coeff_zero] at hh
    norm_num at hh
  have hv := hx.val_aeval P hP
  simp only [P,map_sub,map_mul,map_pow,aeval_C,aeval_X,map_ofNat] at hv
  exact (subwall_second_root p hd hx hz hB hL).ne' hv

/-- The trace on the first root fixes the derivative of the logarithmic spin rate. -/
private theorem subwall_trace (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hz : ν p.z < 0) (hB : 0 < ν (amp p)) (hn : 0 < ν (normal p)) :
    0 < ν (δ (rate p) - rate p * (p.x-rate p)) := sorry

/-- The common constant coefficient conditions of the two subwall strata. -/
private def SubwallProfile (k : Constants ℂ) : Prop :=
  k.omF = 4 ∧ k.hFF = 5*k.hF ∧ k.lFG = -2*k.omG ∧ k.hF*k.omG = 0 ∧
  k.lFF = -4-k.hF*k.lGG ∧ k.hFFF = 11*k.hF ∧ k.mFGG = -4*k.lGG ∧
  k.mFFF = 8+3*k.hF*k.lGG ∧ k.hFFFF = 6*k.hF ∧ k.mFFG = 6*k.omG ∧ k.hF*k.mGGG = 0

/-- Spin-free coefficients of the eight rows on L = 2X (M154, Step 2). -/
private theorem subwall_profile (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p))
    (hn : 0 < ν (normal p)) (hrows : ∀ i, p.point (row8 k i) = 0) : SubwallProfile k := sorry

/-- Rows 4 C₃, 6 H₃₀, 24 H₄₀ in columns ℓ−2x, D(ℓ−2x), tz². -/
private def subwallMatrix {R : Type*} [CommRing R] (x P h : R) : Matrix (Fin 3) (Fin 3) R :=
  !![6*x, 2, h-4*P^2-6*P*x;
    110*x, 38, 2*x^2+23*h-76*P^2-98*P*x;
    1570*x, 558, 36*x^2+383*h-1116*P^2-1258*P*x]

private theorem subwall_det {R : Type*} [CommRing R] (x P h : R) :
    (subwallMatrix x P h).det = -128*x^3 := by
  simp [det_fin_three,subwallMatrix]
  ring

private noncomputable abbrev boundMatrix (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x]) :=
  subwallMatrix (R := valRing ν)
    ⟨p.x,(mem_valRing _ _).mpr hx.singleton_val.ge⟩
    ⟨rate p,(mem_valRing _ _).mpr (regular_log_derivative p.place δ p.regular p.z)⟩
    (placeConstants p.place k.hF)

/-- First-order congruences of the three even rows, after using the regular trace.
The D-regularity inequality lets the minimum omit D(ℓ−2x). -/
private theorem subwall_linear_forms (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x])
    (hz : ν p.z < 0) (hB : 0 < ν (amp p)) (hn : 0 < ν (normal p))
    (hP : 0 < ν (δ (rate p) - rate p*(p.x-rate p))) (hprof : SubwallProfile k)
    (hrows : ∀ i, p.point (row8 k i) = 0) :
    ∀ i, min (ν (normal p)) (ν (amp p)) <
      ν (((valRing ν).subtype.mapMatrix (boundMatrix p hx) *ᵥ ![normal p,δ (normal p),amp p]) i) := sorry

private theorem subwall_false (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p)) : False := by
  have hn := subwall_normal_pos p hd hx hz hB
  have hP := subwall_trace p hd hz hB hn
  have hrows (i : Fin 8) := p.vanishes _ ((EightRowsAreFour.proof k).2 i)
  have hk := subwall_profile p hd hx hz hB hn hrows
  have hdet : ν ((boundMatrix p hx).det : F) = 0 := by
    have hc := p.place.trivial_on_const (-128) (by norm_num)
    simp only [map_neg,map_ofNat,ν.map_neg] at hc
    rw [boundMatrix,subwall_det]
    change ν (-128*p.x^3) = 0
    simpa only [ν.map_mul,ν.map_pow,ν.map_neg,hx.singleton_val,nsmul_zero,add_zero] using hc
  have hz' : p.z ≠ 0 := by intro he; simp [he] at hz
  have hfin := ν.ne_top_iff.mpr (mul_ne_zero p.t_ne (pow_ne_zero 2 hz'))
  have hμ : min (ν (normal p)) (ν (amp p)) ≠ ⊤ :=
    (lt_of_le_of_lt (min_le_right ..) (lt_top_iff_ne_top.mpr hfin)).ne
  have H := (valuation_mulVec_gt_iff (boundMatrix p hx) _ hdet hμ).mp
    (subwall_linear_forms p hx hz hB hn hP hk hrows)
  exact (lt_min (H 0) (H 2)).false

end TStar.RegularChartPoint

open TStar

public theorem RegularSubwall.proof : RegularSubwall := by
  intro k hd I hI hJ _ _ F _ _ _ _ _ δ hi ν hp val ht hr hx hz hB
  let p := RegularChartPoint.ofPrime I hJ hi hp hr ht
  apply RegularChartPoint.subwall_false p hd hx hz
  change 0 < ν (p.point (coord .t * spin k^2)) at hB
  rwa [map_mul,map_pow] at hB

end QS
