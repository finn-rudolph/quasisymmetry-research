module

public import QS.Statements.RegularSubwall
import QS.Proofs.RegularChart
import QS.Lib.ValuationLinearSystem
import QS.Proofs.SubwallLinearization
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

/-- Strictly higher order terms form an ideal for every finite cutoff. -/
private def higherOrder (ν : AddValuation F (WithTop ℤ)) (μ : WithTop ℤ) (hμ : μ ≠ ⊤) :
    Ideal (valRing ν) where
  carrier := {a | μ < ν (a : F)}
  zero_mem' := by simpa using lt_top_iff_ne_top.mpr hμ
  add_mem' := fun ha hb => ν.map_lt_add ha hb
  smul_mem' a _ hb := by
    change μ < ν ((a : F) * _)
    rw [ν.map_mul]
    exact hb.trans_le (le_add_of_nonneg_left ((mem_valRing _ _).mp a.2))

/-- First-order congruences of the three even rows, after using the regular trace.
The D-regularity inequality lets the minimum omit D(ℓ−2x). -/
private theorem subwall_linear_forms (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x])
    (hz : ν p.z < 0) (hB : 0 < ν (amp p)) (hn : 0 < ν (normal p))
    (hP : 0 < ν (δ (rate p) - rate p*(p.x-rate p))) (hprof : PolarFace.SubwallProfile k) :
    ∀ i, min (ν (normal p)) (ν (amp p)) <
      ν (((valRing ν).subtype.mapMatrix (boundMatrix p hx) *ᵥ ![normal p,δ (normal p),amp p]) i) := by
  let j := p.polarJet hx.singleton_val.ge hB.le
  let D := derivValRing δ p.regular
  let N := j.l - 2*j.x
  let U := D N
  let μ := min (ν (normal p)) (ν (amp p))
  have hz' : p.z ≠ 0 := by intro he; simp [he] at hz
  have hμ : μ ≠ ⊤ := (lt_of_le_of_lt (min_le_right ..)
    (lt_top_iff_ne_top.mpr (ν.ne_top_iff.mpr (mul_ne_zero p.t_ne (pow_ne_zero 2 hz'))))).ne
  let I := higherOrder ν μ hμ
  let q := Ideal.Quotient.mk I
  let f := q.comp (placeConstants p.place)
  have prod (a v : valRing ν) (ha : μ ≤ ν (a : F)) (hv : 0 < ν (v : F)) :
      q a * q v = 0 := by
    rw [←map_mul]
    apply Ideal.Quotient.eq_zero_iff_mem.mpr
    change μ < ν ((a : F)*(v : F))
    rw [ν.map_mul]
    exact (show μ < μ + ν (v : F) by simpa using WithTop.add_lt_add_left hμ hv).trans_le
      (add_le_add_left ha _)
  have hbμ : μ ≤ ν (j.b : F) := min_le_right .. 
  have hnμ : μ ≤ ν (N : F) := min_le_left .. 
  have hu : 0 < ν (U : F) := p.regular.2 _ hn
  have bs := prod j.b (p.spinParameter hz) hbμ (p.inv_spin_pos hz)
  have hdx := congrArg q (p.polar_slope hx.singleton_val.ge hB.le hz)
  change q (D j.x) = q (j.k.hF-j.x^2+placeConstants p.place (-(k.dl/2))*j.b*p.spinParameter hz) at hdx
  simp only [map_add,map_sub,map_pow,map_mul,mul_assoc,bs,mul_zero,add_zero] at hdx
  have two : D (2 : valRing ν) = 0 := by simpa only [Nat.cast_ofNat] using D.map_natCast 2
  have he : q U = q j.dl - 2*(q j.k.hF-(q j.x)^2) := by
    change q (D (j.l-2*j.x)) = _
    rw [map_sub,D.leibniz,two,smul_zero,add_zero,smul_eq_mul,map_sub,map_mul,map_ofNat,hdx]
    rfl
  have hjl : (j.map q).l = 2*(j.map q).x + q N := by
    change q j.l = 2*q j.x + q (j.l - 2*j.x)
    rw [map_sub,map_mul,map_ofNat]; ring
  have rows := PolarFace.subwall_linearization (j.map q) (q N) (q U) hjl
    (by change q j.dl = 2*(q j.k.hF - (q j.x)^2) + q U; rw [he]; ring)
    (by change (q j.b)^2 = 0; simpa only [pow_two] using prod j.b j.b hbμ hB)
    (prod j.b N hbμ hn) (prod j.b U hbμ hu) (by simpa only [pow_two] using prod N N hnμ hn)
    (by change q j.b*(q j.dp-q j.p*(q j.x-q j.p)) = 0; simpa only [map_mul,map_sub] using prod j.b (j.dp-j.p*(j.x-j.p)) hbμ hP)
    k f rfl hprof
  have faces (r : PolarFace.Row) (hr : PolarFace.Even r) : PolarFace.value (j.map q) r = 0 := by
    obtain ⟨v,hv⟩ := p.even_polar_remainder hz hx.singleton_val.ge hB.le r hr
    rw [←PolarFace.map_value,show PolarFace.value j r = _ from hv,map_mul,map_mul,bs,zero_mul]
  rw [faces .c3 (.inl rfl),faces .h30 (.inr (.inr (.inl rfl))),
    faces .h40 (.inr (.inr (.inr rfl)))] at rows
  have h4 : IsUnit (4 : (valRing ν) ⧸ I) := by rw [←map_ofNat f 4]; exact (IsUnit.mk0 _ (by norm_num)).map f
  have h16 : IsUnit (16 : (valRing ν) ⧸ I) := by rw [←map_ofNat f 16]; exact (IsUnit.mk0 _ (by norm_num)).map f
  have hc := rows.1.symm
  have h3 := h4.mul_right_eq_zero.mp rows.2.1.symm
  have h4' := h16.mul_right_eq_zero.mp rows.2.2.symm
  let v : Fin 3 → valRing ν := ![N,U,j.b]
  have lin (i : Fin 3) : q ((boundMatrix p hx *ᵥ v) i) = 0 := by
    fin_cases i <;> simp [mulVec,dotProduct,Fin.sum_univ_three,boundMatrix,subwallMatrix,v,map_add,
      map_sub,map_mul,map_pow] <;> first | exact hc | exact h3 | exact h4'
  have hv : (valRing ν).subtype ∘ v = ![normal p,δ (normal p),amp p] := by
    funext i; fin_cases i <;> rfl
  intro i
  rw [←hv]
  change μ < ν (((boundMatrix p hx).map (valRing ν).subtype *ᵥ ((valRing ν).subtype ∘ v)) i)
  rw [←RingHom.map_mulVec]
  exact Ideal.Quotient.eq_zero_iff_mem.mp (lin i)

private theorem subwall_false (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hx : ResidueIndep ν ![p.x]) (hz : ν p.z < 0) (hB : 0 < ν (amp p)) : False := by
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let a := p.polarJet hx.singleton_val.ge hB.le
  let j := a.map (resMap ν)
  obtain ⟨hL,hU,hR⟩ := p.subwall_leading hx hz hB
  have hb : j.b = 0 := (resMap_eq_zero_iff _).mpr hB
  have faces := p.residue_face_zero hz hx.singleton_val.ge hB.le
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
    (subwall_linear_forms p hx hz hB hn hP hk)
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
