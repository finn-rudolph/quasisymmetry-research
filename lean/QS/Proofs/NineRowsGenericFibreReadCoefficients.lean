module

public import QS.Proofs.NineRowsGenericFibreQuadraticRows
import QS.Lib.CertElimUniversal
import QS.Lib.NineRowsGenericFibreFaceQuotient
import Mathlib.Tactic.FinCases

/-! Read the three velocity slots of the grouped C1 polynomials in
the monic quadratic algebra. All other letters are base scalars. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def coeffBounds (c : CollisionCase) (i : Fin 9) :=
  (coefficientTable c i).all (fun t => decide (t.1<256^3 ∧ 0<t.2.den) &&
    t.2.num.all (fun s => decide (s.2<256^15)))

-- Every generated coefficient and velocity word is tested before truncation.
set_option maxRecDepth 16000 in
theorem all_coeffBounds (c : CollisionCase) (i : Fin 9) : coeffBounds c i=true := by
  cases c <;> fin_cases i <;> decide +kernel

theorem coeff_bounds (c : CollisionCase) (i : Fin 9) (t : ℕ × Poly) (ht : t ∈ coefficientTable c i) :
    t.1<256^3 ∧ 0<t.2.den ∧ ∀ v ∈ t.2.num,v.2<256^15 := by
  obtain ⟨hc,hp⟩ := Bool.and_eq_true_iff.mp (List.all_eq_true.mp (all_coeffBounds c i) t ht)
  obtain ⟨h₁,h₂⟩ := of_decide_eq_true hc
  exact ⟨h₁,h₂,fun v hv => of_decide_eq_true (List.all_eq_true.mp hp v hv)⟩

def quadLetters {A : Type} [CommRing A] (x : ℕ → A) (p : QuadPivot A) (j : ℕ) : QuadraticAlgebra A p.s0 p.s1 :=
  if j=15 then ⟨0,1⟩ else if j=16 then ⟨p.v0,p.v1⟩ else if j=17 then ⟨p.e0,p.e1⟩ else algebraMap A _ (x j)

theorem quadLetters_coeff {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : QuadPivot A) (f : Poly)
    (hf : ∀ t ∈ f.num, t.2<256^15) :
    f.qeval (quadLetters x p)=algebraMap A _ (f.qeval x) := by
  rw [face_qeval_map]
  unfold Poly.qeval Cert.eval
  congr 2
  apply List.map_congr_left
  intro t ht
  rw [mono_fin _ (hf t ht),mono_fin _ (hf t ht)]
  congr 1

theorem quadLetters_slots {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : QuadPivot A) (c : CollisionCase) :
    fixedSlots (quadLetters x p) c=baseQuad p ∘ quadSlots p (fixedSlots x c) := by
  let Q := QuadraticAlgebra A p.s0 p.s1
  let C := algebraMap A Q
  have hh : algebraMap ℚ Q (1/2)=C (algebraMap ℚ A (1/2)) :=
    DFunLike.congr_fun (Subsingleton.elim (algebraMap ℚ Q) (C.comp (algebraMap ℚ A))) _
  have he (j : Fin 3) : rawThree (quadLetters x p) c j=C (rawThree x c j) := by
    have hF : 4+C (x 6)=C (4+x 6) := by rw [map_add,map_ofNat]
    fin_cases j
    · exact hF
    · change algebraMap ℚ Q (1/2)*((if c=.k135 then C (x 9) else 0)-(4+C (x 6))*C (x 7))=C (_*((if c=.k135 then x 9 else 0)-(4+x 6)*x 7))
      rw [hh,hF,map_mul,map_sub,map_mul]
      split <;> simp only [map_zero]
    · change C (x 13)-(4+C (x 6))*C (x 10)=C (x 13-(4+x 6)*x 10)
      rw [hF,map_sub,map_mul]
  have hbase (a : A) : baseQuad p (a,0)=C a := rfl
  funext j
  by_cases hj : j<21
  · suffices H : ∀ j : Fin 21, fixedSlots (quadLetters x p) c j=baseQuad p (quadSlots p (fixedSlots x c) j) from H ⟨j,hj⟩
    intro j
    fin_cases j <;> first | exact he 0 | exact he 1 | exact he 2 | exact (map_one C).symm |
      exact (map_natCast C _).symm | rfl
  · have hq : quadSlots p (fixedSlots x c) j=(0,0) := by
      unfold quadSlots; split <;> first | omega | rw [fixedSlots,dif_neg hj]
    simp [fixedSlots,hj,Function.comp_apply,hq,hbase]

theorem fixed_quad_coefficients {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (p : QuadPivot A)
    (c : CollisionCase) (i : Fin 9) (hc : rowCoefficientCheck c i=true)
    (hz : ∀ t ∈ storedRow i,keepCoeff c i t.2=false →
      x 0^(stateTarget i-packedState t.2)*x 1^(velocityTarget i-packedVelocity t.2)=0) :
    let Q := QuadraticAlgebra A p.s0 p.s1
    let C := algebraMap A Q
    let U : Q := ⟨0,1⟩
    let V : Q := ⟨p.v0,p.v1⟩
    let E : Q := ⟨p.e0,p.e1⟩
    baseQuad p (quadRow p (fixedSlots x c) (x 0) (x 1) i) = algebraMap ℚ Q (rowFactor c i) *
      ((coefficientTable c i).map fun t => C (t.2.qeval x)*(U^digit t.1 0*(V^digit t.1 1*E^digit t.1 2))).sum := by
  dsimp only
  let Q := QuadraticAlgebra A p.s0 p.s1
  let C := algebraMap A Q
  let v := quadLetters x p
  have hcut (t : ℤ × ℕ) (ht : t ∈ storedRow i) (he : keepCoeff c i t.2=false) :
      v 0^(stateTarget i-packedState t.2)*v 1^(velocityTarget i-packedVelocity t.2)=0 := by
    change C _ ^ _ * C _ ^ _ = 0
    rw [← map_pow,← map_pow,← map_mul,hz t ht he,map_zero]
  have H := fixed_row_coefficients v c i hcut (fun t ht => (coeff_bounds c i t ht).2.1) hc
  rw [quadRow_value,← quadLetters_slots]
  refine H.trans (congrArg (_*·) ?_)
  unfold coeffAt
  congr 1
  apply List.map_congr_left
  intro t ht
  obtain ⟨hm,_,hp⟩ := coeff_bounds c i t ht
  rw [quadLetters_coeff _ _ _ hp,mono_fin _ hm]
  simp only [Fin.prod_univ_succ,Fin.prod_univ_zero,Fin.val_zero,Fin.val_succ,Nat.reduceAdd,mul_one,v,
    quadLetters,ite_true,Nat.reduceEqDiff,ite_false]
  ring

end
end QS.NineRowsGenericFibreProof
