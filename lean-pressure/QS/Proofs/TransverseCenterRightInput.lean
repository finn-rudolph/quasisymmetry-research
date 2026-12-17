module

public import QS.Proofs.TransverseCenterProducts
public import QS.Proofs.TransverseCenterOdd

/-! The finite input at the right site. Keep the pressure equation
differentiated at order ten, while the actual second residual
vanishes through order twelve. Only six even slots are needed. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle

open QS.ParticularAlg.Fast.Branch.Signed
open StarSeries NRow PowerSeries

noncomputable section

namespace Right

variable {K : Type} [Field K]

def Through (a b : PowerSeries K) : Prop :=
  ∀ n : ℕ, n ≤ 6 → coeff (2*n) a = coeff (2*n) b

theorem through {a b : PowerSeries K} (e : a = b) : Through a b :=
  fun _ _ => congrArg _ e

structure Tests (i : Input K) : Prop where
  center : coeff 0 i.x = 0 ∧ coeff 0 i.t = 1 ∧ coeff 0 i.a = 1 ∧
    coeff 0 i.b = 3 ∧ coeff 0 i.s = -6 ∧ coeff 0 i.y = -4
  odd : ∀ n : ℕ, n < 12 → Odd n →
    coeff n i.x = 0 ∧ coeff n i.t = 0 ∧ coeff n i.a = 0 ∧
    coeff n i.b = 0 ∧ coeff n i.s = 0 ∧ coeff n i.y = 0
  dx : Through (euler i.x) ((i.x-i.L)*i.x)
  dt : Through (euler i.t) (i.b*(i.t^2-1))
  da : Through (8*euler i.a + qForm i.x i.t i.a i.b i.y (C i.d)) 0
  db : Through (euler i.b) (i.s-i.L*i.b)
  ds : Through (24*euler i.s + sForm i.x i.t i.a i.b i.s i.y (C i.d) (euler i.a)) 0
  dy : Through (euler i.y) (2*(1-i.x-i.a)*i.y)
  m : Through (euler i.M) ((4-i.x-2*i.a-4*i.L)*i.M)
  n : Through i.residual 0

def Y (i : Input K) := coeff 2 i.y / coeff 2 i.x
def V (i : Input K) := coeff 6 i.t / coeff 2 i.x^3

end Right

namespace Signed

variable [CharZero LField] {z : Jet LField} {u : Signed z} {h : Path z}
  {K : Type} [Field K] [Algebra ℂ K] {χ : u.R →ₐ[ℂ] ℂ}
  (p : Chart.Trace u.chart (u.D h) χ K)

theorem right_tests (g : u.chart.Side χ 3) : Right.Tests (shared p) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  obtain ⟨x,t,a,b,s,y⟩ := shared_flow p
  refine ⟨?_,?_,Right.through x,Right.through t,Right.through a,Right.through b,
    Right.through s,Right.through y,Right.through (shared_laws p).m,
    Right.through (residual_zero p)⟩
  · simp only [shared,Chart.Trace.starInput,p.value,g.x,g.t,g.a,g.b,g.s,g.y,
      map_zero,map_one,map_ofNat,map_sub,map_mul,map_neg]
    norm_num
  intro n _ hn
  have v := p.right_odd g (u.rules h) n hn
  exact ⟨v _,v _,v _,v _,v _,v _⟩

end Signed
end
end QS.RankTransverse.V.Fast.Angle
