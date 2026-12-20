STATUS 07:55 | now: expanding the items of expansions §9 (E2b body, J2) | since last: proofs B4.4 (verdict on part 3), B4.5 and B4.5_expansions, result.md | next: more expansion while time allows; final sync

# M280 notes

Started 07:21. Deadline 11:21. INBOX read 07:23 (drafts copied to `x316_drafts/`).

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
- `result.md`.

## Dead ends

- Absorbing finite order into B4.5: fails at order 2 (no shear from the jets) and order 1 (J can vanish).
- Reusing the `ZeroJoinSetting` lemmas directly: they need `IsRegularAngularAction` and zero pairing.

## Next steps for a fresh agent

Expand the five items of `proofs/B4.5_expansions.md` §9 (J2 first). The sources are named there.
Pitfall: `cd` into another directory makes the Write tool fail; stay in the repository root.
