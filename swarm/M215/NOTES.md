STATUS 11:02 | now: 07 proved (no sorry), check PASS | since last: jet flatness for the transport equation proved (class closed under D, circle base estimate, double induction) | next: result.md, final check, sync

# M215 notes

Target: `QS.SingularDefectBounds.proof` in `lean-pressure/QS/Proofs/SingularDefectBounds.lean`. Proved at 3361e37
(axioms: propext, Classical.choice, Quot.sound). Witness left to M214. No INBOX received.

## Structure (namespace `QS.SingularDefect`)

- `SingularDefectRank`: part A (zero speed ⇒ critical, rank ≤ 1): Hessian `= d(a∘s) ⊗ ∇s` at a zero of `a(s)`.
- `SingularDefectProjection`: Hamiltonian projection in any orbit product through a critical point (ported
  from M211's branch, invariances on `U` by density).
- `SingularDefectNilpotent`: nilpotent projection: slice theorem (M208), shrink the disk so `q ≠ 0`,
  `D(Z/q)(0)² = 0` (trace 0 by Hessian symmetry, det 0 by rank ≤ 1).
- `SingularDefectTransfer`: derivatives of `f` at `X(v,z)` bounded by those of `f∘X` (induction on the order
  over all target spaces; `Dh∘X = D(h∘X)·(DX)⁻¹`; compactness on one period block; periodicity).
- `SingularDefectRelative`: pullback transport `(∂_v + V·∂_z) g = 0` with `V = Z/q`, `|V| ≤ C|dΨ|`, and the
  relative bound on the image of a shrunk product.
- `SingularDefectFlat`: `jet_flat_of_transport` (the X162 §2 lemma), proved from `SingularDefectJet`.
- `SingularDefectLift`: class `TransportData` (`Dh(u)(1,V z) + 𝒜(z) h(u) = ρ(u)`, `𝒜(0)` nilpotent, periodic,
  zero mean) and its closure under `h ↦ Dh` (mean zero of `Dh` by differentiation under the integral; the
  lifted equation by symmetry of `D²h`; nilpotency of `𝒜₁(0) = L + R` by `(L+R)^{k+1} = L^{k+1} + (k+1)L^k R`).
- `SingularDefectCircle`: `‖f‖ ≤ 2π sup‖f'‖` for periodic zero-mean `f`; iterate downward on `A^l k` for
  `k' + A k = s` with `(2π)^N‖A^N‖ ≤ 1/2`.
- `SingularDefectJet`: outer induction on the power of `|V|`, inner on the order (`ρ` flat at level `n+1` up to
  order `k`, `h` flat at level `n` at all orders); base step from the circle bound at fixed `z`.

## Pitfalls met

- In `module` files, `ContinuousLinearMap.contDiff.comp_contDiffOn` and `Commute.isNilpotent_add` fail to unify
  on spaces of CLMs over ℝ (Real instances not exposed); `ContDiffOn.continuousLinearMap_comp` works, and the
  nilpotency is done by hand.
- `rfl` lemmas about defs need `@[expose] public section`.
