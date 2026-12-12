module

public import QS.Proofs.NineRowsGenericFibreQuadraticCheck
public import QS.Lib.NineRowsGenericFibreTableMap
public import QS.Proofs.NineRowsGenericFibreCoefficientSemantics

/-! Transport the two remainder coefficients separately. This permits a
quotient or an anchored h difference before the quadratic substitution. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar.Grading
noncomputable section

def quadSlots {A : Type} [CommRing A] (p : QuadPivot A) (y : ℕ → A) : ℕ → A × A
  | 4 => (0,1)
  | 5 => (p.v0,p.v1)
  | 6 => (p.e0,p.e1)
  | j => (y j,0)

def quadRow {A : Type} [CommRing A] [Algebra ℚ A] (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) : A × A :=
  familyRecipe ((ringOps A).quadratic p.s0 p.s1) i (quadSlots p y) (z,0) (h,0)

theorem quadRow_trace {A : Type} [CommRing A] [Algebra ℚ A] (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) :
    ((traceRow p y z h i).re,(traceRow p y z h i).im)=quadRow p y z h i := by
  let f (a : PivotTrace A) := (a.re,a.im)
  have t : TableMap (PivotTrace.ops (y 4) p.s0 p.s1) ((ringOps A).quadratic p.s0 p.s1) f := by
    constructor
    · intro q; simp [f,PivotTrace.ops,PivotTrace.constant,TableOps.quadratic,ringOps]
    · intro a b; rfl
    · intro a b; simp [f,PivotTrace.ops,PivotTrace.mul,TableOps.quadratic,ringOps,mul_assoc,add_comm,add_left_comm]
  have hx : f ∘ traceSlots p y = quadSlots p y := by
    funext j
    rcases j with _|j; · rfl
    rcases j with _|j; · rfl
    rcases j with _|j; · rfl
    rcases j with _|j; · rfl
    rcases j with _|j; · rfl
    rcases j with _|j; · rfl
    rcases j with _|j <;> rfl
  exact (t.recipe i _ _ _).trans (by rw [hx]; rfl)

theorem quadRow_map {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) :
    (f (quadRow p y z h i).1,f (quadRow p y z h i).2) = quadRow (p.map f) (f ∘ y) (f z) (f h) i := by
  let F (a : A × A) := (f a.1,f a.2)
  have t : TableMap ((ringOps A).quadratic p.s0 p.s1) ((ringOps B).quadratic (f p.s0) (f p.s1)) F := by
    constructor
    · intro q; have h := DFunLike.congr_fun (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B)) q
      simp [TableOps.quadratic,F,ringOps,show f (algebraMap ℚ A q)=algebraMap ℚ B q from h]
    · intro a b; simp [TableOps.quadratic,F,ringOps]
    · intro a b; simp [TableOps.quadratic,F,ringOps]
  have hx : F ∘ quadSlots p y=quadSlots (p.map f) (f ∘ y) := by
    funext j; unfold quadSlots; split <;> simp [F,QuadPivot.map,Function.comp_def, *]
  have H := t.recipe i (quadSlots p y) (z,0) (h,0)
  rw [hx] at H
  simpa only [quadRow,F,QuadPivot.map,map_zero] using H

def baseQuad {A : Type} [CommRing A] (p : QuadPivot A) (a : A × A) : QuadraticAlgebra A p.s0 p.s1 := ⟨a.1,a.2⟩

theorem quadRow_value {A : Type} [CommRing A] [Algebra ℚ A] (p : QuadPivot A) (y : ℕ → A) (z h : A) (i : Fin 9) :
    baseQuad p (quadRow p y z h i)=familyRow i (baseQuad p ∘ quadSlots p y) (algebraMap A _ z) (algebraMap A _ h) := by
  let Q := QuadraticAlgebra A p.s0 p.s1
  let r : (ringOps A).Represents A := ⟨(·=·),fun _ => rfl,fun h k => congrArg₂ (·+·) h k,fun h k => congrArg₂ (·*·) h k⟩
  let t := r.quadRep p.s0 p.s1 (s₀ := p.s0) (s₁ := p.s1) rfl rfl
  have H : t.rel (quadRow p y z h i) (familyRow i (baseQuad p ∘ quadSlots p y) (algebraMap A Q z) (algebraMap A Q h)) :=
    familyRecipe_read t i _ _ _ _ _ _ (fun _ => ⟨rfl,rfl⟩) ⟨rfl,rfl⟩ ⟨rfl,rfl⟩
  exact QuadraticAlgebra.ext H.1 H.2

def scalarSplitMap {A B : Type} [CommRing A] [CommRing B] (f : A →+* B) (h : A) : HSplit A h →+* HSplit B (f h) where
  toFun z := ⟨f z.re,f z.im⟩
  map_one' := by apply QuadraticAlgebra.ext <;> first | exact map_one f | exact map_zero f
  map_mul' a b := by
    apply QuadraticAlgebra.ext
    · change f (a.re*b.re+0*a.im*b.im)=f a.re*f b.re+0*f a.im*f b.im
      simp
    · change f (a.re*b.im+a.im*b.re+h*a.im*b.im)=f a.re*f b.im+f a.im*f b.re+f h*f a.im*f b.im
      simp
  map_zero' := by apply QuadraticAlgebra.ext <;> exact map_zero f
  map_add' a b := by apply QuadraticAlgebra.ext <;> exact map_add f _ _

end
end QS.NineRowsGenericFibreProof
