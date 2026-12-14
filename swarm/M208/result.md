# M208 result: extension of the angular action across the magnetic axis (05)

## GAPs

None. No mathematical issue found in the source or in the frozen statements.

## Statements

- **05 `QS.CoreActionExtension.proof`: proved.** It has no `sorry` anywhere in its dependency
  tree. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`. `check.sh` passes and
  lists it as `proved`. It uses the frozen 04 via `QS.AxialStrength.proof`.
- 05 witness: not attempted (left to another lane, as the brief asks).

## Fit to 06 and 07

`QS/Tests/CoreInterfaces.lean` builds in `check.sh`. It checks the following compositions:
- 05's output `HasCoreData` and `HasCoreProducts` is fed into 06 (`PrimitiveRanks`): a product
  gives the base point and section of the disk.
- `HasCoreData.extended` is fed into 07 (`SingularDefectBounds`): the estimates on both singular
  ranks.
- 05 is chained after 02 and 04, and 03 is applied to the oriented extension.

The conclusion of the proved `QS.CoreActionExtension.proof` is exactly the frozen statement, so
these compositions apply to it unchanged. The `*_solid` lemmas in `CoreActionDense` (invariances
on U by density of U \ Γ) are the form 06/07 need when they pass from the punctured solid to U.

## Route (all in `lean-pressure/QS/Proofs/`, prefix `CoreAction*`)

`CoreActionExtension` takes three steps:
1. From 04 it gets the strength `F₀` on the axis.
2. `exists_core_ratio_primitive` gives the smooth ratio primitive ρ.
3. `exists_core_extension` gives the extended action, generator and primitive. If `B·K' < 0` on Γ,
   these are reversed (`Φ(-v), -K, -Ψ`, with M202's `IsRegularAngularAction.reverse`).

Then `core_of_extension` gives the core data and the products. The products use the slice theorem
`exists_orbitProduct'`.

| step | lemma (module) | content |
|---|---|---|
| H1a | `exists_core_ratio_primitive` (Ratio) | ρ = R(s), R' = a/A, smooth across Γ (X162 §2 L66) |
| H1b | `exists_core_extension` (Extend) | Φ', K' = ÃV, Ψ' smooth on U |
| H1b-core | `exists_core_pairing_extension` (Period) | pairing Ã smooth across Γ, 2π\|Ã\| = L F on Γ |
| H1b-dyn | `exists_smooth_period` (Return) | period of orbits near a periodic orbit extends smoothly |
| H1b-lim | `period_tendsto` (Limit) | T(y) → T₀ at a point of the orbit (\|M\| = 1) |
| H1b-psi | `exists_label_function_extension` (Primitive) | f smooth off a closed C¹ curve with df extending ⇒ f extends |
| H2 | `exists_orbitProduct'` (Slice) | slice theorem for the free circle action near the core orbit |

Helpers:
- `CoreActionNormal`: `normalized_generator` V = (B + ∇ρ × B)/F.
- `CoreActionImplicit`:
  - `exists_implicit_root`: a smooth root of f(y, ·) near a simple root, unique in a box, for any
    complete parameter space.
  - `eq_of_ode`.
  - `exists_fixed_of_iterates`: a continuous map of an interval with an orbit inside has a fixed
    point.
  - Cramer's rule `smul_eq_triple`.
  - `orbit_shift_period`.
- `CoreActionCongr`, `CoreActionDense`, `CoreActionAxis`, `CoreActionCore`, `CoreActionProduct`:
  the remaining glue.

### |M| = 1 (H1b-lim) in brief

- **Section and return map.** Take x₀ on c with dF(x₀) ≠ 0, and let Σ be the plane through x₀
  orthogonal to e = V(x₀). The return time τ to Σ near T₀ and the time s₀ to reach Σ near 0
  both come from the IFT, since ∂ₜ = |e|² > 0. The return map P preserves Σ and F.
- **Level arcs.** Choose n with dF(x₀)n = 1 and n ⊥ e, and set m = e × n. The level arcs of F in
  Σ are b ↦ x₀ + α(a, b) n + b m (IFT). Every nearby point of Σ on level a lies on one of them,
  by the decomposition in the frame e, n, m.
- **Confinement.** c meets Σ near x₀ only at x₀, so the compact annulus Q of Σ around x₀ misses c.
  By stability, orbits starting near c avoid Q. So the P-iterates of a point stay in a small disc
  of its arc.
- **Fixed point.** The induced map of an interval has an orbit inside the interval, so it has a
  fixed point (infimum/supremum of the orbit, then the IVT). This point z has period T(z) ≤ τ(z)
  < T₀ + ε₁/4.
- **Period gap.** No period near x₀ is ≤ T₀ - ε₁ (tube lemma on [η, T₀ - η], plus uniqueness of
  the root at 0). A period in (T₀ - ε₁, T₀ + ε₁) is the return time, hence lies within ε₁/4 of
  T₀.
- **Conclusion.** Continuity of T along the arc, with the IVT, excludes T ≥ T₀ + ε₁. So T = τ on
  arcs off the core level, and on the core level by continuity along n. Every nearby point
  reaches Σ in time s₀ with T unchanged, so T(y) = τ(z(y)) → T₀.

H1b-dyn then works as follows:
- Near x₀, T is the smooth return time τ to the plane through the point.
- T is constant along orbits, because least periods agree.
- The flow transports τ around c (`exists_local_extension_invariant`).
- The local extensions glue by limits along the complement of c, which is dense.

## Where the route departs from the source

- **H1b-core is reduced to a general ODE statement.** `exists_smooth_period` is about a smooth
  field V near a periodic orbit, with a first integral that is noncritical somewhere on the orbit.
  It is applied with:
  - V = (B + ∇ρ × B)/F;
  - orbits t ↦ Φ(t/A(s y)) y, of least period 2π|A(s y)| by freeness;
  - c(t) = γ(t/F₀) and T₀ = L F₀.

  One hypothesis is not in the source's wording: orbits starting near c stay near c. In the
  application it comes from `shrinking` and `label_invariant`.
- **|M| = 1 is proved differently from the source** (X162/geometry §2 ¶ at L76; REVIEW 2a).
  - The source argues: the return map has finite order, its derivative fixes dF and has det > 0,
    so it is the identity; averaging then makes the return map the identity.
  - The proof here uses 1D dynamics on the F-level arcs of a section instead: confinement by
    stability, then a fixed point by the IVT, then a gap in the possible periods. No linear
    algebra of finite-order matrices and no Bochner averaging is needed.
  - The finite order is not assumed. The proof never needs T to be bounded near c beforehand.
- **H1b-psi is proved in general.** It needs no label hypothesis: any f smooth off a closed C¹
  curve whose differential extends smoothly extends smoothly.
- **H1a is restated in the source form** ρ = R(s), R' = a/A. The dρ form is derived from it
  (`ratio_fderiv`).

## Proposed changes to frozen statements

None.

## What I noticed

- The ε = 1 normalization (orientation of B on the core) loses nothing: the reversed data satisfy
  the same regular conditions (M202's `reverse`).
- The trajectory clause of the core data follows from freeness and the invariance of A. No extra
  input is needed.
- **Geometric winding vs the marking in 42.**
  - The |M| here is the geometric winding of nearby orbits around the core orbit. It is read off
    the return map on a section, not off the leaf charts. `IsPrimitiveRepresentation` and
    `IsJointChart` carry no meridian or longitude information.
  - The result is a dynamical statement (the period tends to the core period). It says nothing
    about the marking (M, N) of 42.
- Lemmas worth reusing:
  - `exists_implicit_root`: a scalar IFT with a uniqueness box and box ⊆ domain, for any
    parameter space.
  - `exists_fixed_of_iterates`.
  - `exists_local_extension_invariant`: transport of a local smooth extension of a flow-invariant
    function along a periodic orbit.
  - `exists_extension_across_curve` and `exists_label_function_extension`.
  - `exists_smooth_period` and `period_tendsto`: smooth period near a periodic orbit.
  - `exists_orbitProduct'`: slice theorem.
  - `dense_compl_image_plane`.
- No `maxHeartbeats` option anywhere in the `CoreAction*` modules. The self-contained parts of
  `period_tendsto` are separate lemmas:
  - `exists_frame`;
  - `exists_level_arcs`;
  - `exists_no_short_return`;
  - `orbit_shift_period` (shared with `exists_smooth_period`).

  `CoreActionLimit` builds in about 13 s.
