module

import QS.Proofs.QuarticRigidity_witness
import QS.Proofs.QuarticExampleHelix
import QS.Proofs.QuarticExampleMoving
import QS.Proofs.QuarticExampleRows
import QS.Proofs.QuarticExampleLower
import QS.Proofs.QuarticExampleRoot
import QS.Proofs.QuarticExampleModes
import QS.Proofs.QuarticExampleGeometry
import QS.Statements.CubicFirstExclusion_witness
import QS.Statements.PressureP6Rigidity_witness
import QS.Statements.ParticularConics_witness

open QS
#print axioms QuarticExample.helical
#print axioms QuarticExample.rows
#print axioms QuarticExample.inverse
#print axioms QuarticExample.Scaled.check_ok
#print axioms QuarticExample.root
#print axioms QuarticExample.conic_Gc
#print axioms QuarticExample.activate_P5
#print axioms QuarticExample.Lower.lower
#print axioms QuarticExample.fullSpeed
#print axioms QuarticRigidity_witness.proof

-- Controls. The inverse check fails if its constant term changes, an
-- invalid substitution cannot certify zero, and byte overflow is rejected.
section
open QuarticExample
example : zeroRow [(-2,0), (1,256^1 + 256^4)] = false := by decide +kernel
example : Scaled.check (fun _ => Scaled.bad) 1 [] [(1,1)] = false := by decide +kernel
example : (Scaled.mul ⟨1, [(1,255)]⟩ ⟨1, [(1,1)]⟩).den = 0 := by decide +kernel
end

-- The first clauses of companions 26, 29 and 22 respectively.
example : ∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    d.ParticularThrough Set.univ 4 ∧ Pressure.P6 d Set.univ ∧
    d.profiles.n = 1 ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 ∧
    ∀ l : ℝ, d.k l = 1 ∧ d.τ l = 1 ∧ d.σ l = 0 := by
  obtain ⟨d, h, hc, hp, h6, _, hn, _, _, hj, he⟩ := QuarticExample.helical
  exact ⟨d, h, hc, hp, h6, hn, hj, he⟩

example : ∃ d : PressureData, d.RegularOn Set.univ ∧ d.CompatibleOn Set.univ ∧
    Pressure.P6 d Set.univ ∧ d.profiles.g = 1 ∧ d.profiles.n = 1 ∧
    d.profiles.I₂ = 2 ∧ d.profiles.pp = 1 ∧ d.profiles.j₂ * d.profiles.j₄ ≠ 0 ∧
    ∀ l, d.k l = 1 ∧ d.τ l = 1 ∧ d.σ l = 0 := by
  obtain ⟨d, h, hc, _, h6, hg, hn, hi, hpp, hj, he⟩ := QuarticExample.helical
  exact ⟨d, h, hc, h6, hg, hn, hi, hpp, hj, he⟩

example : ∃ (d : PressureData) (A ω : ℝ), d.RegularOn Set.univ ∧ d.MovesOn Set.univ ∧
    d.ParticularThrough Set.univ 3 ∧ Pressure.P5 d Set.univ ∧
    d.HasConicOn Set.univ 1 A ω 0 ∧ d.profiles.n < 0 ∧
    d.profiles.pp = 0 ∧ d.profiles.pp2 ≠ 0 := by
  obtain ⟨d, A, w, h, hm, hp, h5, hc, hn, hs, h2, _⟩ := QuarticExample.fullSpeed
  exact ⟨d, A, w, h, hm, fun j m hj => hp j m (by omega), h5, hc, hn, hs, h2.ne⟩
