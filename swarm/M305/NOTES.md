STATUS 11:55 | now: planning the split of J1 into lemmas, writing the cubic file | since last: read brief, statement, B4.5_J1 | next: cubic lemma, leaf lemmas, assembly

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
