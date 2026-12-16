STATUS 14:26 | now: both affine tests proved | since last: 33289940 passed, size assertion removed, identical data | next: ORCH integration using main JOBS

Read INBOX through 14:20 and the pressure guide at 6ce09a5. The size
limit is removed. No affine work was split for size or local memory.
No memory engineering in progress. One file carries all three direct
Bézout identities. Lean computes the pullbacks and eliminations itself.
The generator edit at b14dd9d removes the old size assertion. Regeneration
and cmp against 4ab8ae0 passed, with no change to any Lean source.

The initial 5 GiB build was unfinished. The first cluster attempt failed
on the scratch quota. Job 33289940 checked all three row comparisons,
both exclusions and both orbit applications at 4ab8ae0. Standard axioms
only for the four roots. Only the two downstream probes inherit sorryAx.
Main has the full job history and the log at 4921c95. Removed the lane
copy of the request so JOBS has no net diff. See result.md.

Local checks completed before pausing (internally checked only).
`swarm/sw run X228 lean-pressure/gen/place_affine.py` reproduces the
committed data byte for byte with sha256
`1cf7dfa160edaf3a3325ac153f1057b42924c9aefc4ff922331684caac2691c2`.
`swarm/sw lean-pressure X228 lake lean ../swarm/X228/Local.lean`
(run with that file in scratch/X228Local.lean) showed only propext for
the three Bézout certificates and only the three standard axioms for
the remaining helpers listed there. This does not cover the three
row comparisons or the target axioms.

Map from lean-pressure/QS/Proofs/PlaceAffine*:
- Poly, Replace, Clean implement checked substitution, elimination by
  multiplication and cancellation of units, using Cert.
- Laurent separates coefficients by degree at a pole, with Z/k a unit.
  Models and Jet realize Z=x or z and the two exact jet substitutions.
- Rows obtains b₁₁ from Q at degree 3. Params specializes common profiles.
- Double follows X151 I. Normalize takes ℓ=n/e so ℓ²=c, U=e y/c,
  t=t₀/ℓ, i=I₂/ℓ, S=e²=5-2t-4U. Linear and Exceptional use Q₁
  (C₁ if b=0), C₋₁, M₀, M₁, avoiding N₂. All work over ℂ.
- Bezout checks three integer identities from gen/place_affine.py.
  Checks connects them to the actual normalized rows. Register row draft
  X228 for QS/Data/PlaceAffine.lean added to lean-pressure/STATEMENTS.md.
No mathematical GAP found. No pending runs or requests.
