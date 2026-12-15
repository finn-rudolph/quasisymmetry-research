module

public import QS.Proofs.AlgFastBranchTransport
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! A landing prime gives the angular differential graph and all
the data needed for the local frame. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

open Pressure

noncomputable section

variable {A K : Type} [CommRing A] [Algebra ℂ A] [IsDomain A] [Field K] [Algebra ℂ K]

structure ImageCurve (φ : A →ₐ[ℂ] K) (x t a b s Y c : A) : Prop where
  x : φ x = 0
  c : φ c = 0
  moves : Transcendental ℂ (φ t)
  y : φ Y ≠ 0
  a : 4*φ a = -φ Y
  s : 16*φ s = (4*φ Y-32)*φ b - φ t*((φ Y)^2+16*φ Y)
  conic : 16*(φ b-2*φ t)^2 = (3*(φ Y)^2+16*φ Y+32)*(φ t)^2-2*(φ Y+4)^2

theorem ImageCurve.of_vanishing (φ : A →ₐ[ℂ] K) (x t a b s y c : A)
    (hx : φ x = 0) (hc : φ c = 0) (ht : ∀ z, φ (t-algebraMap ℂ A z) ≠ 0)
    (hy : φ (y*(1-t^2)) ≠ 0) (ha : φ (4*a+y) = 0)
    (hs : φ (16*s-((4*y-32)*b-t*(y^2+16*y))) = 0)
    (he : φ (16*(b-2*t)^2-((3*y^2+16*y+32)*t^2-2*(y+4)^2)) = 0) :
    ImageCurve φ x t a b s y c := by
  simp only [map_add,map_sub,map_pow,map_mul,map_ofNat,map_one] at ha hs he hy
  refine ⟨hx,hc,?_,left_ne_zero_of_mul hy,add_eq_zero_iff_eq_neg.mp ha,
    sub_eq_zero.mp hs,sub_eq_zero.mp he⟩
  intro h
  obtain ⟨z,hz⟩ := complex_of_algebraic h
  exact ht z (by rw [map_sub,φ.commutes,hz,sub_self])

namespace Coordinates

variable {w : Coordinates A} {D : Derivation ℂ A A} (f : w.Flow D)
  (g : Generic D K) (l : ImageCurve g.σ w.x w.t w.a w.b w.s w.Y w.c)

include f l in
theorem angular (h : Two A) (hc : w.c ≠ 0) : Nonempty (w.Section D K) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  let d : Derivation ℂ K K := (16:K) • g.fieldD
  have he (x : A) : d (g.σ x) = 16 * g.σ (D x) := by
    rw [show d = (16:K) • g.fieldD from rfl,smul_apply,smul_eq_mul,g.deriv]
  have dy : d (g.σ w.Y) = 8*g.σ w.Y*(g.σ w.Y+4) := by
    rw [he,f.dY,map_mul,map_mul,map_ofNat,map_sub,map_sub,map_one,l.x]
    linear_combination -8*g.σ w.Y*l.a
  have ht : d (g.σ w.t) = 16*g.σ w.b*(g.σ w.t^2-1) := by
    rw [he,f.dt,map_mul,map_sub,map_pow,map_one,mul_assoc]
  have hb : d (g.σ w.b) =
      (8*g.σ w.Y-32)*g.σ w.b+16*g.σ w.t*g.σ w.b^2-
      g.σ w.t*(g.σ w.Y^2+16*g.σ w.Y) := by
    rw [he,f.db,rate,map_sub,map_mul,map_sub,map_mul]
    linear_combination l.s - 4*g.σ w.b*l.a
  have hy : g.σ w.Y = -4 ∨ Transcendental ℂ (g.σ w.Y+4) := by
    apply or_iff_not_imp_left.mpr
    intro hn h'
    obtain ⟨z,hz⟩ := complex_of_algebraic h'
    have hh := congrArg d hz.symm
    rw [map_add,dy,show d 4 = 0 from d.map_natCast 4,add_zero,d.map_algebraMap] at hh
    apply hn
    exact add_eq_zero_iff_eq_neg.mp ((mul_eq_zero.mp hh).resolve_left
      (mul_ne_zero (by norm_num) l.y))
  let G : Graph K := ⟨g.degree h hc l.c l.moves,d,g.σ w.Y,g.σ w.t,g.σ w.b,
    l.moves,hy,l.conic,dy,ht,hb⟩
  exact ⟨⟨G,g.σ,g.stable,l.x,l.c,rfl,rfl,rfl,l.a,l.s⟩⟩

end Coordinates

namespace Signed.Landing

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
  {u : Signed (polar h)} {P : Ideal u.horizon} {δ : Derivation ℂ u.horizon u.horizon}

theorem arrive (g : u.Landing δ P)
    (hd : ∀ a, (δ a).val = (polar h).D a.val) (hs : OnSurface (polar h)) :
    HasFrame d s := by
  obtain ⟨hD,hf⟩ := u.invariant h
  let D := chartD (polar h) u.ring hD
  obtain ⟨K,hK,hA,v,hv⟩ := g.extend D (fun a => Subtype.ext (hd a).symm)
  have he := ImageCurve.of_vanishing (A := u.horizon) (v.σ.comp u.inc) u.x₀ u.t₀ u.a₀ u.b₀ u.s₀ u.y₀ u.c₀
    ((hv _).mpr g.x) ((hv _).mpr g.c) (fun z => (hv _).not.mpr (g.moves z))
    ((hv _).not.mpr g.unit) ((hv _).mpr g.a) ((hv _).mpr g.s) ((hv _).mpr g.conic)
  have hc : u.coords.c ≠ 0 := fun h₀ => inv_ne_zero u.hp (congrArg Subtype.val h₀)
  have hc' : ImageCurve v.σ u.coords.x u.coords.t u.coords.a u.coords.b
      u.coords.s u.coords.Y u.coords.c :=
    ⟨he.x,he.c,he.moves,he.y,he.a,he.s,he.conic⟩
  obtain ⟨curve⟩ := Coordinates.angular hf v hc' (hs.two u) hc
  exact Coordinates.construct (u.chartLift hD) hf (hs.two u) curve

end Signed.Landing

end

end QS.ParticularAlg.Fast.Branch
