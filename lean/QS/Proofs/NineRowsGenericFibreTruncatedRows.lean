module

public import QS.Proofs.NineRowsGenericFibreReadCoefficients
public import QS.Proofs.NineRowsGenericFibreMovingData
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Evaluate the anchored h difference after quotienting by the next
radial power. The degree lost on dividing by h is its weight. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

theorem split_power {A : Type} [CommRing A] (h : A) (n : ℕ) :
    (⟨0,1⟩ : HSplit A h)^(n+1)=⟨0,h^n⟩ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,ih]
    apply QuadraticAlgebra.ext <;> simp [QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,pow_succ,mul_comm]

theorem radial_product_nil {A : Type} [CommRing A] (r Z H : A) (w v n : ℕ) (hr : r^(n+1)=0) (a b : ℕ)
    (h : n<w*a+v*b) : (r^w*Z)^a*(r^v*H)^b=0 := by
  obtain ⟨d,he⟩ := Nat.exists_eq_add_of_le h
  rw [mul_pow,mul_pow,← pow_mul,← pow_mul,mul_mul_mul_comm,← pow_add,he,pow_add,hr,zero_mul,zero_mul]

theorem split_cut {A : Type} [CommRing A] (r Z H : A) (w v n : ℕ) (hr : r^(n+1)=0) (a b : ℕ)
    (h : n+v<w*a+v*b) :
    (algebraMap A (HSplit A (r^v*H)) (r^w*Z))^a*(⟨0,1⟩ : HSplit A (r^v*H))^b=0 := by
  cases b with
  | zero =>
    simp only [pow_zero,mul_one,← map_pow]
    have h1 := radial_product_nil r Z H w v n hr a 0 (by omega)
    rw [pow_zero,mul_one] at h1
    rw [h1,map_zero]
  | succ b =>
    have h1 := radial_product_nil r Z H w v n hr a b (by rw [Nat.mul_succ] at h; omega)
    rw [split_power,← map_pow]
    apply QuadraticAlgebra.ext
    · change _*0+0*0*_=0; ring
    · change (r^w*Z)^a*(r^v*H)^b+0*0+(r^v*H)*0*(r^v*H)^b=0; simpa only [zero_mul,mul_zero,add_zero] using h1

theorem rawThree_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (φ : A →+* B)
    (x : ℕ → A) (c : CollisionCase) (j : Fin 3) : rawThree (φ ∘ x) c j=φ (rawThree x c j) := by
  have hrat (q : ℚ) : algebraMap ℚ B q=φ (algebraMap ℚ A q) :=
    DFunLike.congr_fun (Subsingleton.elim (algebraMap ℚ B) (φ.comp (algebraMap ℚ A))) q
  fin_cases j
  · change 4+φ (x 6)=φ (4+x 6); rw [map_add,map_ofNat]
  · change algebraMap ℚ B (1/2)*((if c=.k135 then φ (x 9) else 0)-(4+φ (x 6))*φ (x 7)) =
      φ (_*((if c=.k135 then x 9 else 0)-(4+x 6)*x 7))
    rw [map_mul,map_sub,map_mul,map_add,map_ofNat,hrat]; split <;> simp only [map_zero]
  · change φ (x 13)-(4+φ (x 6))*φ (x 10)=φ (x 13-(4+x 6)*x 10)
    rw [map_sub,map_mul,map_add,map_ofNat]

theorem fixedSlots_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B] (φ : A →+* B)
    (x : ℕ → A) (c : CollisionCase) : fixedSlots (φ ∘ x) c=φ ∘ fixedSlots x c := by
  funext j
  by_cases h : j<21
  · suffices H : ∀ j : Fin 21, fixedSlots (φ ∘ x) c j=φ (fixedSlots x c j) from H ⟨j,h⟩
    intro j; fin_cases j <;> first
      | rfl
      | exact (map_one φ).symm
      | exact (map_natCast φ _).symm
      | exact rawThree_map φ x c 0
      | exact rawThree_map φ x c 1
      | exact rawThree_map φ x c 2
  · simp [fixedSlots,h,Function.comp_def]

theorem fixedSlots_split {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) :
    fixedSlots (splitInput x) c=algebraMap A (HSplit A (x 1)) ∘ fixedSlots x c := by
  rw [← fixedSlots_map]
  funext j
  simp [fixedSlots,rawThree,splitInput,Function.comp_def]

private theorem split_scale_parts {A : Type} [CommRing A] [Algebra ℚ A] (h : A) (s t : HSplit A h)
    (v : HSplit A h × HSplit A h) (q : QuadraticAlgebra (HSplit A h) s t) (b : ℚ)
    (hv : (⟨v.1,v.2⟩ : QuadraticAlgebra (HSplit A h) s t)=algebraMap ℚ _ b*q) :
    (v.1.im,v.2.im)=(algebraMap ℚ A b*q.re.im,algebraMap ℚ A b*q.im.im) := by
  let S := HSplit A h
  let Q := QuadraticAlgebra S s t
  have hc : algebraMap ℚ Q b=algebraMap S Q (algebraMap A S (algebraMap ℚ A b)) :=
    DFunLike.congr_fun (Subsingleton.elim (algebraMap ℚ Q) ((algebraMap S Q).comp ((algebraMap A S).comp (algebraMap ℚ A)))) b
  rw [hc] at hv
  have hr := congrArg (fun a : Q => a.re.im) hv
  have hi := congrArg (fun a : Q => a.im.im) hv
  apply Prod.ext
  · simpa only [Q,S,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,QuadraticAlgebra.algebraMap_re,
      QuadraticAlgebra.algebraMap_im,zero_mul,mul_zero,add_zero,zero_add] using hr
  · simpa only [Q,S,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul,QuadraticAlgebra.algebraMap_re,
      QuadraticAlgebra.algebraMap_im,zero_mul,mul_zero,add_zero,zero_add] using hi



private def finiteQuadSum {A : Type} [CommRing A] [Algebra ℚ A] (p : QuadPivot A) (x : ℕ → A)
    (c : CollisionCase) (i : Fin 9) : QuadraticAlgebra A p.s0 p.s1 :=
  let Q := QuadraticAlgebra A p.s0 p.s1
  let X : Q := ⟨0,1⟩
  let V : Q := ⟨p.v0,p.v1⟩
  let E : Q := ⟨p.e0,p.e1⟩
  ((coefficientTable c i).map fun t => algebraMap A Q (t.2.qeval x) *
    (X^digit t.1 0*(V^digit t.1 1*E^digit t.1 2))).sum

private theorem scaled_parts_generic {A : Type} [CommRing A] [Algebra ℚ A] (h : A) (c : CollisionCase)
    (i : Fin 9) (p : QuadPivot (HSplit A h)) (X : ℕ → HSplit A h) (hc : rowCoefficientCheck c i=true)
    (hz : ∀ t ∈ storedRow i, keepCoeff c i t.2=false →
      X 0^(stateTarget i-packedState t.2)*X 1^(velocityTarget i-packedVelocity t.2)=0) :
    let v := quadRow p (fixedSlots X c) (X 0) (X 1) i
    let q := finiteQuadSum p X c i
    (v.1.im,v.2.im)=(algebraMap ℚ A (rowFactor c i)*q.re.im,algebraMap ℚ A (rowFactor c i)*q.im.im) :=
  split_scale_parts h p.s0 p.s1 _ (finiteQuadSum p X c i) (rowFactor c i) (fixed_quad_coefficients X p c i hc hz)

-- Read directly in the finite pivot presentation, keeping its two
-- multiplication parameters shared in every quadratic term.
private theorem quadProgram_finite {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (c : CollisionCase) (i : Fin 9) (n : ℕ)
    (hz : ∀ a b,n<faceWeight c.wz c.wh a+faceWeight c.wz c.wh b → mono x a*mono x b=0)
    (hden : ∀ t ∈ coefficientTable c i, 0<t.2.den) :
    let out := quadraticProgram c i n
    let q := finiteQuadSum (finitePivot c (splitInput x)) (splitInput x) c i
    polyRep x out.1.2 q.re.im ∧ polyRep x out.2.2 q.im.im := by
  let R := HSplit A (x 1)
  let o := lightOps (faceWeight c.wz c.wh) n
  let r := lightRep x _ _ hz
  have h0 : r.rel (o.rat 0) 0 := by simpa only [map_zero] using r.rat 0
  let inner := r.quadRep 0 (x 1) h0 (ordinaryRep_var x 1)
  have splitp (p : Poly) (hd : 0<p.den) : inner.rel (splitPoly p) (p.qeval (splitInput x)) := by
    rw [splitPoly_read]
    constructor <;> intro s hs <;> cases Option.some.inj hs <;> exact ⟨hd,rfl⟩
  have hd (j : Fin 6) : 0<(c.pivot j).den := by cases c <;> fin_cases j <;> decide +kernel
  let p := finitePivot c (splitInput x)
  let q := inner.quadRep p.s0 p.s1 (splitp _ (hd 4)) (splitp _ (hd 5))
  let Q := QuadraticAlgebra R p.s0 p.s1
  let X : Q := ⟨0,1⟩
  let V : Q := ⟨p.v0,p.v1⟩
  let F : Q := ⟨p.e0,p.e1⟩
  let innerOps := o.quadratic (o.rat 0) (some (varPoly 1))
  have hx : q.rel (innerOps.rat 0,innerOps.rat 1) X := ⟨by simpa only [map_zero] using inner.rat 0,by simpa only [map_one] using inner.rat 1⟩
  have hv : q.rel (splitPoly (c.pivot 0),splitPoly (c.pivot 1)) V := ⟨splitp _ (hd 0),splitp _ (hd 1)⟩
  have he : q.rel (splitPoly (c.pivot 2),splitPoly (c.pivot 3)) F := ⟨splitp _ (hd 2),splitp _ (hd 3)⟩
  have hmul (v : R) (w : Q) : (algebraMap R Q v*w).re=v*w.re ∧ (algebraMap R Q v*w).im=v*w.im := by
    simp [Q,QuadraticAlgebra.re_mul,QuadraticAlgebra.im_mul]
  have H : q.rel (quadraticProgram c i n) (finiteQuadSum p (splitInput x) c i) := by
    apply q.sum
    intro t ht
    have hm := q.mul (tablePower_rep q hx (digit t.1 0)) (q.mul (tablePower_rep q hv (digit t.1 1)) (tablePower_rep q he (digit t.1 2)))
    have hs := splitp t.2 (hden t ht)
    constructor
    · change inner.rel _ ((algebraMap R Q _ * _).re)
      rw [(hmul _ _).1]
      exact inner.mul hs hm.1
    · change inner.rel _ ((algebraMap R Q _ * _).im)
      rw [(hmul _ _).2]
      exact inner.mul hs hm.2
  exact ⟨H.1.2,H.2.2⟩


private theorem pull_scaled_parts {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (i : Fin 9) (x : ℕ → A)
    (hcut : ∀ t ∈ storedRow i, keepCoeff c i t.2=false →
      (algebraMap A (HSplit A (x 1)) (x 0))^(stateTarget i-packedState t.2)*
        (⟨0,1⟩ : HSplit A (x 1))^(velocityTarget i-packedVelocity t.2)=0)
    (h₁ : rowCoefficientCheck c i=true) :
    let p := finitePivot c (splitInput x)
    let q := finiteQuadSum p (splitInput x) c i
    dividedQuad p (fixedSlots x c) (x 0) i=
      (algebraMap ℚ A (rowFactor c i)*q.re.im,algebraMap ℚ A (rowFactor c i)*q.im.im) := by
  let X := splitInput x
  let p := finitePivot c X
  have hs : fixedSlots X c=algebraMap A (HSplit A (x 1)) ∘ fixedSlots x c := fixedSlots_split x c
  have H := scaled_parts_generic (x 1) c i p X h₁ hcut
  dsimp only at H
  rw [hs] at H
  exact H

-- Match both component maps in the quadratic algebra over the h-difference algebra.
set_option maxHeartbeats 900000 in
theorem compare_divided_fixed {A : Type} [CommRing A] [Algebra ℚ A] (c : CollisionCase) (i : Fin 9) (x : ℕ → A)
    (hcut : ∀ t ∈ storedRow i, keepCoeff c i t.2=false →
      (algebraMap A (HSplit A (x 1)) (x 0))^(stateTarget i-packedState t.2)*
        (⟨0,1⟩ : HSplit A (x 1))^(velocityTarget i-packedVelocity t.2)=0)
    (hw : ∀ a b, c.pOrder<faceWeight c.wz c.wh a+faceWeight c.wz c.wh b → mono x a*mono x b=0)
    (h₁ : rowCoefficientCheck c i=true) (h₂ : quadraticCheck c i=true) :
    dividedQuad (finitePivot c (splitInput x)) (fixedSlots x c) (x 0) i =
      (algebraMap ℚ A (rowFactor c i)*(rowResidual c i).1.qeval x,
       algebraMap ℚ A (rowFactor c i)*(rowResidual c i).2.qeval x) := by
  have he := pull_scaled_parts c i x hcut h₁
  dsimp only at he
  obtain ⟨hr,hi⟩ := quadProgram_finite x c i c.pOrder hw (fun t ht => (coeff_bounds c i t ht).2.1)
  obtain ⟨hR,hI⟩ := Bool.and_eq_true_iff.mp h₂
  rw [matchesPoly_sound x hr hR,matchesPoly_sound x hi hI] at he
  exact he

end
end QS.NineRowsGenericFibreProof
