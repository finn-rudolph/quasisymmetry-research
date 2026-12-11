module

public import QS.Proofs.BoundedQuotientJets
import Mathlib.Tactic.LinearCombination

/-! The first transverse rows after eliminating the second, third and fourth
derivatives of Y by the trace. -/

public section
namespace QS.TStar.Bounded

variable {R : Type} [CommRing R] {k : Constants ℂ}

private theorem transverse_algebra (a : Jet R) (c : Stage) (hc : c = .curved ∨ c = .parabolic)
    (hf : c.Fits k) (dc : ∀ u, a.D (a.const u) = 0) (dx : a.D a.x = a.const k.hF-a.x^2)
    (hy : a.D (a.D a.y) = a.x*(a.D a.y+2*a.beta k*a.const k.omG))
    (he : (if c = .curved then Face.curvedEven else Face.parabolicEven).value (a.letters k) = 0)
    (ho : (if c = .curved then Face.curvedOdd else Face.parabolicOdd).value (a.letters k) = 0) :
    a.x^2*a.y^2 = 0 ∧
    8*a.x*a.y*(a.x*a.y^2-a.y*a.D a.y+a.s-a.y*a.beta k*a.const k.omG)+2*a.beta k*a.const k.hF = 0 := by
  have db : a.D (a.beta k) = 0 := dc _
  have h3 : a.D (a.D (a.D a.y)) = a.const k.hF*(a.D a.y+2*a.beta k*a.const k.omG) := by
    calc
      _ = a.D (a.x*(a.D a.y+2*a.beta k*a.const k.omG)) := congrArg a.D hy
      _ = _ := by
        simp only [a.D.leibniz,map_add,smul_eq_mul,dx,hy,db,dc,State.dnum,zero_mul,mul_zero,add_zero]
        ring
  have h4 : a.D (a.D (a.D (a.D a.y))) = a.const k.hF*(a.x*(a.D a.y+2*a.beta k*a.const k.omG)) := by
    calc
      _ = a.D (a.const k.hF*(a.D a.y+2*a.beta k*a.const k.omG)) := congrArg a.D h3
      _ = _ := by simp only [a.D.leibniz,map_add,smul_eq_mul,hy,db,dc,State.dnum,zero_mul,mul_zero,add_zero]
  rcases hc with rfl | rfl
  · have hg : k.omG = 0 := hf.2 rfl
    norm_num [Face.value,Data.curvedEvenValue,Data.curvedOddValue,Jet.letters,Function.iterate_succ_apply'] at he ho
    simp only [h4] at ho
    simp only [h3] at he ho
    simp only [hy,hg,map_zero,mul_zero,add_zero,State.beta,map_neg] at he ho ⊢
    constructor
    · apply a.cancel 64 (by decide); linear_combination -he
    · apply a.cancel 8 (by decide); linear_combination ho
  · have hh : k.hF = 0 := hf.1 rfl
    norm_num [Face.value,Data.parabolicEvenValue,Data.parabolicOddValue,Jet.letters,Function.iterate_succ_apply'] at he ho
    simp only [h4] at ho
    simp only [h3] at he ho
    simp only [hy,hh,map_zero,zero_mul,mul_zero,add_zero,State.beta,map_neg] at he ho ⊢
    constructor
    · apply a.cancel 64 (by decide); linear_combination -he
    · apply a.cancel 8 (by decide); linear_combination ho

variable {F : Type} [Field F] [Algebra ℂ F] {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

theorem transverse (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (hk : Profile k) (hs : ν p.t ≤ ν (p.c+p.d))
    (hP : ν p.t ≤ ν (δ (δ (p.c-p.d))-p.x*(δ (p.c-p.d)+2*p.beta*algebraMap ℂ F k.omG))) :
    0 < ν (p.x^2*(p.c-p.d)^2) ∧
    0 < ν (8*p.x*(p.c-p.d)*(p.x*(p.c-p.d)^2-(p.c-p.d)*δ (p.c-p.d)+(p.c+p.d)/p.t-
      (p.c-p.d)*p.beta*algebraMap ℂ F k.omG)+2*p.beta*algebraMap ℂ F k.hF) := by
  obtain ⟨c,hcase,hfit⟩ : ∃ c : Stage, (c = .curved ∨ c = .parabolic) ∧ c.Fits k := by
    rcases mul_eq_zero.mp hk.2.2.1 with hh | hg
    · exact ⟨.parabolic,Or.inr rfl,fun _ => hh,fun e => by cases e⟩
    · exact ⟨.curved,Or.inl rfl,(fun e => by cases e),fun _ => hg⟩
  have hi : c.i = 1 := by rcases hcase with rfl|rfl <;> rfl
  have hj : c.j = 0 := by rcases hcase with rfl|rfl <;> rfl
  let m := initialModel p hc hd c hi hj hk hfit hs
  let q := cutMap ν (ν p.t)
  obtain ⟨D,hD⟩ := cut_derivation p.place p.regular (ν p.t)
  let a := m.view q D
  have ht : a.t = 0 := (cut_zero_iff ..).mpr le_rfl
  have dx : D a.x = a.const k.hF-a.x^2 := by
    have h := m.view_dx q D hD
    change D a.x = _ + 2*a.beta k*a.t^(1+c.j)*a.y-(a.beta k)^2*a.t^2 at h
    simpa only [hj,add_zero,pow_one,ht,mul_zero,zero_mul,add_zero,zero_pow (by decide : 2 ≠ 0),sub_zero] using h
  have hy : D (D a.y) = a.x*(D a.y+2*a.beta k*a.const k.omG) := by
    let y := yO p hc hd
    let v := DV p (DV p y)-xO p hc hd*(DV p y+2*C p (-(k.dl/2))*C p k.omG)
    have hz : q v = 0 := (cut_zero_iff ..).mpr (by exact hP)
    simp only [v,map_sub,map_add,map_mul,map_ofNat] at hz
    change D (D (q y)) = _
    rw [hD,hD]
    change _ = q (xO p hc hd)*(D (q y)+_)
    rw [hD]
    exact sub_eq_zero.mp hz
  have he : (if c = .curved then Face.curvedEven else Face.parabolicEven).value (a.letters k) = 0 := by
    rcases hcase with rfl|rfl
    · exact Face.project_t .curvedEven (by simp [Face.small]) rfl m D hD
    · exact Face.project_t .parabolicEven (by simp [Face.small]) rfl m D hD
  have ho : (if c = .curved then Face.curvedOdd else Face.parabolicOdd).value (a.letters k) = 0 := by
    rcases hcase with rfl|rfl
    · exact Face.project_t .curvedOdd (by simp [Face.small]) rfl m D hD
    · exact Face.project_t .parabolicOdd (by simp [Face.small]) rfl m D hD
  obtain ⟨h1,h2⟩ := transverse_algebra a c hcase hfit (m.view_const _ _ hD) dx hy he ho
  let x := xO p hc hd
  let y := yO p hc hd
  let b := C p (-(k.dl/2))
  have H1 : q (x^2*y^2) = 0 := by rw [map_mul,map_pow,map_pow]; exact h1
  have H2 : q (8*x*y*(x*y^2-y*DV p y+m.s-y*b*C p k.omG)+2*b*C p k.hF) = 0 := by
    simp only [map_add,map_sub,map_mul,map_pow,map_ofNat]
    change 8*q x*q y*(q x*q y^2-q y*q (DV p y)+q m.s-q y*q b*q (C p k.omG))+2*q b*q (C p k.hF) = 0
    rw [← hD]
    exact h2
  constructor
  · exact p.positive.trans_le ((cut_zero_iff ..).mp H1)
  · have H := p.positive.trans_le ((cut_zero_iff ..).mp H2)
    have sm : (m.s : F) = (p.c+p.d)/p.t := by change _ / p.t^1 = _; rw [pow_one]; rfl
    change 0 < ν (8*p.x*(p.c-p.d)*(p.x*(p.c-p.d)^2-(p.c-p.d)*δ (p.c-p.d)+(m.s:F)-
      (p.c-p.d)*p.beta*algebraMap ℂ F k.omG)+2*p.beta*algebraMap ℂ F k.hF) at H
    rwa [sm] at H

end QS.TStar.Bounded
