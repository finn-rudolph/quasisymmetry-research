# Cluster memory assessment · 17 December

## X271 · separate three equations

**Test pin `121be98`** with the [request](NOTES.md) and the existing
X262 inputs. The earlier unindexed check exhausted 256, 768 and
1280 GiB allocations. Job 33392623 ran for 18283 s in AlgStarDirect.
Its batch MaxRSS was 1342177920 K, reported as 1342 GB in the main
JOBS register. The reindexed variant at `a37c6df` in 33419023 was
already near 256 GB after 27 minutes per ORCH. That is a live reading.
Its 768 GiB reservation is not a measured peak.

The large step is one kernel reduction. It builds symbolic jets with
polynomial coefficients by recurrence, then evaluates all six field
components, the logarithmic equation for R minus the pressure residual,
the pole coefficient and the differentiated N equation. The shared
index reads reduce duplication in Cauchy products. The joint proof
still asks one reduction to hold the work for all three equations.
There is no per-equation memory measurement yet.

[AlgStarDirect](../../lean-pressure/QS/Proofs/AlgStarDirect.lean) now
checks three closed identities in separate declarations. The six field
equations stay together, the pressure test reuses R for the pole pivot,
and the transport test needs N alone. Induction on the number of
coefficients reassembles the original check, with no change of order,
polynomial, solver, guards, or hypotheses. This gives Lean a chance to
release each reduction's working data, at the cost of repeating the
same solve. It could still exceed the threshold if the shared solve
or a single substitution dominates. No added data. The unsplit source
is preserved at `1a2537a` with the same dependencies.

### Small local check

[Both runs](small.txt) used the same degree-four test, including the
vanishing pressure coefficient at 4 in place of the expensive pivot at
12. This tests reduction and recombination, without proving the full
degree-22 identity. Both used only `propext` and `Quot.sound`.
Wall time includes the shared lock. Small RSS differences cannot
predict the full cluster peak.

| Test | Wall s | User s | System s | Peak process KiB |
|---|---:|---:|---:|---:|
| Joint | 6.67 | 5.16 | 1.82 | 1886544 |
| By equation | 7.00 | 5.09 | 1.82 | 1805368 |

## X292 · assessment only

**Use the shared coefficient read in AlgIsotropicCheck.** At
`0607579` its source matches the earlier `a05f818` check. Job
33402889 passed with a reported batch peak of 727 GB. Its timed
build took 8014.54 s wall, 5710.98 s user, 2185.50 s system, with
largest process RSS 726188160 KiB per X292's report. The current
33419056 has a 1024 GiB reservation and no final measurement here.

This is another single reduction, with a different equilibrium,
solver and only four pressure coefficients. It still uses the
original SeriesJet.subst in both solve and readout. Its nested
convolutions can request the same coefficient via many unevaluated
subtractions. The simple implementation is confined to
`QS.Proofs.AlgIsotropicCheck`. Reuse the private definitions and
proofs from `pick` through `applyForm_eq` in AlgStarDirect, without
importing the large computed theorem. In `QS.Isotropic.Check.direct`
keep `test = true` and its options. Before `decide +kernel` use

```lean
unfold test fields compare residual state expand extend solve
simp only [← applyForm_eq,← conv_eq]
```

This covers the solver as well as comparison and leaves the four
scales, indices 4, 10, 16, 18 and all symbolic inputs intact. A
separate writer can test `all fields 5 && compare 4 1 fourth` first,
then request the cached one-thread cluster build of
`QS.Proofs.AlgIsotropicCheck` and print the axioms of
`QS.Isotropic.Check.direct`. If separating checks at the same time,
keep the four comparisons together to share the pressure series and
prove `all fields 19` separately. Recombine by `Bool.and_eq_true`.
I did not edit or run X292.

## Decision boundary

Keep each passing cache with its matching source. If an individual
calculation still exceeds roughly 256 GB, report its actual peak to
ORCH. The simplest choices are to retain a verified larger calculation
with the user's agreement, or request a separate investigation of
sharing the solved trajectory. Do not start extended optimization or
generate a trajectory table without that decision.
