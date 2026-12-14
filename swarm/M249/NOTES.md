STATUS 18:46 | now: deciding whether the Carleman step can be reduced further; then final check and result.md | since last: local_cauchy split into normalized_system (PROVED, NonzeroJoinNormal) and carleman_unique_continuation (OPEN, pure PDE); pressure leafwise constant proved | next: final check.sh, result.md

# M249 notes

Target: `QS.NonzeroPairingJoin.proof` in `lean-pressure/QS/Proofs/NonzeroPairingJoin.lean`.
Helper modules `lean-pressure/QS/Proofs/NonzeroJoin*.lean`. Build one with
`swarm/sw lean-pressure M249 lake build QS.Proofs.NonzeroPairingJoin` (cached, ~1 min).

## State (commit 933f7c8)

`NonzeroPairingJoin.proof = nonzeroPairingJoin_of ResonantAzimuthal.proof MagneticTimeAnalytic.proof AngularDefect.proof`.
Axioms of the helper lemmas (scratch `#print axioms`): only the standard three, except
`NonzeroJoin.carleman_unique_continuation` (named `sorry`, pure PDE) and what depends on it. 32 (`ResonantAzimuthal.proof`) is still a stub of its own lane.

| module | content | status |
|---|---|---|
| `NonzeroJoinGeometry` | label open map, rotation-field identification on open sets, `orbit_patch` (divergence + least periods), `flow_eq_rotatePoint_along` (31 along `Φ_w∘γ` and `ρ_w∘γ`) | proved, no strength variation |
| `NonzeroJoinLines` | `B/F` constant in a joint chart, independence from `k` when `a ≠ 0`, reparametrization of the `B/F` line into a magnetic trajectory on all of ℝ, `lines_meet_orbits` | proved, no strength variation |
| `NonzeroJoinVariation` | tangent strength variation on the leaf, carried along the orbit, gives `⟪B × ∇F, ∇s⟫ ≠ 0` | proved |
| `NonzeroJoinNormal` | `normalized_system` (S6 563–575): `U = v - (⟪B,v⟫/A) K`, `div U = ℓ₁(BU)+ℓ₀(U)`, `B²U = -∇⟪U,∇𝓗⟫ + M₁(BU) + M₀(U)`, explicit coefficients via a coordinate transpose | proved |
| `NonzeroJoinCarleman` | `carleman_unique_continuation` (S6 577–614): pure unique continuation for that system | OPEN |
| `NonzeroJoinCauchy` | `local_cauchy` from the two above; `pressure_deriv_tangent` (guard `d𝓗(∇s×B) ≠ 0` from `⟪B×∇F,∇s⟫ ≠ 0`); `strain_sub_rotation` (03 + `[K,B]=0` + Killing) | proved modulo Carleman |
| `NonzeroPairingJoin` | `matches_of_zero_interval` (32 + affine identification), `eq_of_side`, assembly | proved |

## Route (S6 553-620, Q5 §5c, X162 §5)

1. Strength variation on the leaf `t₀` gives a point `x₀` with tangential `dF ≠ 0`; it holds on the
   whole `K` orbit (Φ preserves `s`, `F`), and there `⟪B × ∇F, ∇s⟫ ≠ 0` since `A(t₀) ≠ 0`.
2. Local Cauchy (Carleman, S6 563-614): named open lemma, general solenoidal `v` with transported strain.
3. `v = K - R` satisfies its hypotheses (03 + `[K,B]=0` + `R` Killing).
4. Orbit patch: local proportionality near the compact orbit, `div` and least periods give `Φ_w = ρ_w`
   on an open Φ-saturated patch `P` meeting the leaf `t₀`. Only `c ∈ (1/2, 3/2)` from continuity is
   needed: `Φ_{2πc} x = ρ_{2π} x = x` forces `c ∈ ℤ`.
5. Lines: for `a(t) ≠ 0` every magnetic line of `S_t` meets every `K` orbit of `S_t`;
   31 (trajectory clause only) along `Φ_w ∘ γ` and `ρ_w ∘ γ` propagates `Φ_w = ρ_w`, hence `K = R`.
   The variation clause of 31 is not needed.
6. Open zero-speed intervals: 32 and agreement of two affine rotation fields on an open set.
7. Assembly: `s` is open on `V`; the bad label set is open and inside `{a = 0}`, hence in an
   open zero interval, contradiction. No case split on the zero set of `a`.
