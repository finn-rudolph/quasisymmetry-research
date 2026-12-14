# M215 result: statement 07 (`QS.SingularDefectBounds.proof`)

**GAP: none.** No mathematical issue found; the statement is proved as frozen.

## Per statement

- **07 `QS.SingularDefectBounds.proof`** (`lean-pressure/QS/Proofs/SingularDefectBounds.lean`): **proved**, no
  `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`. `swarm/sw lean-pressure M215 check.sh` reports
  "frozen proved" and PASS.
- The witness `QS.SingularDefectBounds_witness` is left to M214 (untouched).

Quantifiers are kept as frozen: part A holds for every `x ∈ U \ Γ` with `a(s x) = 0`, with no rank or
open-set assumption, so it covers zero speed on an open set. Part B holds at every critical point of rank ≤ 1
in `U` (on or off `Γ`), for all orders `m` and powers `n`, on an open neighbourhood of the whole orbit
inside `U`. Both `h` and `r_h` are bounded.

## Files (all new, namespace `QS.SingularDefect`, files prefixed `SingularDefect`)

`Rank` (part A), `Projection` (Hamiltonian projection in an orbit product), `Nilpotent` (nilpotent
projection), `Transfer` (derivatives through an orbit product), `Relative` (relative bound from a
product), `Flat` (`jet_flat_of_transport`), `Lift` (the transport class and its closure under
differentiation), `Circle` (base estimate on the circle), `Jet` (the jet induction), and the main file
`SingularDefectBounds.lean`. No frozen module or other lane's work was changed.

## Route and where it departs from the source

1. **Part A** uses the regular label and angular action on `U \ Γ`: `∇Ψ = a(s)∇s`, so at a zero of `a(s)` the
   Hessian is `d(a∘s) ⊗ ∇s`, which has rank ≤ 1.
2. **Nilpotent projection.** Uses M208's slice theorem with `N = U`. The Hamiltonian projection exists in
   *any* orbit product through a critical point. This is ported from M211's branch (credited in the
   docstring), with the invariances on `U` obtained by density. The disk is shrunk (`z ↦ r z`) so that
   `q ≠ 0` on all of it. Then `D(Z/q)(0)² = 0` by 2×2 algebra: the trace is 0 by Hessian symmetry, the
   determinant is 0 by rank ≤ 1.
3. **Relative bounds.** The pullback `g = f∘X` (with `f = h` and `f = r_h`) is periodic, has zero mean,
   and satisfies `(∂_v + V·∂_z) g = 0` with `V = Z/q`. Evaluating the Hamiltonian identity at `w = (−Z₂, Z₁)`
   gives `|V| ≤ C|dΨ|`. Derivatives of `f` at `X(v,z)` are bounded by those of `g` by induction on the
   order over all target spaces, using `Dh∘X = D(h∘X)·(DX)⁻¹`.
4. **Jet flatness (X162 §2), the main departure.** The source works with z-jets, the operator
   `T h(v) = (1/2π)∫ s h(v+s) ds`, and the inverse of `1 + L_j(z)T`. The proof here instead uses the class of
   equations `Dh(u)(1, V z) + 𝒜(z) h(u) = ρ(u)` over any Banach target, where `𝒜(0)` is nilpotent and `h` is
   periodic with zero mean.
   - The class is closed under `h ↦ Dh`, with `𝒜₁(z)φ = 𝒜(z)∘φ + φ∘Â(z)`, `Â(z)w = (0, DV(z)w₂)` and
     `ρ₁ = Dρ − (w ↦ D𝒜(z)(w₂) h)`. This handles full derivatives in `(v, z)` directly.
   - Base step: a periodic zero-mean `f` satisfies `‖f‖ ≤ 2π sup‖f'‖`. Iterating this downwards on `𝒜(z)^l k`
     bounds a solution of `k' + 𝒜(z)k = s` by `C sup‖s‖` once `(2π)^N‖𝒜(z)^N‖ ≤ 1/2`, which holds near
     `z = 0`. No operator Neumann series is needed.
   - Outer induction on the power `n` of `|V|`. Inner induction on the order `k`: `ρ` is flat at level
     `n+1` up to order `k`, and `h` is flat at level `n` at all orders.

## Proposed changes to frozen statements

None.

## Noticed

- Downstream check, done earlier in the lane: the interface tests `QS/Tests/CoreInterfaces.lean` and
  `RankOneInterfaces.lean` compile against 07 as stated. They use 07 for rank 0 and rank 1 cores at `x ∈ Γ`
  (`core.critical`, `sig.rank`) and for the off-axis zero-speed example. 15 (`BinormalSliceRigidity`) uses
  the relative bounds. All fit.
- `boozer_eq_smul_of_critical` (in `SingularDefectProjection`) does not use the filling hypothesis.
- Reusable lemmas:
  - `outer_flat`: relative flatness for any member of the transport class.
  - `circle_bound` and `nilpotent_circle_bound`.
  - `mean_fderiv`: zero mean in `v` passes to `Dh`.
  - `periodic_jet_bound`.
  - `hamiltonianProjection_of`: at any critical point, in any orbit product.
  - `shrink_product`.
  - `iteratedFDeriv_le_of_product'`.
  - `speed_bound`: `|Z/q| ≤ C|dΨ|`.
- Duplication: `SingularDefectProjection` and `SingularDefectNilpotent` repeat some of M211's lemmas
  (`inner_hessian` and the projection lemmas). These should be deduplicated when the branches merge.
- Lean pitfall in `module` files: on spaces of continuous linear maps over ℝ,
  `ContinuousLinearMap.contDiff.comp_contDiffOn` and `Commute.isNilpotent_add` fail to unify because the
  Real instances are not exposed. `ContDiffOn.continuousLinearMap_comp` works; the nilpotency is expanded
  by hand.
