STATUS 13:16 | now: integrating the tilt map | since last: aligned b, separability, log solver, rescaling, Taylor substitution build | next: actual system, entry equation and targeted end checks
X162 §2 allows choosing embeddings, but the pressure consumers already fix
both places. Use the actual pair in ChartAt.place. For a finite extension
use a primitive element and MomentField.Puiseux.exists_uniformizer_core
inside that extension. Lift by EulerLift.P, then normalize by a root in a
finite extension of the residue. Prove the residue degree bound by lifting
a basis. Target the differential identity by separability after mapping,
which will avoid a choice of derivative on the normalizing root.

IndependentClockExpansionChart builds against Fibre and Watch. Pair has a
single H denominator e and clock denominator b. The input field of the
clock series contains the first normalizing root. The maps preserve all
Special values. The unperturbed map fixes every base element in H. Next
use separability to check a desired derivation on only H, clock, scalar
constants and (if independent) tilt. This bypasses commuting the partials.

The separability check is Fibre.transfer. The logarithmic solver uses
a common lower Laurent bound per coefficient and a single possible
resonance, then positive H order recursion. Keep X itself as the tilt,
with a correction W of positive H order. The diagonal is δ + a(X₀−U₀)
− 2 X₀ at H degree a. Family uses (1 + W/X₀) in Fibre.scale_tilt.
Straighten will give the H map, End rescales it by H = Zt, Read and
Application expose entrywise statements. These last modules are WIP.
