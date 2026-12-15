module

public import QS.Proofs.AlgFastBranchHorizon
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The logarithmic rates at the five types of equilibria, and
the application of the saddle theorem to the signed surface. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} {u : Signed w} {χ : u.horizon →ₐ[ℂ] ℂ}

namespace Site

theorem x (e : u.Site χ) : χ u.x₀ = 0 := by
  rcases e with e|e|e|e|e <;> exact e.x

theorem c (e : u.Site χ) : χ u.c₀ = 0 := by
  rcases e with e|e|e|e|e <;> exact e.c

theorem angular (e : u.Site χ) :
    χ u.b₀*(χ u.t₀^2-1) = 0 ∧ χ u.s₀-(χ u.a₀-χ u.b₀*χ u.t₀)*χ u.b₀ = 0 ∧
    2*(1-χ u.x₀-χ u.a₀)*χ u.y₀ = 0 := by
  rcases e with e|e|e|e|e <;> rw [e.x,e.t,e.a,e.b,e.s,e.y] <;> norm_num

theorem rise (e : u.Site χ) :
    χ u.a₀ = 0 ∨ ∃ γ : ℂ, 0 < γ.re ∧ χ u.b₀ = γ ∧ χ u.t₀ = 1 := by
  rcases e with e|e|e|e|e
  · exact .inl e.a
  · exact .inl e.a
  · exact .inr ⟨1,by norm_num,e.b,e.t⟩
  · exact .inr ⟨2,by norm_num,e.b,e.t⟩
  exact .inr ⟨3,by norm_num,e.b,e.t⟩

end Site

structure Equilibrium (h : u.Regular) (χ : u.horizon →ₐ[ℂ] ℂ) : Prop where
  site : u.Site χ
  a : χ (h.δ u.a₀) = 0
  s : χ (h.δ u.s₀) = 0

namespace Equilibrium

variable {h : u.Regular} (e : Equilibrium h χ)

include e in
theorem zero : ∀ z : u.horizon, χ (h.δ z) = 0 := by
  refine u.induct₀ (fun z => χ (h.δ z) = 0) ?_ ?_ ?_ ?_ ?_ e.a ?_ e.s ?_ ?_ ?_
  · intro x y hx hy; rw [map_add,map_add,hx,hy,add_zero]
  · intro x y hx hy
    rw [h.δ.leibniz,smul_eq_mul,smul_eq_mul,map_add,map_mul,map_mul,hx,hy,mul_zero,mul_zero,add_zero]
  · intro c; rw [h.δ.map_algebraMap,map_zero]
  · simp only [h.dx,xRate,sub_image,map_add,map_mul,map_pow,e.site.x,e.site.c]
    ring
  · rw [h.dt,map_mul,sub_image,map_pow,map_one]
    exact e.site.angular.1
  · rw [h.db,rate₀,sub_image,map_mul,sub_image,map_mul]
    exact e.site.angular.2.1
  · rw [h.dy,map_mul,map_mul,sub_image,sub_image,map_one,map_ofNat]
    exact e.site.angular.2.2
  · rw [h.dc,map_mul,e.site.c,mul_zero]
  · have hl : χ u.ℓ = 0 := by rcases e.site with g|g|g|g|g <;> exact g.ell
    rw [h.dl,map_mul,hl,mul_zero]

def fixed (e : Equilibrium h χ) (hs : OnSurface w) : Fixed u.horizon where
  m := RingHom.ker χ
  D := h.δ
  stable := fun z _ => e.zero z
  residue := fun z => ⟨χ z,by rw [RingHom.mem_ker,sub_image,χ.commutes]; exact sub_self _⟩
  finite := by
    let _ := u.finite
    have hr (z : u.horizon) : ∃ c : ℂ, z - algebraMap ℂ _ c ∈ RingHom.ker χ :=
      ⟨χ z,by rw [RingHom.mem_ker,sub_image,χ.commutes]; exact sub_self _⟩
    obtain ⟨C,hC⟩ := (u.two hs).bound _ hr
    exact fun n => (hC n).1

variable (hs : OnSurface w)

def fall : (e.fixed hs).Falling u.ℓ where
  nonzero := fun he => (ell_trans w).ne_zero (congrArg Subtype.val he)
  g := 2*(u.x₀-1)
  a := -2
  neg := by norm_num
  diff := h.dl
  value := by
    change χ (_ - _) = 0
    rw [sub_image,map_mul,sub_image,map_ofNat,map_one,e.site.x,χ.commutes]
    change 2*((0:ℂ)-1)- -2 = 0
    ring

theorem rise : Nonempty (e.fixed hs).Rising := by
  have hp : (e.fixed hs).m ≠ ⊤ := (RingHom.ker_isPrime χ).ne_top
  rcases e.site.rise with ha|⟨γ,hγ,hb,ht⟩
  · have hy : u.y₀ ≠ 0 :=
      fun he => div_ne_zero (pow_ne_zero 2 w.hk.ne_zero) w.hg (congrArg Subtype.val he)
    refine ⟨⟨hp,u.y₀,hy,2*(1-u.x₀-u.a₀),2,by norm_num,h.dy,?_⟩⟩
    change χ (_ - _) = 0
    rw [sub_image,map_mul,map_ofNat,sub_image,sub_image,map_one,e.site.x,ha,χ.commutes]
    change 2*((1:ℂ)-0-0)-2 = 0
    ring
  have hn : u.t₀-1 ≠ 0 := by
    intro he
    have he₀ : u.t₀ = 1 := by linear_combination he
    have he' : u.t = 1 := congrArg Subtype.val he₀
    have hf := u.norm
    rw [he',one_pow,sub_self,mul_zero,mul_zero] at hf
    exact zero_ne_one hf
  refine ⟨⟨hp,u.t₀-1,hn,u.b₀*(u.t₀+1),2*γ,?_,?_,?_⟩⟩
  · simpa using hγ
  · change h.δ (u.t₀-1) = _
    rw [sub_diff,h.δ.map_one_eq_zero,h.dt]
    ring
  change χ (_ - _) = 0
  rw [sub_image,map_mul,map_add,map_one,hb,ht,χ.commutes]
  change γ*(1+1)-2*γ = 0
  ring

theorem arc (hr : (e.fixed hs).IntegralRates) :
    ∃ (K : Type) (_ : Field K) (_ : Algebra ℂ K), Nonempty (Fixed.Arc (e.fixed hs) K) := by
  let _ := u.finite
  let _ := Algebra.FiniteType.isNoetherianRing ℂ u.horizon
  obtain ⟨r⟩ := e.rise hs
  exact Fixed.saddle ((u.two hs).surface _) hr r (e.fall hs)

theorem sectionOf {K : Type} [Field K] [Algebra ℂ K] (g : Fixed.Arc (e.fixed hs) K) :
    Section h.δ (RingHom.ker g.φ) := by
  have hl := g.vanish (e.fall hs)
  refine ⟨RingHom.ker_isPrime _,?_,?_,hl⟩
  · intro a ha
    change g.φ a = 0 at ha
    change g.φ ((e.fixed hs).D a) = 0
    apply PowerSeries.ext
    intro n
    rw [g.deriv,ha,map_zero,mul_zero]
  change g.φ u.c₀ = 0
  apply eq_zero_of_pow_eq_zero (n := 2)
  rw [← map_pow,u.norm₀,map_mul,hl,zero_mul]

end Equilibrium

end

end QS.ParticularAlg.Fast.Branch.Signed
