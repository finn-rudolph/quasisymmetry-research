module

public import QS.Statements.RegularSubwall
import QS.Proofs.RegularChart
import QS.Proofs.EightRowsAreFour
import QS.Lib.ValuationLinearSystem
import QS.Proofs.SubwallProfiles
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
    (hP : 0 < ν (δ (rate p) - rate p*(p.x-rate p))) (hprof : PolarFace.SubwallProfile k)
    (hrows : ∀ i, p.point (row8 k i) = 0) :
    ∀ i, min (ν (normal p)) (ν (amp p)) <
      ν (((valRing ν).subtype.mapMatrix (boundMatrix p hx) *ᵥ ![normal p,δ (normal p),amp p]) i) := sorry

private theorem subwall_false (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p)) : False := by
  have hrows (i : Fin 8) := p.vanishes _ ((EightRowsAreFour.proof k).2 i)
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let a := p.polarJet hx.singleton_val.ge hB.le
  let j := a.map (resMap ν)
  obtain ⟨hL,hU,hR⟩ := p.subwall_leading hx hz hB hrows
  have hb : j.b = 0 := (resMap_eq_zero_iff _).mpr hB
  have faces := p.residue_face_zero hz hx.singleton_val.ge hB.le hrows
  have hk := PolarFace.subwall_profile_of_faces (j := j) k rfl
    (hx.transcendental_residue p.place a.x) hb hL hU (faces .c3 (Or.inl (Or.inl rfl)))
    (faces .h30 (Or.inl (Or.inr (Or.inr (Or.inl rfl)))))
    (faces .h40 (Or.inl (Or.inr (Or.inr (Or.inr rfl)))))
  have hn := (resMap_eq_zero_iff (a.l-2*a.x)).mp (by rw [map_sub,map_mul,map_ofNat,sub_eq_zero]; exact hL)
  have hP := (resMap_eq_zero_iff (a.dp-a.p*(a.x-a.p))).mp (by rw [map_sub,map_mul,map_sub,sub_eq_zero]; exact hR)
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
