module

public import QS.Proofs.AlgFastBranchMeasure
public import QS.Proofs.AlgFastBranchModes
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The inputs and outputs of the local series tests. All series
use the Euler parameter with rate one, including at points with only
even powers. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} {u : Signed w}

structure Path (h : u.Regular) (χ : u.horizon →ₐ[ℂ] ℂ) (N : Germ)
    (K : Type) [Field K] [Algebra ℂ K] where
  φ : u.horizon →ₐ[ℂ] PowerSeries K
  deriv : ∀ z n, PowerSeries.coeff n (φ (h.δ z)) = (n:K) * PowerSeries.coeff n (φ z)
  center : ∀ z, χ z = 0 → PowerSeries.coeff 0 (φ z) = 0
  moves : ∃ z n, 0 < n ∧ PowerSeries.coeff n (φ z) ≠ 0
  curve : Section h.δ (RingHom.ker φ)
  test : Equation h (RingHom.ker φ) N

variable {h : u.Regular} {χ : u.horizon →ₐ[ℂ] ℂ} {N : Germ}
  {K : Type} [Field K] [Algebra ℂ K]

theorem Equilibrium.path (e : Equilibrium h χ) (hs : OnSurface w)
    (m : ∀ r (v : TestVector e hs r), Entries v) (hv : PoleBound N)
    (hl : ∃ n F, u.Lifted N n F) :
    ∃ (K : Type) (_ : Field K) (_ : Algebra ℂ K), Nonempty (Path h χ N K) := by
  obtain ⟨n,F,hF⟩ := hl
  obtain ⟨K,hK,hA,⟨g⟩⟩ := e.arc hs (e.integral hs m)
  have hc := e.sectionOf hs g
  exact ⟨K,hK,hA,⟨⟨g.φ,g.deriv,g.center,g.moves,hc,hc.equation hv hF⟩⟩⟩

structure AngularRows (u : Signed w) (P : Ideal u.horizon) : Prop where
  x : u.x₀ ∈ P
  a : 4*u.a₀+u.y₀ ∈ P
  s : 16*u.s₀-((4*u.y₀-32)*u.b₀-u.t₀*(u.y₀^2+16*u.y₀)) ∈ P
  conic : 16*(u.b₀-2*u.t₀)^2 -
    ((3*u.y₀^2+16*u.y₀+32)*u.t₀^2-2*(u.y₀+4)^2) ∈ P

namespace Path

theorem pos (n : ℕ) (hn : n ≠ 0) : (n : PowerSeries K) ≠ 0 := by
  rw [← map_natCast (algebraMap ℂ (PowerSeries K))]
  exact (map_ne_zero_iff _ (algebraMap ℂ (PowerSeries K)).injective).mpr (Nat.cast_ne_zero.mpr hn)

variable (p : Path h χ N K)

def P := RingHom.ker p.φ
def coeff (n : ℕ) (a : u.horizon) := PowerSeries.coeff n (p.φ a)

theorem kernel (a : u.horizon) : a ∈ p.P ↔ p.φ a = 0 := RingHom.mem_ker

theorem moving {a : u.horizon} {n : ℕ} (hn : 0 < n) (ha : p.coeff n a ≠ 0) (z : ℂ) :
    a - algebraMap ℂ _ z ∉ p.P := by
  intro he
  rw [p.kernel,sub_image,sub_eq_zero,p.φ.commutes] at he
  apply ha
  rw [coeff,he,PowerSeries.algebraMap_apply,PowerSeries.coeff_C,if_neg hn.ne']

theorem nonzero {a : u.horizon} {n : ℕ} (ha : p.coeff n a ≠ 0) : a ∉ p.P := by
  intro he
  apply ha
  rw [coeff,(p.kernel _).mp he,map_zero]

theorem shifted {a : u.horizon} {n : ℕ} (hn : 0 < n) (ha : p.coeff n a ≠ 0) (z : ℂ) :
    a + 4 - algebraMap ℂ _ z ∉ p.P := by
  intro he
  apply p.moving hn ha (z-4)
  rw [p.kernel,sub_image,p.φ.commutes,map_sub,map_ofNat]
  rw [p.kernel,sub_image,p.φ.commutes,map_add,map_ofNat] at he
  linear_combination he

theorem landing (g : AngularRows u p.P) (hy : u.y₀ ∉ p.P) {n : ℕ}
    (hn : 0 < n) (ht : p.coeff n u.t₀ ≠ 0) : u.Landing h.δ p.P := by
  have hp := p.curve.prime
  refine ⟨hp,p.curve.stable,g.x,p.curve.c,p.moving hn ht,?_,g.a,g.s,g.conic⟩
  intro he
  have hf := (hp.mem_or_mem he).resolve_left hy
  have hm : (u.t₀-1)*(u.t₀- -1) ∈ p.P := by
    rw [show (u.t₀-1)*(u.t₀- -1) = -(1-u.t₀^2) by ring]
    rw [p.kernel,neg_image,(p.kernel _).mp hf,neg_zero]
  rcases hp.mem_or_mem hm with ha|ha
  · exact p.moving hn ht 1 (by rwa [map_one])
  apply p.moving hn ht (-1)
  rw [p.kernel,sub_image,p.φ.commutes,map_neg,map_one]
  rw [p.kernel,sub_image,neg_image,map_one] at ha
  exact ha

theorem circle (g : AngularRows u p.P) (hy : u.y₀ ∈ p.P) (hs : p.coeff 2 u.s₀ ≠ 0) :
    u.Circle p.P := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have ha := (p.kernel _).mp g.a
  have he := (p.kernel _).mp g.s
  have hc := (p.kernel _).mp g.conic
  have hy' := (p.kernel _).mp hy
  simp only [map_add,sub_image,map_mul,map_ofNat,map_pow,hy'] at ha he hc
  have hz : p.φ (u.s₀+2*u.b₀) = 0 := by
    rw [map_add,map_mul,map_ofNat]
    apply mul_left_cancel₀ (pos (K := K) 16 (by decide))
    push_cast
    linear_combination he
  refine ⟨g.x,?_,hy,hz,?_,?_⟩
  · rw [p.kernel]
    apply mul_left_cancel₀ (pos (K := K) 4 (by decide))
    push_cast
    linear_combination ha
  · rw [p.kernel,sub_image,map_mul,map_ofNat,map_pow,sub_image,sub_image,map_pow]
    rw [map_ofNat]
    apply mul_left_cancel₀ (pos (K := K) 16 (by decide))
    push_cast
    linear_combination hc
  intro z hb
  apply p.moving (by decide : 0 < 2) hs (-2*z)
  rw [p.kernel,sub_image,p.φ.commutes,map_mul,map_neg,map_ofNat]
  rw [p.kernel,sub_image,p.φ.commutes] at hb
  rw [map_add,map_mul,map_ofNat] at hz
  linear_combination hz - 2*hb

end Path

end

end QS.ParticularAlg.Fast.Branch.Signed
