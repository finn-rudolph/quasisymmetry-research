# X219 · Signed limits at zero curvature

**Both assigned lemmas of statement 21 are proved.** The targeted build
and all 18 axiom queries passed on 16 Dec 2026. There are no remaining
X219 or inherited proof obligations in either target. No mathematical
GAP was found and no frozen statement needs a change.

## Results

The two proofs are in [ParticularPlaceZero.lean](../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean)
under `QS.PressurePlace.Orbit`.

* `zero_slow` proves both the product bound and the bound on the shifted
  tilt at vanishing leading speed. The three closed Q₃ checks from
  `PlaceZeroSignedSlowH` supply the last slow equation.
* `zero_one_sided` proves the opposite component is bounded when the
  given signed component has order at least two. The four checks in
  `PlaceZeroSignedHighplus` and `PlaceZeroSignedHighminus` handle the
  order-four tests. [PlaceZeroSignedComplete.lean](../../lean-pressure/QS/Proofs/PlaceZeroSignedComplete.lean)
  rules out the remaining exponent-one case using both verified C₄₂ results.

The actual roots and their consumers `Orbit.zero_vanishing` and
`Orbit.zero` depend only on `propext`, `Classical.choice` and
`Quot.sound`. All eight X219 Boolean lemmas depend only on `propext`.
The [verification output](verification.txt) also covers the shared row
identity, Taylor transfer, substitution, chart and exceptional application.

## Argument and correction

I used X151 D §§2–3 with X200's half-signed variables
`R = (p + JY)/2` and `q = (p − JY)/2`. For slow speed the proof uses
eight differential elimination steps and the reciprocal shifted tilt.
For the one-sided estimate it allows a pole of R of any exponent between
zero and two. The order-four equations leave just the opposite-sign
candidate of exponent one.

Job 33272082 at `7013569` failed in the kernel below the memory cap.
The exact [integer replay](diagnose.txt) identifies my incorrect
`noSeven` guard after a nonzero denominator of 17280. The two seventh
derivatives in 120 C₄₂ contribute
`−8 k⁴ n⁻³ x (p D⁷p + Y D⁷Y)`. Omitting them gives 41 leading terms
and an error of `+10810800 n⁵ A Z` in 5 × 120 C₄₂.

The corrected proof transfers both derivatives through the Taylor map
and stores k¹⁵D⁷R and k¹⁰D⁷q in slots 20 and 21, freed by particularity.
The jet recurrence gives their limits. The 43 terms of weight nine give
`−21 A n⁴ (12984 Z n + 43 J)` for 5 C₄₂. At Z = −J/(168n) the
coefficient for C₄₂ is 144 J A n⁴, nonzero as required by X151.
The reusable `SignedZero.exceptional_of_checks` lemma separates the
application from both polynomial checks.

## Targeted verification

I checked worktree revision `1b590187c16aeae3f2ea2d8dde7848569831ccc2`.
The Lean sources are unchanged since `a808678ca966b248f67ec2664c1e2bc5b8071e48`.
Lake reused both cluster results and built `PlaceZeroSignedComplete`
and `ParticularPlaceZero` successfully, completing 7559 jobs.

| Input | Successful cluster job | Revision |
| --- | --- | --- |
| X257 `Quartic.c42_identity`, the shared unrestricted row | 33285112 | `045294c` |
| X219 `SignedZero.Quartic.exceptional_check`, the signed face | 33289924 | `6a56203` |

The first signed submission 33288208 stopped at the scratch quota.
The identical retry passed. The seven earlier proofs installed at
`177652e` stayed unchanged. The shared generated file
`ClockDiskInputRow42.lean` supplies the same 7811-term polynomial to
both checks. The inherited X218 `PlaceProjection.lean` corrections
supply the shape tables for the shared row proof. No separate signed
table or intermediate files are needed. X257 handles the shared generator.

To reproduce the final checks from the repository root with the matching caches, run

```sh
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake build QS.Proofs.ParticularPlaceZero
cp swarm/X219/X219Axioms.lean lean-pressure/scratch/
SW_TIMEOUT=3600 LEAN_NUM_THREADS=1 SW_MEM_GB=5 swarm/sw lean-pressure X219 lake lean scratch/X219Axioms.lean
```

The previous internal arithmetic checks are reproducible with
`swarm/sw run X219 swarm/X219/diagnose.py` and
`swarm/sw run X219 swarm/X219/residues.py`.
After reindexing and restoring 2 j₂ I₂ in the old recurrence,
all 7811 unrestricted coefficients agreed. The
[X151 replay](residues.txt) passed all four tests.
The final Lean verification uses the actual imported proofs.
No package check or comparator was run on resumption.
