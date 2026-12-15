module

public import QS.Proofs.AlgFastBranchEigen
import Mathlib.Tactic.Ring

/-! Only a restricted list of matrix entries is needed. At each
site remove the x,c,ℓ components and also the t component when
t=1, as proved for a forbidden test vector. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed

noncomputable section

variable {w : Polar} {u : Signed w} {χ : u.horizon →ₐ[ℂ] ℂ}
  {h : u.Regular} {hs : OnSurface w} {e : Equilibrium h χ} {r : ℂ}

structure Entries (v : TestVector e hs r) : Prop where
  star : u.Star χ →
    r*v.L u.a₀ = 4*v.L u.a₀+v.L u.y₀/2 ∧
    r*v.L u.s₀ = 4*v.L u.a₀+2*v.L u.s₀+v.L u.y₀
  rim : u.Rim χ →
    r*v.L u.a₀ = 2*v.L u.a₀ ∧
    r*v.L u.s₀ = -2*v.L u.s₀-2*χ u.t₀*v.L u.y₀
  left : u.Side χ 1 →
    r*v.L u.a₀ = -2*v.L u.a₀ ∧
    r*v.L u.s₀ = -5*v.L u.a₀-9*v.L u.b₀-5*v.L u.s₀-2*v.L u.y₀
  middle : u.Side χ 2 →
    r*v.L u.a₀ = -v.L u.a₀+v.L u.y₀/4 ∧
    r*v.L u.s₀ = -3*v.L u.a₀-7*v.L u.b₀-3*v.L u.s₀-5*v.L u.y₀/4 ∧
    (v.L u.a₀ = 0 → v.L u.y₀ = 0 → 44*v.L u.b₀+24*v.L u.s₀ = 0)
  right : u.Side χ 3 →
    r*v.L u.a₀ = v.L u.y₀/2 ∧
    r*v.L u.s₀ = 11*v.L u.a₀-9*v.L u.b₀-v.L u.s₀-v.L u.y₀/2

theorem Entries.elim {v : TestVector e hs r} (m : Entries v) : False := by
  have db := v.db
  have dy := v.dy
  rcases e.site with g|g|g|g|g
  · rw [g.t,g.a,g.b,v.t g.t] at db
    rw [g.a,g.y] at dy
    obtain ⟨ha,hs⟩ := m.star g
    obtain ⟨a,b,s,y⟩ := v.bad.star (b := v.L u.b₀) (y := v.L u.y₀) (by rw [dy]; ring) ha (by rw [db]; ring) hs
    exact v.impossible (v.t g.t) a b s y
  · have dt := v.dt
    rw [g.a,g.b] at db
    rw [g.a,g.y] at dy
    rw [g.t,g.b] at dt
    obtain ⟨ha,hs⟩ := m.rim g
    obtain ⟨t,a,b,s,y⟩ := v.bad.rim (t := v.L u.t₀) (b := v.L u.b₀) (y := v.L u.y₀) (χ u.t₀) (by rw [dt]; ring) (by rw [dy]; ring)
      ha (by rw [db]; ring) hs
    exact v.impossible t a b s y
  · rw [g.t,g.a,g.b,v.t g.t] at db
    rw [g.a,g.y] at dy
    obtain ⟨ha,hs⟩ := m.left g
    obtain ⟨a,b,s,y⟩ := v.bad.side₁ (b := v.L u.b₀) (y := v.L u.y₀) (by rw [dy]; ring) ha (by rw [db]; ring) hs
    exact v.impossible (v.t g.t) a b s y
  · rw [g.t,g.a,g.b,v.t g.t] at db
    rw [g.a,g.y] at dy
    obtain ⟨ha,hs,hR⟩ := m.middle g
    obtain ⟨a,b,s,y⟩ := v.bad.side₂ (b := v.L u.b₀) (y := v.L u.y₀) (by rw [dy]; ring) ha (by rw [db]; ring) hs hR
    exact v.impossible (v.t g.t) a b s y
  rw [g.t,g.a,g.b,v.t g.t] at db
  rw [g.a,g.y] at dy
  obtain ⟨ha,hs⟩ := m.right g
  obtain ⟨a,b,s,y⟩ := v.bad.side₃ (b := v.L u.b₀) (y := v.L u.y₀) (by rw [dy]; ring) ha (by rw [db]; ring) hs
  exact v.impossible (v.t g.t) a b s y

theorem Equilibrium.integral (e : Equilibrium h χ) (hs : OnSurface w)
    (m : ∀ r (v : TestVector e hs r), Entries v) : (e.fixed hs).IntegralRates := by
  apply Fixed.rates_of_vectors χ rfl
  exact fun r h v => (m r ⟨v,h⟩).elim

end

end QS.ParticularAlg.Fast.Branch.Signed
