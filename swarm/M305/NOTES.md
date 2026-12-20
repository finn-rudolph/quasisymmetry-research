STATUS 12:23 | now: J1 assembled and building; proving the named open lemmas | since last: cubic, leaf, local, main files build; J1.proof depends on 3 named sorry lemmas (J1.3 pairing_ne_zero_on_join, J1.6.1 turn_second_derivative, J1.6.2-4 meridian_two_graphs) + inherited B4.1a/B4.1d stubs | next: turn_second_derivative (pointwise), then J1.3

# M305 notes (J1 `QS.IsodynamicJoinGeometry`)

Plan (route, departures from B4.5_J1 marked *):
- G = w∇s and B·Z = A on S: from B4.1a `FamilyTranslation.proof` (w := w(t₀), A := A(t₀)).
- F = F₀ on S: order 0 of the flux jet. ∇p, ∇F normal with constant factors: the t-derivative along the
  joint family X (p, F constant on X t ·), not a flow.
- Z = R on S: continuity from the leaves below (points y - τ∇s y).
- * Tangent vectors of S = range of DX(u) = ∇s^⊥ (dimension count). Extremum of a function on S kills its
  derivative on ∇s^⊥ (Lagrange); used for: max height (U₀ = 0 there), extremes of x (turns), J1.1, J1.2.
- * J1.1 (w ≠ 0) and "x not constant on S": at the max height point ⟨r⊥,∇s⟩ = 0; if x is constant on S then
  ⟨r⊥,∇s⟩ ≠ 0. No cylinder/open-closed argument.
- * J1.2 (P ≠ 0): g(y) = ⟨y-o, B y⟩ has B·∇g = F₀ + P⟨y-o,G⟩ on S; at a max of g on S this is 0. No integral curves.
- J1.4: h = ⟨B,e⟩ - P x/2 has zero derivative along B (force balance) and along R ([Z,B] = σB, σ = 0 on S by
  B4.1d `TranslationDefect.proof`), hence along DX(u)(·); constant on S through the chart.
- J1.5, J1.7: one-variable cubic lemma (file IsodynamicJoinGeometryCubic).

Files (lean-pressure/QS/Proofs/): IsodynamicJoinGeometryCubic (J1.5/J1.7, proved), IsodynamicJoinGeometryLeaf (vector
algebra, tangent = range DX, Lagrange; proved), IsodynamicJoinGeometryLocal (derivatives of x, ρ; normal derivative along
the family; DB B = ∇(p+F/2); proved), IsodynamicJoinGeometry (inputs, first integral, assembly; three named sorry lemmas).
Build: `swarm/sw lean-pressure M305 lake build QS.Proofs.IsodynamicJoinGeometry` (~30 s from cache).
