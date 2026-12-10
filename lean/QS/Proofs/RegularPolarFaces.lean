module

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

/-- Polynomial layer transfer for the even rows (M154, precision lemma).
With s=1/z, a monomial T^i Z^j of positive T-degree and even parity
has the form s^i B^((i+j)/2), hence is divisible by sB. -/
theorem even_polar_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p))
    (hrows : ∀ i, p.point (row8 k i) = 0) (r : Row) (hr : Even r) :
    let j := polarJet p hx hB
    ∃ u : valRing ν, value j r = j.b * spinParameter p hz * u := sorry

/-- Odd W₁₁, W₃₀ after removing their spin factor, and all other wall rows
at unit amplitude. Positive T-degree leaves a factor of s = 1/z. -/
theorem other_polar_remainder (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p))
    (hrows : ∀ i, p.point (row8 k i) = 0) (r : Row)
    (hr : r = .w11 ∨ r = .w30 ∨ ν (spinAmplitude p) = 0) :
    ∃ u : valRing ν, value (polarJet p hx hB) r = spinParameter p hz * u := sorry

theorem residue_face_zero (p : RegularChartPoint k δ ν) (hz : ν p.z < 0)
    (hx : 0 ≤ ν p.x) (hB : 0 ≤ ν (spinAmplitude p))
    (hrows : ∀ i, p.point (row8 k i) = 0) (r : Row)
    (hr : Even r ∨ r = .w11 ∨ r = .w30 ∨ ν (spinAmplitude p) = 0) :
    value ((polarJet p hx hB).map (resMap ν)) r = 0 := by
  rw [←map_value]
  have hs : resMap ν (spinParameter p hz) = 0 := (resMap_eq_zero_iff (spinParameter p hz)).mpr (p.inv_spin_pos hz)
  rcases hr with he | ho
  · obtain ⟨u,hu⟩ := even_polar_remainder p hz hx hB hrows r he
    rw [hu,map_mul,map_mul,hs,mul_zero,zero_mul]
  · obtain ⟨u,hu⟩ := other_polar_remainder p hz hx hB hrows r ho
    rw [hu,map_mul,hs,zero_mul]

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
