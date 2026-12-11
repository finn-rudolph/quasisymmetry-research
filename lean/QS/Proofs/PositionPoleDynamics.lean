module

public import QS.Proofs.PositionPoleQuotient
import QS.Proofs.Places
import Mathlib.Tactic

/-! The six components of the differential system on each square-zero quotient. -/

@[expose] public section
namespace QS.TStar.PositionPole

def pack {A : Type*} [Zero A] (r l m e a b : A) : ℕ → A
  | 0 => r | 1 => l | 2 => m | 3 => e | 4 => a | 5 => b | _ => 0

def half {A : Type*} [CommRing A] [Algebra ℚ A] : A := algebraMap ℚ A (1/2)

def speed {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) : A :=
  half*(x 1+x 0*x 2)+2*x 0^2+x 0*x 5

def components {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (v : Fin 3 → A) :
    Fin 6 → A :=
  ![(1-x 0^2)*(half*x 2+2*x 0+x 5),
    v 0 + v 1 - speed x*x 1,
    v 0 - v 1 - speed x*x 2,
    v 2-2*speed x*x 3,
    -speed x*x 4-(x 4)^2-x 5*(1+x 0),
    x 5*(2-2*x 4-x 5-speed x)]

theorem map_components {A B : Type*} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (h : A →+* B) (x : ℕ → A) (v : Fin 3 → A) (j : Fin 6) :
    h (components x v j) = components (h ∘ x) (h ∘ v) j := by
  fin_cases j <;> simp [components,speed,half,RingHom.map_rat_algebraMap,Function.comp_def,map_ofNat]

variable {F : Type} [Field F] [CharZero F] [Algebra ℂ F]

private theorem raw_dynamics (D : Derivation ℂ F F) (p c d t a u v e b h : F)
    (hp : p*(c+d)=1) (Db : D b=0)
    (Dc : D c=c*(u+b*t+2*(c-d))) (Dd : D d=d*(v-b*t-2*(c-d)))
    (Da : D a=h-a^2-2*b*t*c) (Dt : D t=t*(2*(c+d-a)-b*t)) :
    let x := pack (p*(c-d)) (p*(u+v)) (p*(u-v)) (p^2*e) (p*a) (p*b*t)
    let s : Fin 3 → F := ![p^2*D u,p^2*D v,p^3*D e]
    ∀ j : Fin 6, p*D (x j) = components x s j + (if j=4 then p^2*h else 0) := by
  let x := pack (p*(c-d)) (p*(u+v)) (p*(u-v)) (p^2*e) (p*a) (p*b*t)
  let s : Fin 3 → F := ![p^2*D u,p^2*D v,p^3*D e]
  change ∀ j : Fin 6, p*D (x j) = components x s j + _
  have hh : (half:F) = 1/2 := by norm_num [half]
  have K : p^2*D (c+d) = speed x := by
    rw [map_add,Dc,Dd]
    change _ = half*(p*(u+v)+p*(c-d)*(p*(u-v))) + 2*(p*(c-d))^2 + p*(c-d)*(p*b*t)
    rw [hh]
    linear_combination p*(u+v)/2*hp
  have hdp := congrArg D hp
  rw [D.leibniz,D.map_one_eq_zero,smul_eq_mul,smul_eq_mul] at hdp
  have dp : D p= -speed x := by
    rw [←K]
    linear_combination p*hdp - D p*hp
  have hcd : 1-(p*(c-d))^2 = 4*(p*c)*(p*d) := by
    linear_combination -(p*(c+d)+1)*hp
  intro j
  fin_cases j
  · change p*D (p*(c-d)) = (1-(p*(c-d))^2)*(half*(p*(u-v))+2*(p*(c-d))+p*b*t) + 0
    rw [D.leibniz,smul_eq_mul,smul_eq_mul,dp,←K,map_add,map_sub,Dc,Dd,hcd,hh]
    linear_combination -(p^2*(c*(u+b*t+2*(c-d))-d*(v-b*t-2*(c-d))))*hp
  · change p*D (p*(u+v)) = _ + 0
    simp [components,x,s,pack,D.leibniz,smul_eq_mul,dp]
    ring
  · change p*D (p*(u-v)) = _ + 0
    simp [components,x,s,pack,D.leibniz,smul_eq_mul,dp]
    ring
  · change p*D (p^2*e) = _ + 0
    simp [components,x,s,pack,D.leibniz,D.leibniz_pow,smul_eq_mul,nsmul_eq_mul,dp]
    ring
  · change p*D (p*a) = _ + p^2*h
    simp [components,x,s,pack,D.leibniz,smul_eq_mul,dp,Da]
    linear_combination -(p*b*t)*hp
  · change p*D (p*b*t) = _ + 0
    simp [components,x,s,pack,D.leibniz,smul_eq_mul,dp,Db,Dt]
    linear_combination 2*(p*b*t)*hp

variable {k : Constants ℂ} {φ : ChartRing →ₐ[ℂ] F} {δ : Derivation ℂ F F}
  {ν : AddValuation F (WithTop ℤ)} (P : BoundedChart k φ δ ν)

noncomputable def fieldSeeds {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) : Fin 3 → A :=
  fun i => formValue x (seed ⟨i.val,by omega⟩)

structure Dynamics {A : Type*} [CommRing A] [Algebra ℚ A]
    (D : Derivation ℚ A A) (x : ℕ → A) : Prop where
  deriv (j : Fin 6) : D (x j) = components x (fieldSeeds x) j
  rows (j : Fin 3) : formValue x (seed (Fin.natAdd 3 j)) = 0

theorem components_congr {A : Type*} [CommRing A] [Algebra ℚ A] (x y : ℕ → A)
    (v : Fin 3 → A) (h : ∀ j : Fin 6, x j = y j) (i : Fin 6) :
    components x v i = components y v i := by
  have h0 := h 0; have h1 := h 1; have h2 := h 2
  have h3 := h 3; have h4 := h 4; have h5 := h 5
  change x 0=y 0 at h0; change x 1=y 1 at h1; change x 2=y 2 at h2
  change x 3=y 3 at h3; change x 4=y 4 at h4; change x 5=y 5 at h5
  fin_cases i <;> simp [components,speed,h0,h1,h2,h3,h4,h5]

theorem quotient_dynamics {A : Type*} [CommRing A] [Algebra ℚ A]
    (hν : IsPlace ν) (hi : ∀ z, δ (φ z) = φ (D k z))
    (hr : ∀ j : Fin 3, φ (row k j.castSucc)=0)
    (q : valRing ν →+* A) (hp : (q P.scale)^2=0) (Dq : Derivation ℚ A A)
    (ed : valRing ν → valRing ν) (hed : ∀ z, (ed z : F) = (P.scale:F)*δ (z:F))
    (hq : ∀ z, Dq (q z) = q (ed z)) : Dynamics Dq (normalParameters P q) := by
  let O := valRing ν
  letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
  let ι := (valRing ν).subtype
  let x := normalParameters P (RingHom.id O)
  have natural {T : Type} [CommRing T] [Algebra ℚ T] (f : O →+* T) (j : ℕ) :
      f (x j) = normalParameters P f j := by
    exact ChartCalc.Expr.map_ringValue f _ _
  have naturalQ (j : ℕ) : q (x j) = normalParameters P q j :=
    ChartCalc.Expr.map_ringValue q _ _
  let p := (P.scale:F)
  let c := φ (coord .c); let d := φ (coord .d); let t := φ (coord .t)
  let a := φ (coord .a); let u := φ (coord .u); let v := φ (coord .v)
  let e := φ (coord .eta); let b := algebraMap ℂ F k.dl
  let H := placeConstants hν k.hF
  have pp : p*(c+d)=1 := by
    change (P.scale:F)*(φ (coord .c)+φ (coord .d))=1
    rw [←map_add,P.scale_eq,inv_mul_cancel₀ (by intro h; exact P.nonzero (by rw [P.scale_eq,h,inv_zero]))]
  have sig : φ (sigma k)=b*t+2*(c-d) := by
    simp only [sigma,map_add,map_mul,map_ofNat,map_sub,AlgHom.commutes,b,t,c,d]
  have dc : δ c=c*(u+b*t+2*(c-d)) := by
    change δ (φ (coord .c)) = _
    rw [hi,D_coord_c,map_mul,map_add,sig]; dsimp [c,u]; ring
  have dd : δ d=d*(v-b*t-2*(c-d)) := by
    change δ (φ (coord .d)) = _
    rw [hi,D_coord_d,map_mul,map_sub,sig]; dsimp [d,v]; ring
  have da : δ a=(H:F)-a^2-2*b*t*c := by
    change δ (φ (coord .a)) = _
    rw [hi,D_coord_a,map_sub,map_sub,map_pow,map_mul,map_mul,map_mul,map_ofNat,φ.commutes,φ.commutes]
    rfl
  have dt : δ t=t*(2*(c+d-a)-b*t) := by
    change δ (φ (coord .t)) = _
    rw [hi,D_coord_t,map_mul,map_sub,map_mul,map_mul,map_sub,map_add,map_ofNat,φ.commutes]
  let xp := pack (p*(c-d)) (p*(u+v)) (p*(u-v)) (p^2*e) (p*a) (p*b*t)
  have xeq (j : Fin 6) : ι (x j) = xp j := by
    rw [natural]
    fin_cases j <;>
      change _ = _ <;>
      simp only [normalParameters,normalExpr,ChartCalc.Expr.ringValue,Function.comp_apply,parameters,
        map_add,map_sub] <;>
      change _ = _ <;>
      simp only [ι,ValuationSubring.subtype_apply,P.value] <;>
      first
        | (change p^(1:ℤ)*c-p^(1:ℤ)*d = p*(c-d); rw [zpow_one]; ring)
        | (change p^(1:ℤ)*u+p^(1:ℤ)*v = p*(u+v); rw [zpow_one]; ring)
        | (change p^(1:ℤ)*u-p^(1:ℤ)*v = p*(u-v); rw [zpow_one]; ring)
        | (change p^(2:ℤ)*e=p^2*e; simp only [zpow_ofNat])
        | (change p*(p^(0:ℤ)*a)=p*a; simp)
        | (change p*((p^(0:ℤ)*t)*(p^(0:ℤ)*φ (algebraMap ℂ ChartRing k.dl)))=p*b*t; simp [b]; ring)
  let s (j : Fin 3) : O :=
    let i : Fin 6 := ⟨j.val,by omega⟩
    ChartWords.scaled (ChartWords.words (tables i)) weights (fun _ => 0) (heights i) 0 P.scale 1 P.letters
  have sf (j : Fin 3) : ι (s j) = (![p^2*δ u,p^2*δ v,p^3*δ e] : Fin 3 → F) j := by
    have he := (cleared_seed P q hν hp (i := ⟨j.val,by omega⟩)).1
    fin_cases j
    · change ι (s 0) = p^2*δ (φ (coord .u))
      rw [hi]
      change _ = p^(2:ℤ)*ChartWords.val (StationaryRows.inputs k φ) (StationaryRows.fieldWords .u) at he
      rw [zpow_ofNat,StationaryRows.field_at] at he
      convert he using 2 <;> try congr 2 <;> first | rfl | apply Subsingleton.elim
    · change ι (s 1) = p^2*δ (φ (coord .v))
      rw [hi]
      change _ = p^(2:ℤ)*ChartWords.val (StationaryRows.inputs k φ) (StationaryRows.fieldWords .v) at he
      rw [zpow_ofNat,StationaryRows.field_at] at he
      convert he using 2 <;> try congr 2 <;> first | rfl | apply Subsingleton.elim
    · change ι (s 2) = p^3*δ (φ (coord .eta))
      rw [hi]
      change _ = p^(3:ℤ)*ChartWords.val (StationaryRows.inputs k φ) (StationaryRows.fieldWords .eta) at he
      rw [zpow_ofNat,StationaryRows.field_at] at he
      convert he using 2 <;> try congr 2 <;> first | rfl | apply Subsingleton.elim
  have sq (j : Fin 3) : q (s j) = fieldSeeds (normalParameters P q) j := by
    have h := (cleared_seed P q hν hp (i := ⟨j.val,by omega⟩)).2
    simp only [factorExpr,show j.val < 3 from j.isLt,ite_true,ChartCalc.Expr.ringValue,map_one,one_mul] at h
    convert h using 2 <;> try congr 2 <;> first | rfl | apply Subsingleton.elim
  have raw := raw_dynamics δ p c d t a u v e b (H:F) pp (δ.map_algebraMap _) dc dd da dt
  constructor
  · intro j
    have idO : ed (x j) = components x s j + (if j=4 then P.scale^2*H else 0) := by
      apply Subtype.ext
      change ι (ed (x j)) = ι (components x s j + (if j=4 then P.scale^2*H else 0))
      rw [map_add,map_components,show ι (ed (x j)) = p*δ (ι (x j)) from hed _,xeq,
        components_congr _ xp _ xeq,show ι ∘ s = _ from funext sf]
      have h := raw j
      by_cases hj : j=4 <;> simpa only [xp,p,ι,ValuationSubring.subtype_apply,hj,ite_true,ite_false,map_mul,map_pow,map_zero] using h
    rw [← naturalQ,hq,idO,map_add,map_components,show q ∘ x = normalParameters P q from funext naturalQ,show q ∘ s = fieldSeeds (normalParameters P q) from funext sq]
    by_cases hj : j=4 <;> simp [hj,hp]
  · exact seed_row_zero P q hν hp hr

end QS.TStar.PositionPole
