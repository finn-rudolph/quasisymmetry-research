STATUS 11:55 | now: MEMORY: requesting 32 GiB for PlaceAffineChecks after 5 GiB cap | since last: all source committed, three Bézout checks passed | next: verify row comparisons and roots on cluster

RESUME HERE after X228/affine. See cluster/README.md and Axioms.lean.
Pressure code at 4ab8ae0 with no new admissions. Do not retry
PlaceAffineChecks locally or split it before the cluster result.
The direct build under the 5 GiB scope stopped during this target with
launcher exit 137 at 11:53. The local log ended before a result. All
dependencies built. The downstream proofs elaborated in scratch with the
three comparisons temporarily stated as named hypotheses with sorry.
The git version has decide +kernel for each. The two targets keep their
exact statements, so the linter may report unused real and norm hypotheses.

On success check the axiom log for both targets and write result.md.
If a comparison fails, compare the affected branch's data and the outputs
of Double.three or Linear.four (ascending base-256 codes, sign chosen by
the first term). Only consider an optimization for an actual cluster issue.
The worktree index is read-only under sandboxing. Use the approved git
commands to commit named files and run swarm/sw sync X228 for lane files.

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
No mathematical GAP found. No INBOX at this update.
