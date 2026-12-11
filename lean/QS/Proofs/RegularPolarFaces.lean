module

public import QS.Lib.PolarRowConsequences
public import QS.Proofs.FrenetHarmonicLayer
public import QS.Proofs.RegularChart
public import QS.Data.RegularPolarFaces
public import QS.Statements.EightRowsAreFour
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

public section
namespace QS.TStar

namespace PolarFace

@[expose] def mapConstants {K R : Type*} (f : K → R) (k : Constants K) : Constants R where
  dl := f k.dl
  hF := f k.hF
  hFF := f k.hFF
  hFFF := f k.hFFF
  hFFFF := f k.hFFFF
  omF := f k.omF
  omG := f k.omG
  lFF := f k.lFF
  lFG := f k.lFG
  lGG := f k.lGG
  mFFF := f k.mFFF
  mFFG := f k.mFFG
  mFGG := f k.mFGG
  mGGG := f k.mGGG

@[expose] def Jet.map {R S : Type*} (j : Jet R) (f : R → S) : Jet S :=
  ⟨f j.b, f j.x, f j.l, f j.p, f j.dl, f j.ddl, f j.dp, f j.ddp, mapConstants f j.k⟩

theorem map_value {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (j : Jet R) (r : Row) :
    f (value j r) = value (j.map f) r := by
  cases r <;> simp only [value,c3,w11,w30,w31,h30,h31,h32,h33,h40,h41,h42,h43,h44,Jet.map,mapConstants,map_add,map_sub,map_mul,map_pow,map_neg,map_ofNat]

/-- The four rows with even parity and a spin-free layer at the subwall. -/
@[expose] def Even (r : Row) : Prop := r = .c3 ∨ r = .w31 ∨ r = .h30 ∨ r = .h40

end PolarFace

namespace RegularChartPoint

open PolarFace

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

noncomputable abbrev spinLog (p : RegularChartPoint k δ ν) := δ p.z / p.z
noncomputable abbrev spinAmplitude (p : RegularChartPoint k δ ν) := p.t*p.z^2

theorem inv_spin_pos (p : RegularChartPoint k δ ν) (hz : ν p.z < 0) : 0 < ν p.z⁻¹ := by
  have hz' : p.z ≠ 0 := by intro h; simp [h] at hz
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hz')
  rw [ν.map_inv,←hn]
  change ((0 : ℤ) : WithTop ℤ) < ((-n : ℤ) : WithTop ℤ)
  exact WithTop.coe_lt_coe.mpr (neg_pos.mpr (WithTop.coe_lt_coe.mp (hn ▸ hz)))

noncomputable abbrev spinParameter (p : RegularChartPoint k δ ν) (hz : ν p.z < 0) : valRing ν :=
  ⟨p.z⁻¹,(mem_valRing _ _).mpr (p.inv_spin_pos hz).le⟩

/-- The integral jet coordinates before taking residues or truncating the normals. -/
@[expose] noncomputable def polarJet (p : RegularChartPoint k δ ν)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) : Jet (valRing ν) :=
  let D := derivValRing δ p.regular
  let l : valRing ν := ⟨p.l,(mem_valRing _ _).mpr p.l_bounded⟩
  let P : valRing ν := ⟨spinLog p,(mem_valRing _ _).mpr (regular_log_derivative p.place δ p.regular _)⟩
  ⟨⟨spinAmplitude p,(mem_valRing _ _).mpr hB⟩,⟨p.x,(mem_valRing _ _).mpr hx⟩,
    l,P,D l,D (D l),D P,D (D P),mapConstants (placeConstants p.place) k⟩

private noncomputable def polarCoords (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) : ℕ → valRing ν
  | 0 => ⟨spinAmplitude p,(mem_valRing _ _).mpr hB⟩
  | 1 => spinParameter p hz
  | i+2 => ⟨Frenet.Expansion.coords p (i+2),(mem_valRing _ _).mpr (Frenet.Expansion.higher_integral p hx i)⟩

private theorem raw_polar_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) (w : Frenet.Polar.FieldRow)
    (hw : Cert.eval (Frenet.Expansion.coords p) w.expanded = 0) :
    ∃ u : valRing ν, value (p.polarJet hx hB) w.row =
      (p.polarJet hx hB).b^w.chart.ampFactor * spinParameter p hz * u := by
  have hn : p.z ≠ 0 := by intro h; simp [h] at hz
  exact Frenet.Polar.integral_remainder p hn (polarCoords p hz hx hB) rfl rfl (fun _ => rfl)
    w hw (placeConstants p.place k.dl)

/-- The radial row has a remainder divisible by both the amplitude and the reciprocal spin. -/
theorem radial_polar_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) :
    let j := polarJet p hx hB
    ∃ u : valRing ν, value j .c3 = j.b * spinParameter p hz * u := by
  have hn : p.z ≠ 0 := by intro h; simp [h] at hz
  simpa only [Frenet.Polar.FieldRow.row,Frenet.Polar.FieldRow.chart, Frenet.Layer.Chart.ampFactor,
    ite_true,pow_one] using raw_polar_remainder p hz hx hB .radial (Frenet.Expansion.field_radial_zero p hn)

private theorem odd_field_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) (r : Row) (hr : r = .w11 ∨ r = .w30) :
    ∃ u : valRing ν, value (polarJet p hx hB) r = spinParameter p hz * u := by
  have hn : p.z ≠ 0 := by intro h; simp [h] at hz
  rcases hr with rfl | rfl
  · simpa only [Frenet.Polar.FieldRow.row,Frenet.Polar.FieldRow.chart,Frenet.Layer.Chart.ampFactor,
      Bool.false_eq_true,ite_false,pow_zero,one_mul] using
      raw_polar_remainder p hz hx hB .trace (Frenet.Expansion.field_trace_zero p hn)
  · simpa only [Frenet.Polar.FieldRow.row,Frenet.Polar.FieldRow.chart,Frenet.Layer.Chart.ampFactor,
      Bool.false_eq_true,ite_false,pow_zero,one_mul] using
      raw_polar_remainder p hz hx hB .mixed (Frenet.mixed_zero p hn)

/-- The remaining sharp even layers of M154, Lemma 1. -/
theorem even_harmonic_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) (r : Row)
    (hr : r = .w31 ∨ r = .h30 ∨ r = .h40) :
    let j := polarJet p hx hB
    ∃ u : valRing ν, value j r = j.b * spinParameter p hz * u := by
  have hn : p.z ≠ 0 := by intro h; simp [h] at hz
  let y := polarCoords p hz hx hB
  let dl := placeConstants p.place k.dl
  rcases hr with rfl | rfl | rfl
  · simpa only [Frenet.Polar.FieldRow.row,Frenet.Polar.FieldRow.chart,
      Frenet.Layer.Chart.ampFactor,ite_true,pow_one] using
      raw_polar_remainder p hz hx hB .difference (Frenet.Polar.difference_zero p hn)
  · obtain ⟨u,hu⟩ := Frenet.Polar.h30_remainder p hn y rfl rfl (fun _ => rfl)
    rw [Frenet.Polar.h30_value dl] at hu
    exact ⟨u,hu⟩
  · obtain ⟨u,hu⟩ := Frenet.Polar.h40_remainder p hn y rfl rfl (fun _ => rfl)
    rw [Frenet.Polar.h40_value dl] at hu
    exact ⟨u,hu⟩

theorem even_polar_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) (r : Row) (hr : Even r) :
    let j := polarJet p hx hB
    ∃ u : valRing ν, value j r = j.b * spinParameter p hz * u := by
  rcases hr with rfl | he
  · exact p.radial_polar_remainder hz hx hB
  · exact p.even_harmonic_remainder hz hx hB r he

/-- The remaining contribution to Dx has a factor B/z on both the wall and the subwall. -/
theorem polar_slope (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hB : 0 ≤ ν (spinAmplitude p)) (hz : ν p.z < 0) :
    let j := polarJet p hx hB
    derivValRing δ p.regular j.x =
      j.k.hF-j.x^2 + placeConstants p.place (-(k.dl/2))*j.b*spinParameter p hz := by
  have hn : p.z ≠ 0 := by intro he; simp [he] at hz
  apply Subtype.ext
  change δ p.x = algebraMap ℂ F k.hF - p.x^2 + p.beta*(p.t*p.z^2)*p.z⁻¹
  rw [p.dx]; field_simp

theorem polar_amplitude_deriv (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hB : 0 ≤ ν (spinAmplitude p)) (hz : ν p.z < 0) :
    let j := polarJet p hx hB
    derivValRing δ p.regular j.b = j.b*(2*j.p-j.l) := by
  have hn : p.z ≠ 0 := by intro he; simp [he] at hz
  apply Subtype.ext
  change δ (p.t*p.z^2) = p.t*p.z^2*(2*(δ p.z/p.z)-p.l)
  rw [p.l_eq_log,δ.leibniz,δ.leibniz_pow]
  simp only [smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat, Nat.reduceSub,pow_one]
  field_simp [p.t_ne,hn]
  ring

/-- Every wall polynomial vanishes in O/(1/z), even when the amplitude has positive valuation.
The four even and two odd equations generate the other seven after differentiation. -/
theorem other_polar_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) (r : Row) :
    ∃ u : valRing ν, value (polarJet p hx hB) r = spinParameter p hz * u := by
  let s := spinParameter p hz
  let I := Ideal.span ({s} : Set (valRing ν))
  let q := Ideal.Quotient.mk I
  let D := derivValRing δ p.regular
  let a := p.polarJet hx hB
  let j := a.map q
  have hzero : q s = 0 := Ideal.Quotient.eq_zero_iff_mem.mpr (Ideal.mem_span_singleton_self s)
  have hs : D s = s*(-a.p) := by
    apply Subtype.ext
    change δ p.z⁻¹ = p.z⁻¹*(-(δ p.z/p.z))
    rw [δ.leibniz_inv,smul_eq_mul,div_eq_mul_inv]
    ring
  obtain ⟨d,hd⟩ := quotient_motion D s (-a.p) hs
  have even (n : Row) (hn : Even n) : value j n = 0 := by
    obtain ⟨u,hu⟩ := p.even_polar_remainder hz hx hB n hn
    rw [←map_value,show value a n = a.b*s*u from hu,map_mul,map_mul,hzero,mul_zero,zero_mul]
  have odd (n : Row) (hn : n = .w11 ∨ n = .w30) : value j n = 0 := by
    obtain ⟨u,hu⟩ := p.odd_field_remainder hz hx hB n hn
    rw [←map_value,show value a n = s*u from hu,map_mul,hzero,zero_mul]
  have constant (v : ℂ) : d (q (placeConstants p.place v)) = 0 := by
    rw [hd, show D (placeConstants p.place v) = 0 from Subtype.ext (δ.map_algebraMap v),map_zero]
  have db : d j.b = j.b*(2*j.p-j.l) := by
    change d (q a.b) = _
    rw [hd,p.polar_amplitude_deriv hx hB hz,map_mul,map_sub,map_mul,map_ofNat]
    rfl
  have dx : d j.x = j.k.hF-j.x^2 := by
    change d (q a.x) = _
    rw [hd,p.polar_slope hx hB hz,map_add,map_sub,map_pow,map_mul,hzero,mul_zero,add_zero]
    rfl
  have h := all_faces_of_six d j db dx (hd a.l) (hd a.p) (hd a.dl) (hd a.dp)
    (constant k.hF) (constant k.hFF) (constant k.omF) (constant k.omG)
    (even .c3 (.inl rfl)) (odd .w11 (.inl rfl)) (odd .w30 (.inr rfl))
    (even .w31 (.inr (.inl rfl))) (even .h30 (.inr (.inr (.inl rfl))))
    (even .h40 (.inr (.inr (.inr rfl)))) r
  change value (a.map q) r = 0 at h
  rw [←map_value] at h
  exact Ideal.mem_span_singleton.mp (Ideal.Quotient.eq_zero_iff_mem.mp h)

theorem residue_face_zero (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p)) (r : Row) :
    value ((polarJet p hx hB).map (resMap ν)) r = 0 := by
  obtain ⟨u,hu⟩ := p.other_polar_remainder hz hx hB r
  rw [←map_value,hu,map_mul,(resMap_eq_zero_iff _).mpr (p.inv_spin_pos hz),zero_mul]

/-- The residue motion on the spin charts. Coefficients in the image of ℂ
are constants for the induced derivation. -/
theorem polar_residue_motion (p : RegularChartPoint k δ ν) (hx : 0 ≤ ν p.x)
    (hB : 0 ≤ ν (spinAmplitude p)) (hz : ν p.z < 0) :
    let j := (polarJet p hx hB).map (resMap ν)
    ∃ d : Derivation ℤ (ResField ν) (ResField ν),
      d j.x = j.k.hF - j.x^2 ∧ d j.l = j.dl ∧ d j.dl = j.ddl ∧
      d j.p = j.dp ∧ d j.dp = j.ddp ∧ d j.b = j.b*(2*j.p-j.l) ∧
      ∀ c : ℂ, d (resMap ν (placeConstants p.place c)) = 0 := by
  obtain ⟨D,hD⟩ := exists_residue_derivation δ p.regular
  let j := polarJet p hx hB
  refine ⟨D,?_,hD j.l,hD j.dl,hD j.p,hD j.dp,?_,?_⟩
  · change D (resMap ν j.x) = _
    rw [hD,p.polar_slope hx hB hz,map_add,map_sub,map_pow,map_mul,
      (resMap_eq_zero_iff (spinParameter p hz)).mpr (p.inv_spin_pos hz),mul_zero,add_zero]
    rfl
  · change D (resMap ν j.b) = _
    rw [hD,p.polar_amplitude_deriv hx hB hz,map_mul,map_sub,map_mul,map_ofNat]
    rfl
  · intro c
    rw [hD,show derivValRing δ p.regular (placeConstants p.place c) = 0 from
      Subtype.ext (δ.map_algebraMap c),map_zero]

end RegularChartPoint
end QS.TStar
