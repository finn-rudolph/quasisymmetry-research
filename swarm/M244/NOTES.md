STATUS 17:29 | now: done, result.md written | since last: row_one proved (axioms propext/choice/Quot.sound), matches_linear (degree-≤1 part of Reconstructed), check.sh PASS on 9cab4a7 | next: none (lane ended)

## Outcome

- `QS.RankDisk.row_one` proved; `riccati` follows. `QS.RankOneDisk.proof` now open only in
  `exists_gauged_disk`, `reconstructed`, `rows`. See `result.md`.
- check.sh PASS on 9cab4a7 (clean tree), exit 0.

## Route (row_one)

row 1 0 = K(h + b s² + s') + 2τ + b/K - 2I (RankDiskTilt.row_one_eq + cfg lemmas). Physical derivation at the
center (l,0), with W = B∘X = (1+x)² X_*(Y) (`chartField`):

1. W(l,0) = T, dq(0) = 0 (normalized + a∘H has zero differential: a differentiable from the right, H ≥ 0, H critical).
2. covariant_x/y at the center: X_x, X_y ⊥ T.
3. d/dx |W|² = d/dx (1+x)²: ⟪X''(e_x, e_l), T⟫ = -1, ⟪X''(e_y, e_l), T⟫ = 0.
4. d/dl ⟪X_x, T⟫ = 0 with T' = kN and symmetry of X'': ⟪X_x, N⟫ = 1/k, ⟪X_y, N⟫ = 0.
5. area at the center: ⟪X_y, L⟫ = k. Hence X_x = N/k + skL, X_y = kL.
6. d/dy covariant_x - d/dx covariant_y (ρ(l,0) = 0 from bounds; diagonal gauge kills H_xy):
   2I = ⟪∂_l X_x, X_y⟫ - ⟪∂_l X_y, X_x⟫ + h|X_y|² + b|X_x|².
7. Frenet–Serret: ⟪∂_l X_x, X_y⟫ = K s' + s k k' + τ, ⟪∂_l X_y, X_x⟫ = -τ + s k k'.

Files (lean-pressure/QS/Lib/): RankDiskFrame, RankDiskFrameJet, RankDiskFrameAxis, RankDiskFrameCurl,
RankDiskFrameLinear, RankDiskFrameMatch; target RankDiskPhysical (row_one, docstring).

## For a continuation (reconstructed / rows)

- Base case of the degree induction: `RankDisk.matches_linear` (RankDiskFrameMatch).
- First-order calculus at the center: `fderiv_chartField_center`, `covariant_x_center`, `covariant_y_center`,
  `inner_second_tangent`, `hasDerivAt_fderiv_X_center` (RankDiskFrameAxis).
- Pitfall: `(1, 0, 0)` vs `(1, (0 : ℝ×ℝ))` — rewrite with `show … from rfl`, never let `exact`/`simpa` unify them
  under `fderiv` (heartbeat timeout).

## Permission notes

`SW_CORES=.. swarm/sw ...` with env prefix and heredoc `cat > file` were denied; plain `swarm/sw lean-pressure M244 ...`
works and uses the lane's cores (4096 MB scope).
