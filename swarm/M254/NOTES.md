STATUS 19:42 | now: shift_c03 (cubic strength coefficient), then the jet theorem | since last: proved radial_profile (Whitney), gauge_step except shift_c03, shift_isBoozerDisk via the coordinate frame (Chart) | next: shift_c03, transported_pairs decomposition, check.sh, result.md

# M254 notes

Target: `QS.RadialTransport.proof` in `lean-pressure/QS/Proofs/RadialTransport.lean`, helpers in
`lean-pressure/QS/Proofs/DiskRadial*.lean`. Build with `swarm/sw lean-pressure M254 lake build QS.Proofs.X`.

Plan (decomposition):
1. `HasRadialForce`: `force` = physics (pull back of curl B x B = grad p), named sorry. `averaged` from `force` by
   integrating over l in [0, 2 pi g] and t in [0, 2 pi]. `combined` from `averaged` by the product rule.
   `mean_profile`: <beta> independent of l, rotation invariant, smooth; then Whitney's even-function lemma.
2. Gauge step: explicit disk `e` from `d`, `c = -c03`, `V' = (<beta> - 2cI)/G`, shrink so `G > 0`.
3. Split: particular smooth (Mathlib `ContDiffOn.parametric_intervalIntegral`), independent of l (S depends on z
   only, by `jacobian`), centered (Fubini), angular (FTC), homogeneous (force - averaged - angular), then the
   abstract jet theorem for transported functions (pairs, oscillator law, plateau).

Open named lemmas (19:42): `DiskRadial.shift_c03` (Step), `DiskRadial.transported_pairs` (Jets).
Everything else in the 18 tree is proved.

Log:
- 19:29 gauge construction `shiftDisk d c V δ'` (Gauge), mean gauge and `IsGaugeChange` proved.
- 19:41 `shift_isBoozerDisk` proved (Chart): frame of `X ∘ Ψ` from a line derivative, unit Jacobian
  (2x2 determinant 1 by cos²+sin²=1), W preserved exactly, covariants by `linear_combination`
  with `I = qJ` and `slope V = V'`. `gauge_step` moved to Step.
Files: Basic (turn, tube, slope, mean), Calc (FTC, Fubini, continuity), Data (S, <S>), Physics (curl
pull-back, force), Force, Split, Gauge, Chart (frame of the translated disk), Step (gauge_step), Jets, RadialTransport (assembly).
