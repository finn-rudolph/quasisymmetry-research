STATUS 19:05 | now: skeleton of 18 (RadialTransport) from DiskRadial* lemmas | since last: read brief, sources, defs | next: assembly, then close glue lemmas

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
