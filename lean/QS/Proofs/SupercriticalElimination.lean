module

public import QS.Data.SupercriticalSlope
import QS.Lib.ResultantSpecialization
public import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.FieldTheory.AlgebraicClosure
public import Mathlib.RingTheory.Derivation.Basic
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.LinearCombination

namespace QS.TStar.SupercriticalSlope

open Polynomial

private theorem map_first {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (b y : R) :
    f (projectFirst b y) = projectFirst (f b) (f y) := by simp [projectFirst,map_ofNat]
private theorem map_second {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S) (b y : R) :
    f (projectSecond b y) = projectSecond (f b) (f y) := by simp [projectSecond,map_ofNat]

private theorem no_zero_fibre {K : Type} [Field K] [CharZero K] (b : K)
    (p : projectFirst b 0 = 0) (q : projectSecond b 0 = 0) : False := by
  simp [projectFirst,projectSecond] at p q
  grobner

private theorem projected_impossible {K : Type} [Field K] [CharZero K] [Algebra ℂ K] (b y : K)
    (hy : y = 0 ∨ Transcendental ℂ y) (p : projectFirst b y = 0) (q : projectSecond b y = 0) :
    False := by
  rcases hy with rfl | ht
  · exact no_zero_fibre b p q
  let P : Polynomial (Polynomial ℂ) := projectFirst X (C X)
  let Q : Polynomial (Polynomial ℂ) := projectSecond X (C X)
  let ev := (aeval (R := ℂ) y).toRingHom
  let σ := evalRingHom (0 : ℂ)
  have ep : P.eval₂ ev b = 0 := by
    change (eval₂RingHom ev b) (projectFirst _ _) = 0
    rw [map_first]; simpa [ev] using! p
  have eq : Q.eval₂ ev b = 0 := by
    change (eval₂RingHom ev b) (projectSecond _ _) = 0
    rw [map_second]; simpa [ev] using! q
  have sp : P.map σ = projectFirst X 0 := by
    change (mapRingHom σ) (projectFirst _ _) = _
    rw [map_first]; simp [σ]
  have sq : Q.map σ = projectSecond X 0 := by
    change (mapRingHom σ) (projectSecond _ _) = _
    rw [map_second]; simp [σ]
  have deg : P.natDegree ≤ 5 := by unfold P projectFirst; compute_degree!
  have deg0 : (P.map σ).natDegree = 5 := by
    rw [sp]; unfold projectFirst; simp; compute_degree!
  have deg' := deg.antisymm (deg0 ▸ (natDegree_map_le (p := P) (f := σ)))
  have cop : IsCoprime (P.map σ) (Q.map σ) := by
    rw [sp,sq]
    apply (Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℂ ℂ _ _).mpr
    intro a
    by_contra! H
    obtain ⟨p0,q0⟩ := H
    change (aeval a).toRingHom (projectFirst _ _) = 0 at p0
    change (aeval a).toRingHom (projectSecond _ _) = 0 at q0
    rw [map_first] at p0
    rw [map_second] at q0
    apply no_zero_fibre a <;> first | simpa using p0 | simpa using q0
  obtain ⟨r,hr,er⟩ := QS.exists_relation_of_coprime_specialization P Q ev b ep eq σ
    (deg0.trans deg'.symm) (by omega) cop
  exact ht ⟨r,hr,er⟩

private theorem deriv_num {K : Type} [Field K] (d : Derivation ℤ K K) (n : ℕ) [n.AtLeastTwo] :
    d (ofNat(n) : K) = 0 := d.map_natCast n

private theorem eliminate_speed {K : Type} [Field K] [CharZero K] (D : Derivation ℤ K K)
    (y b l : K) (hy : D y = dy y b) (hb : D b = db y b l) (hl : D l = dl y b l)
    (h : tangent y b l = 0) : projectFirst b y = 0 ∧ projectSecond b y = 0 := by
  have e := congrArg D h
  simp only [tangent,map_zero,map_add,map_sub,map_neg,D.leibniz,D.leibniz_pow,deriv_num,hy,hb,hl,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero,dy,db,dl] at e
  have h1 : first y b l = 0 := by unfold first; linear_combination e
  have e' := congrArg D h1
  simp only [first,map_zero,map_add,map_sub,map_neg,D.leibniz,D.leibniz_pow,deriv_num,hy,hb,hl,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,add_zero,dy,db,dl] at e'
  have h2 : second y b l = 0 := by unfold second; linear_combination e'
  unfold tangent at h
  unfold first at h1
  unfold second at h2
  constructor
  · unfold projectFirst; clear h2; grobner
  · unfold projectSecond; clear h1; grobner

/-- On this chart the normalized trace fixes the spin rate and C₃ and W₃₀ fix
both velocities. Three differentiations suffice to eliminate the speed without
dividing by its pivot, including at zero amplitude. -/
public theorem impossible {K : Type} [Field K] [CharZero K] [Algebra ℂ K]
    (d : Derivation ℤ K K) (h : ℂ) (x l p b : K) (ht : Transcendental ℂ x)
    (dh : d (algebraMap ℂ K h) = 0) (dx : d x = algebraMap ℂ K h-x^2+b)
    (db' : d b = b*(p-l))
    (hc : radial x l p b (algebraMap ℂ K h) (d p) = 0)
    (hw : trace x l p b (algebraMap ℂ K h) (d p) = 0)
    (hm : mixed x l p b (algebraMap ℂ K h) (d l) (d p) = 0) : False := by
  let H := algebraMap ℂ K h
  let y := H/x^2
  let b' := b/x^2
  let l' := l/x
  let p' := p/x
  let E := (676/x) • d
  have hn := ht.ne_zero
  have A : 13*p' = 5-y-5*b' := by
    dsimp only [p',y,b',H]
    field_simp
    unfold radial at hc; unfold trace at hw
    linear_combination -(2*hc+hw)/4
  have rd (z : K) : E (z/x) = 676*((d z/x^2)-(z/x)*(y-1+b')) := by
    simp only [E,Derivation.smul_apply,d.leibniz_div,smul_eq_mul,dx,y,b',H]
    field_simp <;> ring
  have rd2 (z : K) : E (z/x^2) = 676*((d z/x^3)-2*(z/x^2)*(y-1+b')) := by
    simp only [E,Derivation.smul_apply,d.leibniz_div,d.leibniz_pow,smul_eq_mul,nsmul_eq_mul,
      Nat.cast_ofNat,Nat.reduceSub,pow_one,dx,y,b',H]
    field_simp <;> ring
  have hdy : E y = dy y b' := by rw [show E y = _ from rd2 H,show d H = 0 from dh]; unfold dy; ring
  have hdb : E b' = db y b' l' := by
    have he : d b/x^3 = b'*(p'-l') := by rw [db']; dsimp only [b',p',l']; field_simp <;> ring
    rw [show E b' = _ from rd2 b,he]
    unfold db; linear_combination 52*b'*A
  have cn : radial 1 l' p' b' y (d p/x^2) = 0 := by
    unfold radial at hc ⊢; dsimp only [y,b',p',l',H]; field_simp; linear_combination hc
  have mn : mixed 1 l' p' b' y (d l/x^2) (d p/x^2) = 0 := by
    unfold mixed at hm ⊢; dsimp only [y,b',p',l',H]; field_simp; linear_combination hm
  unfold radial at cn; unfold mixed at mn
  have hdl : E l' = dl y b' l' := by
    rw [show E l' = _ from rd l]; unfold dl; grobner
  have et := congrArg E A
  simp only [map_sub,E.leibniz,deriv_num,hdb,hdy,smul_eq_mul,mul_zero,add_zero,
    show E p' = _ from rd p,dy,db] at et
  have htg : tangent y b' l' = 0 := by unfold tangent; grobner
  obtain ⟨f,g⟩ := eliminate_speed E y b' l' hdy hdb hdl htg
  apply projected_impossible b' y _ f g
  by_cases hh : h = 0
  · exact Or.inl (by simp [y,H,hh])
  right
  intro halg
  let L := algebraicClosure ℂ K
  have hh' : H ≠ 0 := (_root_.map_ne_zero (algebraMap ℂ K)).mpr hh
  have e : x^2 = H/y := by dsimp only [y]; field_simp
  apply ht.pow (by decide : 0 < 2)
  rw [e,← mem_algebraicClosure_iff]
  exact L.div_mem (L.algebraMap_mem h) (mem_algebraicClosure_iff.mpr halg)

end QS.TStar.SupercriticalSlope
