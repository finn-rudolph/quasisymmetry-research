STATUS 14:45 | now: skeleton of the whole proof compiles (witness <- exists_valid + collar), filling named lemmas | since last: new plan (X320 CK), merged origin/swarm, wrote existence via X320 unitStrength and the 3-D assembly | next: prove field/chart lemmas, unit_extend, profiles, assemble

New plan 13:58 (orchestrator): M314 proves unitStrengthCollar completely, existence included, through X320's `unitStrength` (copied from swarm/X320/fit.lean into QS/Proofs/UnitShellExistence.lean).

Files: UnitShell (interface), UnitShellExistence (2-D existence), UnitShellField (3-D field), UnitShellChart (leaves, label, chart), UnitShellFamily (Boozer family), UnitShellCollar (assembly of FlatCollar.Valid).

## Interface (for M315)

- `lean-pressure/QS/Proofs/UnitShell.lean`: `QS.UnitShell` (data δ, L, A, p, ψ, Y) and `QS.UnitShell.Valid`
  (the 2-D analytic conditions in the meridian half-plane (ρ, z)). Owned by M314.
- `lean-pressure/QS/Proofs/UnitShellExistence.lean`: `QS.UnitShell.exists_valid : ∃ S : UnitShell, S.Valid`
  (sorry). Owned by M315: replace its proof, do not change the statement.
- `lean-pressure/QS/Proofs/UnitShellCollar.lean`: `QS.UnitShell.Valid.collar` (M314's statement: a valid shell
  gives exactly the conclusion of `unitStrengthCollar`).
- The witness file now proves `unitStrengthCollar` from the two.

## Plan of the construction (o = 0, e = e₂, a = e₀)

lift(ρ, z, φ) = (ρ cos φ, ρ sin φ, z); χ(r, m, φ) = lift(Y(r, m), φ); Ψ(x) = ψ(√(x₀²+x₁²), x₂);
V = {x | (√(x₀²+x₁²), x₂) ∈ D}; B = (R × ∇Ψ + A(Ψ) R)/|R|², R = e × x; p = P∘Ψ; s = Ψ; I = J;
Φ = rotatePoint 0 e; Z = rotationField 0 e; M = 1, N = 0; w = 1; l = 0; W = V; ε = δ/2; F = 0.
