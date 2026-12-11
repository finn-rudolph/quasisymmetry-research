module

public import QS.Proofs.RegularVelocity
public import QS.Lib.GradedResidueParameter
import QS.Proofs.PlaceShift
import QS.Lib.CertChart
import QS.Proofs.PlaceGraded
import QS.Proofs.SurfaceCoordinates
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The speed estimate at a generic finite-curvature pole of the position sum,
from the velocity trace and the exact shift of the derivation. -/

public section
namespace QS.TStar.PositionPole

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
variable {k : Constants ℂ} {δ : Derivation ℂ F F}

private theorem second_product (c d : F) (hc : c ≠ 0) (hd : d ≠ 0) :
    let H := δ c / c + δ d / d
    δ (δ (c*d)) = (c*d)*(H^2+δ H) := by
  intro H
  have e : δ (c*d) = c*d*H := by
    dsimp only [H]
    rw [δ.leibniz, smul_eq_mul, smul_eq_mul]
    field_simp; ring
  calc
    δ (δ (c*d)) = δ ((c*d)*H) := congrArg δ e
    _ = _ := by rw [δ.leibniz, smul_eq_mul, smul_eq_mul, e]; ring

/-- Isolating the second derivative in the frozen trace leaves only first derivatives,
with coefficients integral whenever the centre and the curvature parameter are integral. -/
private theorem trace_lower_terms (φ : ChartRing →ₐ[ℂ] F)
    (hi : ∀ z, δ (φ z) = φ (D k z)) (hp : IsPlace ν)
    (ht : 0 ≤ ν (φ (coord .t))) (hx : 0 ≤ ν (φ (xMean k))) :
    let c := φ (coord .c)
    let d := φ (coord .d)
    let t := φ (coord .t)
    ∃ A B C L M N P Q : valRing ν,
      8*t*δ (δ (c*d)) =
        δ (c+d) + (A:F) + (B:F)*(c+d) + (C:F)*(c-d) +
        δ (c*d)*((L:F)-16*t*(c+d)) + (M:F)*c*δ d +
        c*d*((N:F)+(P:F)*(c-d)+(Q:F)*(c+d)) := by
  intro c d t
  let O := valRing ν
  let T : O := ⟨t,(mem_valRing _ _).mpr ht⟩
  let X : O := ⟨φ (xMean k),(mem_valRing _ _).mpr hx⟩
  let ι := placeConstants hp
  let h := ι k.hF
  let f := ι k.hFF
  let o := ι k.omF
  let g := ι k.omG
  let b := ι (-(k.dl/2))
  refine ⟨2*h*g*X-5*h+f+(o-4)*X^2+b^2*T^2*(4-o), 3*X-4*b^2*T^2*g,
    b*T*(4*o+4*g*X-18), T*(4*b*T-4*X), -8*b*T^2,
    T*(16*b^2*T^2+4*h), -24*b*T^2, 8*T*X, ?_⟩
  have hc : c ≠ 0 := ((Cert.isUnit_coord_c).map φ).ne_zero
  have hd : d ≠ 0 := ((Cert.isUnit_coord_d).map φ).ne_zero
  let U := δ c / c
  let V := δ d / d
  have hu : c*U = δ c := by dsimp only [U]; field_simp
  have hv : d*V = δ d := by dsimp only [V]; field_simp
  have hs : δ (c+d) = c*U+d*V := by rw [map_add,hu,hv]
  have hq : δ (c*d) = c*d*(U+V) := by
    rw [δ.leibniz,smul_eq_mul,smul_eq_mul,←hu,←hv]; ring
  have hh : δ (δ (c*d)) = c*d*((U+V)^2+δ (U+V)) := second_product _ _ hc hd
  have hr : RegularChartPoint.velocityRow t c d (X:F) (b:F) U V (δ (U+V))
      (h:F) (f:F) (o:F) (g:F) = 0 := RegularChartPoint.velocityRow_of_chart φ hi
  unfold RegularChartPoint.velocityRow at hr
  change 8*t*δ (δ (c*d)) =
    δ (c+d)+(2*(h:F)*g*X-5*h+f+(o-4)*(X:F)^2+(b:F)^2*t^2*(4-o))+
    (3*(X:F)-4*(b:F)^2*t^2*g)*(c+d)+(b:F)*t*(4*(o:F)+4*g*X-18)*(c-d)+
    δ (c*d)*(t*(4*(b:F)*t-4*X)-16*t*(c+d))+(-8*(b:F)*t^2)*c*δ d+
    c*d*(t*(16*(b:F)^2*t^2+4*h)+(-24*(b:F)*t^2)*(c-d)+(8*t*X)*(c+d))
  rw [hh,hs,hq,←hv]
  linear_combination -hr

private abbrev Bound (ν : AddValuation F (WithTop ℤ)) (i : ℤ) (x : F) :=
  (i : WithTop ℤ) ≤ ν x

omit [Algebra ℂ F] in
private theorem weaker {i j : ℤ} {x : F} (h : Bound ν i x) (hle : j ≤ i) : Bound ν j x :=
  (WithTop.coe_le_coe.mpr hle).trans h

omit [Algebra ℂ F] in
private theorem times {i j : ℤ} {x y : F} (hx : Bound ν i x) (hy : Bound ν j y) :
    Bound ν (i+j) (x*y) := by
  unfold Bound at *
  rw [WithTop.coe_add,ν.map_mul]
  exact add_le_add hx hy

omit [Algebra ℂ F] in
private theorem coeff_times (a : valRing ν) {i : ℤ} {x : F} (h : Bound ν i x) :
    Bound ν i ((a:F)*x) := by
  rw [Bound,ν.map_mul]
  exact h.trans (le_add_of_nonneg_left ((mem_valRing _ _).mp a.2))

private theorem trace_bound (φ : ChartRing →ₐ[ℂ] F) (hi : ∀ z, δ (φ z) = φ (D k z))
    (hp : IsPlace ν) (ht : ν (φ (coord .t)) = 0) (hx : 0 ≤ ν (φ (xMean k)))
    (n j : ℤ) (hn : n < 0) (hj : j < n) (hs : HasShift ν δ j)
    (hc : ν (φ (coord .c)) = n) (hd : ν (φ (coord .d)) = n) :
    (3*n+j : ℤ) ≤ ν (δ (δ (φ (coord .c) * φ (coord .d)))) := by
  let c := φ (coord .c)
  let d := φ (coord .d)
  let t := φ (coord .t)
  obtain ⟨A,B,C,L,M,N,P,Q,eq⟩ := trace_lower_terms φ hi hp ht.ge hx
  change 8*t*δ (δ (c*d)) = _ at eq
  have cn : Bound ν n c := hc.ge
  have dn : Bound ν n d := hd.ge
  have sn := ν.map_le_add cn dn
  have yn := ν.map_le_sub cn dn
  have qn := times cn dn
  have deriv {i : ℤ} {z : F} (h : Bound ν i z) : Bound ν (i+j) (δ z) := by
    unfold Bound; rw [WithTop.coe_add]
    exact (add_le_add h le_rfl).trans (hs z)
  let all := 3*n+j
  have scalar (a : valRing ν) : Bound ν 0 (a:F) := (mem_valRing _ _).mp a.2
  have tt : 0 ≤ ν (16*t) := by
    rw [ν.map_mul,show ν (16:F) = 0 from val_natCast_at_place hp 16 (by decide),ht,zero_add]
  have lin : Bound ν n ((L:F)-16*t*(c+d)) := ν.map_le_sub
    (weaker (scalar L) hn.le) ((coeff_times ⟨_,(mem_valRing _ _).mpr tt⟩ sn) : _)
  have terms : Bound ν n ((N:F)+(P:F)*(c-d)+(Q:F)*(c+d)) :=
    ν.map_le_add (ν.map_le_add (weaker (scalar N) hn.le) (coeff_times P yn)) (coeff_times Q sn)
  have lhs : Bound ν all (8*t*δ (δ (c*d))) := by
    rw [eq]
    apply ν.map_le_add
    · apply ν.map_le_add
      · apply ν.map_le_add
        · apply ν.map_le_add
          · apply ν.map_le_add
            · exact ν.map_le_add (weaker (deriv sn) (by dsimp [all]; omega))
                (weaker (scalar A) (by dsimp [all]; omega))
            · exact weaker (coeff_times B sn) (by dsimp [all]; omega)
          · exact weaker (coeff_times C yn) (by dsimp [all]; omega)
        · exact weaker (times (deriv qn) lin) (by dsimp [all]; omega)
      · exact weaker (times (coeff_times M cn) (deriv dn)) (by dsimp [all]; omega)
    · exact weaker (times qn terms) (by dsimp [all]; omega)
  simpa only [Bound,ν.map_mul,show ν (8:F) = 0 from val_natCast_at_place hp 8 (by decide),
    show ν t = 0 from ht,zero_add] using lhs

/-- Two applications of the transversal equality to the polar product rule out
a shift more negative than the common order of the positions. -/
theorem no_fast_transversal (φ : ChartRing →ₐ[ℂ] F) (hi : ∀ z, δ (φ z) = φ (D k z))
    (hp : IsPlace ν) (ht : ν (φ (coord .t)) = 0) (hx : 0 ≤ ν (φ (xMean k)))
    (n j : ℤ) (hn : n < 0) (hj : j < n) (hs : HasShift ν δ j)
    (hc : ν (φ (coord .c)) = n) (hd : ν (φ (coord .d)) = n)
    (htrans : IsTransversal ν δ j) : False := by
  let q := φ (coord .c) * φ (coord .d)
  have vq : ν q = ((n+n : ℤ) : WithTop ℤ) := by simp only [q,ν.map_mul,hc,hd,WithTop.coe_add]
  have first : ν (δ q) = ((n+n+j : ℤ) : WithTop ℤ) := by
    rw [htrans.1 q (by rw [vq]; exact_mod_cast (show n+n ≠ 0 by omega)) (by simp [vq]),
      vq,←WithTop.coe_add]
  have second : ν (δ (δ q)) = ((n+n+j+j : ℤ) : WithTop ℤ) := by
    rw [htrans.1 _ (by rw [first]; exact_mod_cast (show n+n+j ≠ 0 by omega)) (by simp [first]),
      first,←WithTop.coe_add]
  have h := trace_bound φ hi hp ht hx n j hn hj hs hc hd
  change ((3*n+j : ℤ) : WithTop ℤ) ≤ ν (δ (δ q)) at h
  rw [second,WithTop.coe_le_coe] at h
  omega

/-- If the derivative of a residue parameter has higher valuation than the exact
shift, the residue derivation vanishes in residue transcendence degree one. -/
private theorem transversal_of_slow_parameter {t : F} (hp : IsPlace ν)
    (hno : ¬ ∃ f : Fin 2 → F, ResidueIndep ν f) (ht : ResidueIndep ν ![t])
    {j : ℤ} (hs : IsExactShift ν δ j) (hdt : (j : WithTop ℤ) < ν (δ t))
    (cases : IsTransversal ν δ j ∨ ∃ z, ν z = 0 ∧ ν (δ z) = j) :
    IsTransversal ν δ j := by
  rcases cases with h | ⟨z,hz,hdz⟩
  · exact h
  obtain ⟨p,hu⟩ := hp.normalized
  obtain ⟨D₀,φ,hg⟩ := exists_graded_of_hasShift δ hu hs.1
  let T : valRing ν := ⟨t,(mem_valRing _ _).mpr ht.singleton_val.ge⟩
  let Z : valRing ν := ⟨z,(mem_valRing _ _).mpr hz.ge⟩
  have hm : D₀ (resMap ν Z) ≠ 0 := by
    rw [ne_eq,graded_residue_eq_zero_iff hg hs.1 hu]
    exact (le_of_eq hdz).not_gt
  exact (graded_moves_residue_parameter hp.trivial_on_const hno hg hs.1 hu T Z ht hm
    ((graded_residue_eq_zero_iff hg hs.1 hu T).mpr hdt)).elim

omit [Algebra ℂ F] in
/-- The unit residue of each normalized position follows from the affine position
relation and the exclusion of the two stationary slopes. -/
theorem position_orders {c d f g : F} (n : ℤ) (hn : n < 0)
    (hs : ν (c+d) = n) (hfplus : ν (1+f) = 0) (hfminus : ν (1-f) = 0)
    (hg : 0 ≤ ν g) (h2 : ν (2:F) = 0) (hy : c-d = f*(c+d)+g) :
    ν c = n ∧ ν d = n := by
  have he : 2*c = (1+f)*(c+d)+g := by linear_combination hy
  have he' : 2*d = (1-f)*(c+d)-g := by linear_combination -hy
  have ltg : (n : WithTop ℤ) < ν g := (WithTop.coe_lt_zero.mpr hn).trans_le hg
  have hplus : ν ((1+f)*(c+d)) = n := by rw [ν.map_mul,hfplus,hs,zero_add]
  have hminus : ν ((1-f)*(c+d)) = n := by rw [ν.map_mul,hfminus,hs,zero_add]
  constructor
  · have e := congrArg ν he
    rwa [ν.map_mul,h2,zero_add,ν.map_add_eq_of_lt_left (hplus ▸ ltg),hplus] at e
  · have e := congrArg ν he'
    rwa [ν.map_mul,h2,zero_add,ν.map_sub_eq_of_lt_left (hminus ▸ ltg),hminus] at e

theorem curvature_derivative (φ : ChartRing →ₐ[ℂ] F)
    (hi : ∀ z, δ (φ z) = φ (D k z)) :
    δ (φ (coord .t)) = 2*φ (coord .t)*(φ (coord .c + coord .d)-φ (xMean k)) := by
  rw [hi,D_coord_t,xMean]
  simp only [map_mul,map_add,map_sub,map_ofNat,AlgHom.commutes]
  have e : k.dl = 2*(k.dl/2) := by ring
  conv_lhs => rw [e,map_mul,map_ofNat]
  ring

/-- On the position-pole chart, dividing the original derivation by the position
sum preserves every valuation cutoff. In particular its application to the position
sum gives the quadratic bound on its speed. -/
theorem scaled_derivation (I : Ideal ChartRing) [hI : I.IsPrime] (hD : IsDStable k I)
    {δ : Derivation ℂ (FunctionField I) (FunctionField I)} (hi : IsInduced k I δ)
    {ν : AddValuation (FunctionField I) (WithTop ℤ)} (hp : IsPlace ν) (hdim : trdegMod I = 2)
    (ht : ResidueIndep ν ![toFF I (coord .t)]) (hx : 0 ≤ ν (toFF I (xMean k)))
    (n : ℤ) (hn : n < 0) (hs : ν (toFF I (coord .c + coord .d)) = n)
    (hc : ν (toFF I (coord .c)) = n) (hd : ν (toFF I (coord .d)) = n) :
    ∀ z, ν z ≤ ν ((toFF I (coord .c + coord .d))⁻¹ * δ z) := by
  let F := FunctionField I
  let φ := IsScalarTower.toAlgHom ℂ ChartRing F
  let t := φ (coord .t)
  have hi' (z) : δ (φ z) = φ (D k z) := hi z
  have hdt : ν (δ t) = n := by
    change ν (δ (φ (coord .t))) = _
    rw [curvature_derivative φ hi',ν.map_mul,ν.map_mul,
      show ν (2:F) = 0 from val_natCast_at_place hp 2 (by decide),
      show ν (φ (coord .t)) = 0 from ht.singleton_val,zero_add,zero_add,
      ν.map_sub_eq_of_lt_left (show ν (φ (coord .c + coord .d)) < ν (φ (xMean k)) from
        hs.trans_lt ((WithTop.coe_lt_zero.mpr hn).trans_le hx))]
    exact hs
  have hmov : δ t ≠ 0 := ν.ne_top_iff.mp (hdt ▸ WithTop.coe_ne_top)
  obtain ⟨j,hj,hcases⟩ := (PlaceShift.proof k I hI hD F δ hi ν hp).2.1 ⟨t,hmov⟩
  have hnj : n ≤ j := by
    by_contra! hfast
    have hno : ¬ ∃ f : Fin 2 → F, ResidueIndep ν f := by
      obtain ⟨r,hr,_,hm⟩ := hp.divisorial
      change trdegMod I = r+1 at hr
      rw [hdim] at hr
      have h : (2:ℕ) = r+1 := by exact_mod_cast hr
      obtain rfl : r = 1 := by omega
      exact hm
    have htrans := transversal_of_slow_parameter hp hno ht hj
      (hdt ▸ WithTop.coe_lt_coe.mpr hfast) hcases
    exact no_fast_transversal φ hi' hp ht.singleton_val hx n j hn hfast hj.1 hc hd htrans
  intro z
  rw [ν.map_mul,ν.map_inv,hs]
  have he : ν z + (n : WithTop ℤ) ≤ ν (δ z) :=
    (add_le_add le_rfl (WithTop.coe_le_coe.mpr hnj)).trans (hj.1 z)
  simpa [add_comm,add_left_comm,add_assoc] using add_le_add_left he (-((n:ℤ):WithTop ℤ))

end QS.TStar.PositionPole
