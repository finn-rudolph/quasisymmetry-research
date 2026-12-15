STATUS 19:21 | now: Whitney radial lemma, then gauge step and jet theorem decomposition | since last: proved force (physics pullback), averaged, combined, mean in l, the whole split except the jet theorem | next: radial_profile, gauge_step, transported_pairs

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

Open named lemmas (19:21): `DiskRadial.radial_profile` (Force), `DiskRadial.gauge_step` (Gauge),
`DiskRadial.transported_pairs` (Jets). Everything else in the 18 tree is proved.
Files: Basic (turn, tube, slope, mean), Calc (FTC, Fubini, continuity), Data (S, <S>), Physics (curl
pull-back, force), Force, Split, Gauge, Jets, RadialTransport (assembly).
