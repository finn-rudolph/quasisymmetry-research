module

public import QS.Lib.ConstantCurvatureWeights
import QS.Proofs.TConstCurvOfLeaves
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import QS.Proofs.TStarPrimes
import QS.Lib.PositionField
import QS.Lib.CertChart
import Mathlib.Tactic.LinearCombination

/-! The two tangencies to a constant-curvature slice and rows zero and two,
homogeneous in the two auxiliary scale factors. -/

@[expose] public section
namespace QS.TStar.FixedCurvature

variable {R : Type*} [CommRing R]

def sig (h : R) (y : Fin 24 → R) := h*y 10*y 0 + 2*(y 1-y 2)
def fa (h g : R) (y : Fin 24 → R) := g*(h^2*y 11 - y 3^2 - 2*h*y 10*y 0*y 1)
def fc (h g : R) (y : Fin 24 → R) := y 1*(y 4 + g*sig h y)
def fd (h g : R) (y : Fin 24 → R) := y 2*(y 5 - g*sig h y)

def tangency (h g : R) (y : Fin 24 → R) := fa h g y - fc h g y - fd h g y

def acceleration (C : ℚ →+* R) (h g : R) (y : Fin 24 → R) :=
  -2*g*y 3*fa h g y - 2*h*g*y 10*y 0*fc h g y
  - fc h g y*(y 4+g*sig h y) - fd h g y*(y 5-g*sig h y)
  - y 1*scaled C Data.D_u 2 2 h g y - y 2*scaled C Data.D_v 2 2 h g y
  - 2*(y 1-y 2)*g*(fc h g y - fd h g y)

structure Equations (C : ℚ →+* R) (h g : R) (y : Fin 24 → R) : Prop where
  first : tangency h g y = 0
  second : acceleration C h g y = 0
  xi : scaled C Data.R0_Xi 6 4 h g y = 0
  w21 : scaled C Data.R2_W21 7 5 h g y = 0

theorem map_equations_iff {S : Type*} [CommRing S] (f : R →+* S) (C : ℚ →+* R)
    (h g : R) (y : Fin 24 → R) :
    Equations (f.comp C) (f h) (f g) (f ∘ y) ↔
    f (tangency h g y) = 0 ∧ f (acceleration C h g y) = 0 ∧
      f (scaled C Data.R0_Xi 6 4 h g y) = 0 ∧ f (scaled C Data.R2_W21 7 5 h g y) = 0 := by
  simp only [tangency, acceleration, fa, fc, fd, sig, map_add, map_sub, map_pow, map_mul,
    map_ofNat, map_neg, map_scaled, Function.comp_apply]
  exact ⟨fun a => ⟨a.1,a.2,a.3,a.4⟩, fun ⟨a,b,c,d⟩ => ⟨a,b,c,d⟩⟩

theorem Equations.map {S : Type*} [CommRing S] {C : ℚ →+* R} {h g : R} {y : Fin 24 → R}
    (e : Equations C h g y) (f : R →+* S) : Equations (f.comp C) (f h) (f g) (f ∘ y) :=
  (map_equations_iff ..).mpr (by rw [e.1,e.2,e.3,e.4,map_zero]; exact ⟨rfl,rfl,rfl,rfl⟩)

theorem Equations.of_map {S : Type*} [CommRing S] {C : ℚ →+* R} {h g : R} {y : Fin 24 → R}
    (f : R →+* S) (hf : Function.Injective f) (e : Equations (f.comp C) (f h) (f g) (f ∘ y)) :
    Equations C h g y := by
  obtain ⟨a,b,c,d⟩ := (map_equations_iff ..).mp e
  exact ⟨hf (a.trans f.map_zero.symm),hf (b.trans f.map_zero.symm),
    hf (c.trans f.map_zero.symm),hf (d.trans f.map_zero.symm)⟩

theorem scaled_one {F : Type*} [Field F] [Algebra ℚ F] (T : TermTable) (n m : ℤ)
    (y : Fin 24 → F) : scaled (algebraMap ℚ F) T n m 1 1 y = T.eval y := by
  simp [scaled, TermTable.eval, TermTable.numerator, List.map_flatten, List.sum_flatten,
    Function.comp_def, List.map_map]

theorem rescale_equations {F : Type*} [Field F] [Algebra ℚ F] {y v : Fin 24 → F} {h g : F}
    (e : Equations (algebraMap ℚ F) 1 1 v) (hh : h ≠ 0) (hg : g ≠ 0)
    (hy : ∀ i, y i = v i * h ^ horizontal i * g ^ velocity i) :
    Equations (algebraMap ℚ F) h g y := by
  obtain ⟨ef,es,ex,ew⟩ := e
  rw [scaled_one] at ex ew
  have ha : fa h g y = h^2*g*fa 1 1 v := by
    simp only [fa, hy]
    norm_num [horizontal,velocity]
    ring
  have hs : sig h y = h * sig 1 v := by
    simp only [sig, hy]
    norm_num [horizontal,velocity]
    ring
  have hc : fc h g y = h^2*g*fc 1 1 v := by
    simp only [fc, hs, hy]
    norm_num [horizontal,velocity]
    ring
  have hd : fd h g y = h^2*g*fd 1 1 v := by
    simp only [fd, hs, hy]
    norm_num [horizontal,velocity]
    ring
  constructor
  · unfold tangency at *
    rw [ha,hc,hd]
    linear_combination h^2*g*ef
  · unfold acceleration at *
    rw [scaled_one, scaled_one] at es
    rw [ha,hc,hd,hs,scaled_eq bounded_du hh hg hy,scaled_eq bounded_dv hh hg hy]
    simp only [hy]
    norm_num [horizontal,velocity] at es ⊢
    linear_combination h^3*g^2*es
  · rw [scaled_eq bounded_xi hh hg hy,ex,zero_mul,zero_mul]
  · rw [scaled_eq bounded_w21 hh hg hy,ew,zero_mul,zero_mul]

end QS.TStar.FixedCurvature
