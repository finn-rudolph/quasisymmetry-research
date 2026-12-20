STATUS 08:28 | now: done; returning | since last: S.5 written as formulas in the direction angle; lists of remaining work updated | next: (follow-up) referee for B4.5_shear.md; B4.4c Proposition A against the Lean route; rows as Lean identities

# M280 notes

Started 07:21. Deadline 11:21. INBOX read 07:23 (drafts copied to `x316_drafts/`); read again 08:00, nothing new.
`swarm/M280/.claude/` is an empty sandbox placeholder, not mine; leave it.

## Decisions so far

- **The local assertion is stated in one joint family.** 01 gives a local family around the frontier
  leaf, so B4 needs no global family over `I`. Every local companion takes the family `X` and the
  translation vector as parameters. This removes the gluing of families from B4 altogether.
- **Flatness is stated in the family**, by `t`-derivatives of `strengthSq B (X t u)` being independent
  of `u`. The trichotomy varying / finite order / flat is then pure logic, and no Fourier coefficient
  and no Borel lemma is needed in the statements.
- **Numbering** follows plan §4: B4.1 translation, B4.2 frontier, B4.3 varying, B4.4 finite order,
  B4.5 flat.

## Findings

- Lean: the general lemmas of 34 that take `ZeroJoinSetting` (Mean, Compare, Average, Reference,
  Strain, Shrink, Meridian*) are tied to `IsRegularAngularAction` and `A t₀ = 0`. Only
  Interpolate, Difference, Decay, Fourier, Return, Frame, Slab (definitions) are free of the setting.
- Finite order: shear at the join is available from the jets only for transverse order `j ≥ 3`.
  At `j = 2` the pair `(A'(0), p'(0))` is free in the 1-jet and the return angle's derivative is
  affine in it with a nonzero coefficient, so shear can vanish. Details in `proofs/B4.4.md`.


## Done (files)

- `split.md`: companions, definitions, graph, sizes.
- `proofs/B4.1.md` to `B4.3.md`: complete step lists.
- `proofs/B4.4.md`: verdict on part 3 (M181 for all finite orders; flat frontier absorbs only order >= 3), B4.4a proof, outline and reuse map for B4.4b,c.
- `proofs/B4.5.md`: setting, twelve sub-companions, error classes, interpolation, order of choices.
- `proofs/B4.5_expansions.md`: G, R, E1a, E1c, S, O/E2a, final integration, summation, compactness table, what remains (§9), library gaps (§10).
- `proofs/B4.5_shear.md`: J2. Profile equations pointwise on S_0, formula for Theta'(0), reduction to (★★).
- `shear_check.py`, `shear_check.txt`: the formula against a finite difference, five samples, PASS.
- `proofs/B4.5_E1b.md`: rotation §3 as 12 steps; the leading inverse has an explicit determinant, so no compactness; j_1 = 7.
- `proofs/B4.5_E2b.md`: (25)-(29) in three cases with the exact phase; O.1 recursion.
- `shear_algebra.py`, `.txt`: 24 exact identities of the shear proof and of (22) (sympy), PASS.
- `shear_scan.py`, `.txt`: the chain of Step D on 25 shapes, PASS.
- `proofs/B4.5_O4.md`: (22) in general strength, facts 1-2.
- `proofs/B4.5_J1.md`: join geometry J1.1-J1.7 as step lists, (N), (F1)-(F3), j_u.

Clock: the status lines synced between 08:18 and 08:28 (commits 05bf919, b83de7b, 3ab3bd0) carried
times I estimated without calling `date`; they ran up to 20 minutes ahead of the clock. Use `date`.
- `result.md`.

- J2: the accepted proof needs an analytic model shell (Cauchy–Kovalevskaya). Lemma T of
  `proofs/B4.5_shear.md` (transport of integrals over the cubic along xi0 = f/G^2) gives both
  integral identities by one-variable calculus. A direct proof of the final one-parameter inequality
  (★★) was tried by Cauchy–Schwarz and Jensen: works only when K0 - a0 P0/2 > 1 (fails at e = 0.75, 0.9).

## Dead ends

- Absorbing finite order into B4.5: fails at order 2 (no shear from the jets) and order 1 (J can vanish).
- Reusing the `ZeroJoinSetting` lemmas directly: they need `IsRegularAngularAction` and zero pairing.

## Next steps for a fresh agent

1. Have `proofs/B4.5_shear.md` refereed (Lemma T, D4, Step C′ are new).
2. Expand M181 Proposition A at nonzero pairing for B4.4c; the three pointers are at the end of
   `proofs/B4.4.md` §5. Read `swarm/X155/determinant.md` first (not re-read in this lane).
3. The rows R.1–R.6 (`proofs/B4.5_E1b.md` §0) are assertions of `swarm/X186/review/rows.py`; a Lean
   lane needs them as identities.
Pitfalls: `cd` into another directory makes the Write tool fail, stay in the repository root; take
the time from `date`, not from an estimate.
