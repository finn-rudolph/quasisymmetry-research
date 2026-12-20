STATUS 07:38 | now: writing proofs/B4.4.md (finite-order join, part 3 verdict) | since last: split.md with statements, definitions, graph; proofs B4.1 (a–d), B4.2, B4.3 | next: B4.5 sub-split and expansions, result.md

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
