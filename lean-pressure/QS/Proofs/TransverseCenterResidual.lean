module

public import QS.Proofs.TransverseCenterBand
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The second residual on the p chart. After the signed lift
the undifferentiated polynomial vanishes for V, including its resonant
coefficient. The common star argument only uses its Euler equation. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle

open QS.ParticularAlg QS.ParticularAlg.Fast.Branch.Signed
open StarSeries

noncomputable section

namespace Signed

variable [CharZero LField] {z : Jet LField}

variable (u : Signed z)

variable {K : Type} [Field K] [Algebra ℂ K] {χ : u.R →ₐ[ℂ] ℂ}
  {h : Path z}
  (p : Chart.Trace u.chart (u.D h) χ K)

def source {K : Type} [Field K] [Algebra ℂ K] (i : Input K) (j : ℂ) (v : ℕ → ℂ) :=
  NRow.formula 0 0 i.y i.x i.t (algebraMap ℂ _ j) (algebraMap ℂ _ (2:ℂ)⁻¹)
    (fun n => algebraMap ℂ _ (v n))
    (NRow.jet NRow.euler i.L (i.a-i.b)) (NRow.jet NRow.euler i.L (i.a+i.b))

/-- Shared specialization of the normalized N expression, X276.
The computational input is NRow.formula at c=ℓ=0, with its remaining
jets obtained by the six field equations. -/
theorem residual_identity {K : Type} [Field K] [Algebra ℂ K]
    (i : Input K) (v : ℕ → ℂ) (j : ℂ) (hj : j^2 = -1)
    (hn : v 2*v 3 = 1) (hd : i.d = algebraMap ℂ K (profileD v))
    (hh : i.h = algebraMap ℂ K (profileH v)) (hf : i.Flow) :
    ∃ c : K, c ≠ 0 ∧ source i j v = PowerSeries.C c * i.residual := sorry

variable {u}

def shared := p.starInput (z.c.e:ℂ) (z.c.higher 2 2:ℂ)

theorem shared_flow : (shared p).Flow := (section_rows p).star_flow

theorem source_zero : source (shared p) u.j (choices z) = 0 := by
  have t := p.boundary (u.seventh h.unit h.N (u.kscale h) (u.plus h) (u.minus h)
    (fun n _ => u.plus_jet h n) (fun n _ => u.minus_jet h n))
  rw [NRow.map_formula,map_zero,p.φ.commutes,p.φ.commutes] at t
  have sub : p.φ (u.chart.a-u.chart.b) = p.φ u.chart.a-p.φ u.chart.b := map_sub p.φ _ _
  simp only [plus,minus,p.φ.commutes,p.jet_image,sub,map_add] at t
  exact t

theorem residual_zero : (shared p).residual = 0 := by
  obtain ⟨v,hv,r⟩ := residual_identity (shared p) (choices z) u.j u.sq (by simp [choices])
    (by rw [profile_d]; rfl) (by rw [profile_h]; rfl) (shared_flow p)
  rw [source_zero p] at r
  exact (mul_eq_zero.mp r.symm).resolve_left (by simpa using hv)

theorem residual_law :
    NRow.euler (shared p).residual =
      (5*(shared p).b*(shared p).t-7*(shared p).a)*(shared p).residual := by
  rw [residual_zero p,mul_zero]
  apply PowerSeries.ext
  intro i
  rw [NRow.euler,PowerSeries.coeff_mk,map_zero,mul_zero]

end Signed
end
end QS.RankTransverse.V.Fast.Angle
