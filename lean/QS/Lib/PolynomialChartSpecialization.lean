module

public import QS.Lib.PolynomialChartExpressions
public import QS.Lib.ResultantSpecialization
public import QS.Lib.CertElimGcd
import QS.Lib.CertElimProduct
public import QS.Lib.CertElimUniversal
public import Mathlib.RingTheory.Algebraic.Basic

/-! A projected equation is a polynomial in l whose coefficients are ordinary
integer polynomials in b. A degree-preserving coprime fiber excludes a common
zero at any transcendental b. -/

@[expose] public section
namespace QS.IntegerPolynomialIdentity
open Polynomial Cert Cert.ModArith

def hornerList {R : Type*} [CommRing R] (x : R) (p : List R) :=
  p.foldr (fun a r => a+x*r) 0

theorem Expr.eval_horner {n : ℕ} {R : Type*} [CommRing R] (v : Fin n → R)
    (x : Expr n) (p : List (Expr n)) : (Expr.horner x p).eval v =
      hornerList (x.eval v) (p.map (Expr.eval v)) := by
  induction p with
  | nil => simp [Expr.horner,Expr.eval,hornerList]
  | cons a t ih =>
    cases t with
    | nil => simp [Expr.horner,hornerList]
    | cons b s => exact congrArg (fun z => a.eval v + x.eval v*z) ih

def rowValue {R : Type*} [CommRing R] (b : R) (p : List ℤ) := hornerList b (p.map Int.cast)
def atTwo (p : List (List ℤ)) := p.map (rowValue (2 : ℤ))
private noncomputable def family (p : List (List ℤ)) : Polynomial (Polynomial ℤ) :=
  formalU (p.map upoly)

private theorem rowValue_eval₂ {R : Type*} [CommRing R] (b : R) (p : List ℤ) :
    (upoly p).eval₂ (Int.castRingHom R) b = rowValue b p := by
  induction p with
  | nil => simp [rowValue,hornerList]
  | cons a t ih =>
    rw [upoly_cons, eval₂_add, eval₂_mul, eval₂_C, eval₂_X, ih]; rfl

private theorem family_root {n : ℕ} {R : Type*} [CommRing R] (v : Fin n → R)
    (b l : Expr n) (p : List (List ℤ)) :
    (family p).eval₂ (eval₂RingHom (Int.castRingHom R) (b.eval v)) (l.eval v) =
      (Expr.dense2 b l p).eval v := by
  simp only [Expr.dense2,Expr.eval_horner, List.map_map,Function.comp_def,Expr.dense1,Expr.eval]
  induction p with
  | nil => simp [family,formalU,hornerList]
  | cons a t ih =>
    change (C _ + X * family t).eval₂ _ _ = _ + _ * _
    simp only [eval₂_add,eval₂_mul,eval₂_C,eval₂_X,coe_eval₂RingHom,ih,rowValue_eval₂]
    rfl

private theorem specialization (p : List (List ℤ)) :
    (family p).map ((Int.castRingHom ℚ).comp (evalRingHom (2 : ℤ))) =
      (upoly (atTwo p)).map (Int.castRingHom ℚ) := by
  induction p with
  | nil => simp [family,formalU,atTwo]
  | cons a t ih =>
    change (C _ + X * family t).map _ = (C _ + X * upoly (atTwo t)).map _
    simp only [Polynomial.map_add,Polynomial.map_mul,map_C,map_X,ih,RingHom.comp_apply,coe_evalRingHom]
    congr 3
    simpa [eval₂_at_apply] using rowValue_eval₂ (2 : ℤ) a

theorem parameter_ne {K : Type} [Field K] [CharZero K] {b : K} (hb : Transcendental ℤ b)
    (c : Expr 1) (hc : c.eval ![(2 : ℤ)] ≠ 0) : c.eval ![b] ≠ 0 := by
  let p := c.eval ![(Polynomial.X : Polynomial ℤ)]
  have point {A : Type} [CommRing A] (u : A) : (aeval u : Polynomial ℤ →ₐ[ℤ] A) p = c.eval ![u] := by
    change (aeval u).toRingHom (c.eval _) = _
    rw [Expr.map_eval]; congr 1; funext j; fin_cases j; simp
  intro h
  have hn : p ≠ 0 := fun hz => hc (by rw [←point (2 : ℤ),hz,map_zero])
  exact hb ⟨p,hn,(point b).trans h⟩

theorem parameter_factor_ne {K : Type} [Field K] [CharZero K] {n : ℕ} (i : Fin n)
    (v : Fin n → K) (hb : Transcendental ℤ (v i)) (f : Expr n) (c : Expr 1) (g : Expr n)
    (hc : c.eval ![(2 : ℤ)] ≠ 0) (hg : g.eval v ≠ 0)
    (he : (f.sub ((c.subst ![.var i]).mul g)).test = true) : f.eval v ≠ 0 := by
  rw [Expr.eq_of_test _ _ he v,Expr.eval,Expr.eval_subst]
  apply mul_ne_zero _ hg
  convert parameter_ne hb c hc using 2
  funext j; fin_cases j; rfl

def coprimeFiber (p q : List (List ℤ)) (prime fuel : ℕ) : Prop :=
  let s := atTwo p
  let t := atTwo q
  isPrimeTD prime = true ∧ modZ prime (lastZ s) ≠ 0 ∧
    gcdLoop prime fuel t.length s.length (revAcc [] (modL prime t)) (revAcc [] (modL prime s)) = true

theorem exclude_common_root {K : Type} [Field K] [CharZero K] {n : ℕ} (v : Fin n → K)
    (b l : Expr n) (p q : List (List ℤ)) (prime fuel : ℕ) (hc : coprimeFiber p q prime fuel)
    (hpos : 1 < p.length) (hb : Transcendental ℤ (b.eval v))
    (hp : (Expr.dense2 b l p).eval v = 0) (hq : (Expr.dense2 b l q).eval v = 0)
    (hlead : (atTwo p).getD (p.length-1) 0 ≠ 0) : False := by
  let σ := (Int.castRingHom ℚ).comp (evalRingHom (2 : ℤ))
  have hd : (family p).natDegree ≤ p.length-1 := by
    apply natDegree_le_iff_coeff_eq_zero.mpr
    intro i hi; rw [family,formalU_coeff]; simp [List.getD,List.getElem?_eq_none (by simp; omega : (p.map upoly).length ≤ i)]
  have hs : ((family p).map σ).natDegree = p.length-1 := by
    apply natDegree_eq_of_le_of_coeff_ne_zero (natDegree_map_le.trans hd)
    rw [show (family p).map σ = _ from specialization p,coeff_map,upoly_coeff_getD]
    change ((atTwo p).getD (p.length-1) 0 : ℚ) ≠ 0
    exact_mod_cast hlead
  have hdeg : (family p).natDegree = p.length-1 := hd.antisymm (hs ▸ natDegree_map_le (f := σ))
  obtain ⟨a,c,d⟩ := hc
  have hcp := coprime_cofactors a _ _ c fuel d
  rw [←specialization p,←specialization q] at hcp
  obtain ⟨f,hf,he⟩ := QS.exists_relation_of_coprime_specialization (family p) (family q)
    (eval₂RingHom (Int.castRingHom K) (b.eval v)) (l.eval v)
    ((family_root v b l p).trans hp) ((family_root v b l q).trans hq)
    σ (hs.trans hdeg.symm) (by omega) hcp
  exact hb ⟨f,hf,he⟩

end QS.IntegerPolynomialIdentity
