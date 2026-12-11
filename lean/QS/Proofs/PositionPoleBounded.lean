module

public import QS.Proofs.PositionPoleSpeed
public import QS.Proofs.StationaryWordRows
import QS.Proofs.TypeIINormalizedField
import QS.Lib.CertChart
import Mathlib.Tactic

/-! Homogenization of the frozen chart at a pole of both positions. -/

public section
namespace QS.TStar.PositionPole
open ChartWords

@[expose] def weights : Fin 24 → ℤ :=
  ![0,1,1,0,1,1,2,0,-1,-1,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

theorem scaled_words {A F : Type*} [CommRing A] [Algebra ℚ A] [Field F] [Algebra ℚ F]
    (ι : A →+* F) {p : A} {s : F} (hp : ι p = s) (hn : s ≠ 0)
    (x : Fin 24 → A) (y : Fin 24 → F) (hx : ∀ i, ι (x i) = s ^ weights i * y i)
    (T : Row) (h : ℤ) (hb : bounded T weights h) :
    ι (scaled T weights (fun _ => 0) h 0 p 1 x) = s ^ h * val y T := by
  rw [map_scaled,hp,map_one]
  have hz : bounded T (fun _ => 0) 0 := by
    apply List.all_eq_true.mpr
    intro t _
    simp [weight]
  simpa only [one_zpow,mul_one,Function.comp_def,hx] using
    scaled_eq T weights (fun _ => 0) h 0 s 1 hn one_ne_zero y hb hz

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
    {k : Constants ℂ} {δ : Derivation ℂ F F}

/-- A chart point normalized by the reciprocal position sum. The coordinates are
integral even when the original derivation has a negative shift. -/
structure BoundedChart (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)
    (δ : Derivation ℂ F F) (ν : AddValuation F (WithTop ℤ)) where
  scale : valRing ν
  scale_eq : (scale:F) = (φ (coord .c + coord .d))⁻¹
  positive : 0 < ν (scale:F)
  nonzero : (scale:F) ≠ 0
  letters : Fin 24 → valRing ν
  value (i) : (letters i : F) = (scale:F)^weights i * StationaryRows.inputs k φ i
  regular (z : F) : ν z ≤ ν ((scale:F)*δ z)

/-- Bounds from the logarithmic derivatives of the two positions and the monic
η term of the frozen u equation. -/
theorem exists_boundedChart (φ : ChartRing →ₐ[ℂ] F) (hi : ∀ z, δ (φ z) = φ (D k z))
    (hν : IsPlace ν) (ht : ν (φ (coord .t)) = 0) (hx : 0 ≤ ν (φ (xMean k)))
    (n : ℤ) (hn : n < 0) (hs : ν (φ (coord .c + coord .d)) = n)
    (hc : ν (φ (coord .c)) = n) (hd : ν (φ (coord .d)) = n)
    (hE : ∀ z, ν z ≤ ν ((φ (coord .c + coord .d))⁻¹ * δ z)) :
    Nonempty (BoundedChart k φ δ ν) := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  let y := StationaryRows.inputs k φ
  let c := φ (coord .c)
  let d := φ (coord .d)
  let s := φ (coord .c + coord .d)
  let p := s⁻¹
  have sp : ν p = ((-n : ℤ) : WithTop ℤ) := by rw [show p = s⁻¹ from rfl,ν.map_inv,hs]; rfl
  have pn : p ≠ 0 := ν.ne_top_iff.mp (sp ▸ WithTop.coe_ne_top)
  have hp : 0 < ν p := sp ▸ WithTop.coe_pos.mpr (neg_pos.mpr hn)
  have punit {z : F} (hz : ν z = n) : ν (p*z) = 0 := by
    rw [ν.map_mul,sp,hz,← WithTop.coe_add,neg_add_cancel,WithTop.coe_zero]
  have σeq : φ (sigma k) = algebraMap ℂ F k.dl * φ (coord .t) + 2*(c-d) := by
    simp only [sigma,c,d,map_mul,map_add,map_sub,map_ofNat,AlgHom.commutes]
  have bx : 0 ≤ ν (φ (coord .a)) := by
    have he : φ (coord .a) = φ (xMean k) - algebraMap ℂ F (k.dl/2)*φ (coord .t) := by
      simp [xMean]
    rw [he]
    exact ν.map_le_sub hx (by rw [ν.map_mul,ht,add_zero]; exact place_const_nonneg hν _)
  have bσ : 0 ≤ ν (p*φ (sigma k)) := by
    rw [σeq, mul_add, show p*(2*(c-d)) = 2*(p*c-p*d) by ring]
    apply ν.map_le_add
    · simp only [ν.map_mul,ht,add_zero]
      exact add_nonneg hp.le (place_const_nonneg hν _)
    · rw [ν.map_mul,show ν (2:F) = 0 from val_natCast_at_place hν 2 (by decide),zero_add]
      exact ν.map_le_sub (punit hc).ge (punit hd).ge
  have logB (z : F) (hz : z ≠ 0) : 0 ≤ ν (p*δ z/z) := val_div_nonneg_of_le hz (hE z)
  have bu : 0 ≤ ν (p*y 4) := by
    have he : p*y 4 = p*δ c/c - p*φ (sigma k) := by
      change p*φ (coord .u) = p*δ (φ (coord .c))/φ (coord .c) - _
      rw [hi,D_coord_c,map_mul,map_add]
      field_simp [((Cert.isUnit_coord_c).map φ).ne_zero]; ring
    rw [he]
    exact ν.map_le_sub (logB c ((Cert.isUnit_coord_c).map φ).ne_zero) bσ
  have bv : 0 ≤ ν (p*y 5) := by
    have he : p*y 5 = p*δ d/d + p*φ (sigma k) := by
      change p*φ (coord .v) = p*δ (φ (coord .d))/φ (coord .d) + _
      rw [hi,D_coord_d,map_mul,map_sub]
      field_simp [((Cert.isUnit_coord_d).map φ).ne_zero]; ring
    rw [he]
    exact ν.map_le_add (logB d ((Cert.isUnit_coord_d).map φ).ne_zero) bσ
  have inv (j : Fin 3) : φ (proj (xi j)) = (φ (coord (position j)))⁻¹ := by
    symm
    apply inv_eq_of_mul_eq_one_right
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have bpos (j : Fin 24) (hj : j ≠ 6) : 0 ≤ ν (p^weights j*y j) := by
    fin_cases j <;> first
      | exact False.elim (hj rfl)
      | exact (show p ^ (0:ℤ) * φ (coord .t) = φ (coord .t) by simp) ▸ ht.ge
      | (change 0 ≤ ν (p^(1:ℤ)*c); rw [zpow_one]; exact (punit hc).ge)
      | (change 0 ≤ ν (p^(1:ℤ)*d); rw [zpow_one]; exact (punit hd).ge)
      | (change 0 ≤ ν (p^(0:ℤ) * φ (coord .a)); simpa using bx)
      | (change 0 ≤ ν (p^(1:ℤ)*y 4); simpa using bu)
      | (change 0 ≤ ν (p^(1:ℤ)*y 5); simpa using bv)
      | (change 0 ≤ ν (p^(0:ℤ)*φ (proj (xi 0))); rw [zpow_zero,one_mul,inv,ν.map_inv]; change 0 ≤ -ν (φ (coord .t)); rw [ht]; decide)
      | (change 0 ≤ ν (p^(-1:ℤ)*φ (proj (xi 1))); rw [zpow_neg_one,inv,←mul_inv,ν.map_inv]; change 0 ≤ -ν (p*c); rw [punit hc]; decide)
      | (change 0 ≤ ν (p^(-1:ℤ)*φ (proj (xi 2))); rw [zpow_neg_one,inv,←mul_inv,ν.map_inv]; change 0 ≤ -ν (p*d); rw [punit hd]; decide)
      | (change 0 ≤ ν (p^(0:ℤ)*φ (algebraMap ℂ ChartRing _)); rw [zpow_zero,one_mul,φ.commutes]; apply place_const_nonneg hν)
  let O := valRing ν
  let P : O := ⟨p,(mem_valRing _ _).mpr hp.le⟩
  let ι := (valRing ν).subtype
  let := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
  let y' := Function.update y 6 0
  have ok (j : Fin 24) : 0 ≤ ν (p^weights j*y' j) := by
    by_cases hj : j=6
    · simp [hj,y']
    · simpa [y',Function.update_of_ne hj] using bpos j hj
  let x' (j : Fin 24) : O := ⟨_,(mem_valRing _ _).mpr (ok j)⟩
  have hb : bounded TypeIIJets.withoutEta weights 2 := by decide +kernel
  have hv := scaled_words ι (p := P) rfl pn x' y' (fun _ => rfl) _ _ hb
  have rem : 0 ≤ ν (p^2*val y' TypeIIJets.withoutEta) := by
    have z := (mem_valRing ν _).mp (scaled TypeIIJets.withoutEta weights (fun _ => 0) 2 0 P 1 x').2
    change 0 ≤ ν (ι _) at z
    rw [hv] at z
    simp only [zpow_ofNat] at z
    convert z using 2
    congr 2
  have du : 0 ≤ ν (p^2*δ (y 4)) := by
    have h := hE (y 4)
    have z := add_le_add_left h (ν p)
    rw [show p^2*δ (y 4) = p*(p*δ (y 4)) by ring,ν.map_mul,add_comm]
    exact bu.trans (by simpa only [ν.map_mul,add_comm] using z)
  have eq : δ (y 4) = val y' TypeIIJets.withoutEta + y 6 :=
    (hi (coord .u)).trans ((StationaryRows.field_at k φ .u).symm.trans (TypeIIJets.val_withoutEta y))
  have eta : 0 ≤ ν (p^2*y 6) := by
    rw [show p^2*y 6 = p^2*δ (y 4) - p^2*val y' TypeIIJets.withoutEta by rw [eq]; ring]
    exact ν.map_le_sub du rem
  have allB (j : Fin 24) : 0 ≤ ν (p^weights j*y j) := by
    by_cases h : j = 6
    · subst j; change 0 ≤ ν (p^(2:ℤ)*y 6); simpa using eta
    · exact bpos j h
  exact ⟨⟨P,rfl,hp,pn,fun j => ⟨_,(mem_valRing _ _).mpr (allB j)⟩,fun _ => rfl,hE⟩⟩

end QS.TStar.PositionPole
