STATUS 10:21 | now: 07 proved except one pure-analysis lemma (jet_flat_of_transport: jet flatness for (∂_v+V·∂_z)g=0 on ℝ×D) | since last: derivative transfer through the orbit product proved; check PASS | next: attack jet_flat_of_transport

# M215 notes

Target: `QS.SingularDefectBounds.proof` in `lean-pressure/QS/Proofs/SingularDefectBounds.lean`.

## Plan

- Part A (`∀ x ∈ U \ Γ, a (s x) = 0 → dΨ x = 0 ∧ rank ≤ 1`): from `gradient Ψ = a(s) • gradient s` on the
  open set `U \ Γ`; product rule, the Hessian is `(d(a∘s)) ⊗ ∇s` at a zero of `a(s)`.
- Part B, nilpotent projection: slice theorem `QS.CoreAction.exists_orbitProduct'` (M208), Hamiltonian
  projection in any orbit product (invariances on `U` by density, `QS.CoreAction.*_invariant_solid`),
  shrink the disk so that `q ≠ 0`, then `D(Z/q)(0)² = 0` by 2×2 algebra (trace 0 from symmetry,
  det 0 from rank ≤ 1).
- Part B, relative bounds: the jet induction of X162/geometry §2; named lemma.
