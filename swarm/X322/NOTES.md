STATUS 15:47 | now: fixed-mode transport and rows | since last: verified (25), merged X321 through f5caeeb | next: periodic transport using shear, two-point estimate at large slope

# X322 · fixed nonzero modes

The cutoff is 20:43 workstation time. Use rules/lean/PROOF_LANE.md and
lean-pressure/README.md. X322 worktree, cores 4-5, 4 GB. Only cached targeted
builds via swarm/sw lean-pressure X322. Read INBOX.md on status changes.

**No GAP in M321's statement.** The five amplitude fields are y,d,Pd,P²d,σ_a
in the reference frame and its unnormalized rotation direction. The finite
sum and the five simultaneous bounds agree up to a factor five. Moving the
chart azimuth multiplies the coefficient by a unit phase independent of flux.
G.4 and C.4 bound both the mode and its transverse derivative of the source
difference by the allowed error (evaluated at τ = ξ). This accounts for
the change of σ. No other change to (25) is needed.

Merged X321 through f5caeeb in 3d2c2a5. M319 and X321 separately added
FlatFrontierMeridian.lean. Preserved M319 and moved X321's module to
FlatFrontierVelocity.lean, changing its import in FlatFrontierAnglePeriod.lean.
Coordinate the name on the next merge. Build log in lean-pressure/scratch/start.log.

Route under test. Solve the periodic Pu and Ph equations for fixed n by
the shear bound on the monodromy (J2 and S.5), with loss ξ⁻¹ even at
resonance. Then (26) gives Xσ on active components. For the unbounded
slopes, the first derivative of the source is already controlled. Compare
two points with a strict increase of normalized phaseG. Take the smaller
as base, since the transfer adds a nonnegative square. This can avoid
the reflected-arc part of O.4 and the three coefficient jet identities.
