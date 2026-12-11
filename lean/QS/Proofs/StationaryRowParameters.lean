module

public import QS.Proofs.StationaryRowPolynomials
public import QS.Proofs.StationarySlopeCoordinates
import QS.Proofs.Places
import Mathlib.Tactic

@[expose] public section
namespace QS.TStar.StationaryRows

open ChartWords

structure Parameters (S : Type*) where
  scale : S
  ratio : S
  fixed : S
  base : Fin 24 → S

def Parameters.map {S T : Type*} (g : S → T) (p : Parameters S) : Parameters T :=
  ⟨g p.scale, g p.ratio, g p.fixed, g ∘ p.base⟩

noncomputable def parameters {S : Type*} [CommRing S] (ι : ℂ →+* S) (k : Constants ℂ) (b : Bool)
    (A C : ℂ) (t dt : S) : Parameters S :=
  let s := t * ι C⁻¹
  let a := if b then ι A - ι k.dl*t else ι A
  let r := ι ((2*C)⁻¹) * (dt + t*(2*a + ι k.dl*t)) - 1
  ⟨s,r,2*ι A*s-4,symbols (ι C) 0 0 a 0 0 0 (ι C⁻¹) 0 0 ι k⟩

theorem parameters_map {S T : Type*} [CommRing S] [CommRing T] (g : S →+* T)
    (ι : ℂ →+* S) (k : Constants ℂ) (b : Bool) (A C : ℂ) (t dt : S) :
    (parameters ι k b A C t dt).map g = parameters (g.comp ι) k b A C (g t) (g dt) := by
  cases b <;> simp only [parameters,Parameters.map,RingHom.comp_apply,map_mul,map_sub,map_add,map_ofNat,
    map_one,Bool.false_eq_true, ite_false,ite_true] <;> congr 1 <;> funext i <;> fin_cases i <;>
    simp [symbols, Function.comp_apply]

noncomputable def Parameters.rows {S : Type*} [CommRing S] [Algebra ℚ S] (b : Bool)
    (p : Parameters S) (z : S) := pair b p.base p.scale p.ratio p.fixed z

theorem Parameters.rows_map {S T : Type*} [CommRing S] [CommRing T] [Algebra ℚ S] [Algebra ℚ T]
    (g : S →+* T) (b : Bool) (p : Parameters S) (z : S) :
    (p.rows b z).map g g = (p.map g).rows b (g z) := map_pair _ _ _ _ _ _ _

theorem parameters_diagonal (k : Constants ℂ) (b : Bool) (A C : ℂ) (hc : C ≠ 0) (z : ℂ) :
    (parameters (RingHom.id ℂ) k b A C 0 (4*C)).rows b z =
    (2*((z-12)*(z-8)),16*C^2*(z-4)*(z^2+2*z-64)) := by
  let p := parameters (RingHom.id ℂ) k b A C 0 (4*C)
  have hs : p.scale = 0 := by simp [p,parameters]
  have hr : p.ratio = 1 := by simp [p,parameters]; field_simp; ring
  have hf : p.fixed = -4 := by simp [p,parameters]
  have hc0 : p.base 0 = C := rfl
  change pair b p.base p.scale p.ratio p.fixed z = _
  rw [hs,hr,hf]
  exact Prod.ext (diagonal_rows b p.base z).1 (hc0 ▸ (diagonal_rows b p.base z).2)

variable {F : Type*} [Field F] [Algebra ℂ F] [CharZero F]
    (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)

theorem parameters_at (b : Bool) (A C : ℂ) (hc : C ≠ 0)
    (ha : φ (if b then coord .a + algebraMap ℂ ChartRing k.dl * coord .t else coord .a) = algebraMap ℂ F A)
    (hp : φ (coord .t * coord (pos b)) = algebraMap ℂ F C)
    (hv : φ (coord (vel b)) = 2 * algebraMap ℂ F A - 4 * φ (coord (pos b))) :
    let p := parameters (algebraMap ℂ F) k b A C (φ (coord .t)) (φ (D k (coord .t)))
    let z := p.scale * φ (coord (if b then .u else .v))
    p.scale ≠ 0 ∧ p.ratio ≠ 0 ∧
    letters b p.base 1 p.ratio p.fixed z (p.scale^2*p.ratio^2*inputs k φ 6) =
      fun i => p.scale^w i * p.ratio^v i * inputs k φ i := by
  let ι := algebraMap ℂ F
  let t := φ (coord .t)
  let s := t * ι C⁻¹
  let r := s * φ (coord (pos (!b)))
  let p := parameters ι k b A C t (φ (D k (coord .t)))
  have H (j : Fin 3) : φ (coord (position j)) * φ (proj (xi j)) = 1 := by
    simpa only [map_mul,map_one] using congrArg φ (Cert.coord_mul_inv j)
  have nz (j : Fin 3) : φ (coord (position j)) ≠ 0 := left_ne_zero_of_mul ((H j) ▸ one_ne_zero)
  have inv (j : Fin 3) : φ (proj (xi j)) = (φ (coord (position j)))⁻¹ :=
    (inv_eq_of_mul_eq_one_right (H j)).symm
  have hn : ι C ≠ 0 := (map_ne_zero ι).mpr hc
  have ht : t ≠ 0 := nz 0
  have hs : s ≠ 0 := mul_ne_zero ht ((map_ne_zero ι).mpr (inv_ne_zero hc))
  have hm : φ (coord (pos (!b))) ≠ 0 := by cases b <;> first | exact nz 1 | exact nz 2
  have hj : s * φ (coord (pos b)) = 1 := by
    rw [map_mul] at hp
    change t * φ (coord (pos b)) = ι C at hp
    dsimp only [s]
    rw [map_inv₀]
    field_simp
    linear_combination hp
  have ha' : (if b then ι A - ι k.dl*t else ι A) = φ (coord .a) := by
    cases b
    · exact ha.symm
    · change φ (coord .a + algebraMap ℂ ChartRing k.dl * coord .t) = ι A at ha
      rw [map_add,map_mul,AlgHom.commutes] at ha
      change ι A - ι k.dl * φ (coord .t) = φ (coord .a)
      linear_combination -ha
  have hr : p.ratio = r := by
    change ι ((2*C)⁻¹) * (φ (D k (coord .t)) + t * (2*_ + ι k.dl*t)) - 1 = r
    rw [ha',D_coord_t,map_mul φ,map_sub φ,map_mul φ,map_sub φ,map_add φ,map_mul φ,
      AlgHom.commutes,map_ofNat,map_inv₀,map_mul ι,map_ofNat]
    dsimp only [r,s,t]
    rw [map_inv₀]
    cases b <;> simp only [pos,Bool.not_false,Bool.not_true,ite_true,ite_false,Bool.false_eq_true] at hp ⊢ <;>
      rw [map_mul] at hp <;> field_simp <;> linear_combination 2*hp
  have hps : p.scale = s := rfl
  change p.scale ≠ 0 ∧ p.ratio ≠ 0 ∧ letters b p.base 1 p.ratio p.fixed
    (p.scale * φ (coord (if b then .u else .v))) (p.scale^2*p.ratio^2*inputs k φ 6) = _
  rw [hps,hr]
  have hr' := mul_ne_zero hs hm
  refine ⟨hs,hr',?_⟩
  have hfix : p.fixed = s * φ (coord (vel b)) := by
    change 2*ι A*s-4 = _
    rw [hv]
    linear_combination 4*hj
  rw [hfix]
  have h0 : ι C = s⁻¹ * t := by dsimp [s]; rw [map_inv₀]; field_simp
  have h7 : ι C⁻¹ = s * φ (proj (xi 0)) := by rw [inv]; change _ = (t*_) * t⁻¹; field_simp
  have hi (j o : F) (hj' : s*j=1) (hr' : r=s*o) (ho : o ≠ 0) :
      r = s⁻¹*r*j⁻¹ ∧ 1 = s⁻¹*r*o⁻¹ := by
    constructor
    · field_simp [right_ne_zero_of_mul (hj' ▸ one_ne_zero)]
      linear_combination r*hj'
    · rw [hr']; field_simp
  obtain ⟨hjinv,hoinv⟩ := hi _ _ hj rfl hm
  have hjinv' : r = s⁻¹*r*φ (proj (xi (if b then 2 else 1))) := by cases b <;> rw [inv]; all_goals exact hjinv
  have hoinv' : 1 = s⁻¹*r*φ (proj (xi (if b then 1 else 2))) := by cases b <;> rw [inv]; all_goals exact hoinv
  funext i
  cases b <;> fin_cases i <;>
    simp [letters,w,v,StationaryFaces.weight,inputs,Cert.chartSymbols,parameters,p,symbols,pos,vel,
      -map_inv₀] <;> first
    | rfl
    | exact h0
    | exact h7
    | exact hj.symm
    | exact hjinv'
    | exact hoinv'
    | exact ha'

end QS.TStar.StationaryRows
