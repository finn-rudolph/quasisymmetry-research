# Lean proof lane X255 · Expansions at the two prescribed places

Read `rules/lean/PROOF_LANE.md`, `lean/README.md` and the
[pressure guide](../../lean-pressure/README.md). Work in `lean-pressure/`
through `swarm/sw lean-pressure X255`. Preserve the vacuum project.

## Assignment

Supply the common expansion needed by the five slow comparisons in
[statement 28](../../lean-pressure/statements/IndependentClockExclusion.md).
Start with [X214’s handoff](../X214/slow.md#common-missing-construction)
and items 1 and 2 of [its review](../X214/REVIEW_1.md#what-the-follow-up-must-prove).
Read X162 fields §2 and X165 projection §§2–4 as needed. Check what is
available in the existing valuation, Euler and logarithmic lemmas.

Aim for one argument that applies to both given places. Preserve the chosen
residues, the differential identities and the two dimensions. Test the
construction against the actual data in `IndependentClockExclusionFibre`
as soon as possible. If a shorter route closes the same comparisons, use it.
Report precisely what the next proof of support and extraction can apply.
First check whether [the source argument](../X162/fields.md#2-existence-and-differentiation-of-places)
can guide the choice of places at the start. In `IndependentClockExclusion.proof`
the use of `site` is existential. The stronger lemma for arbitrary given
places is optional if a compatible choice suffices throughout, including
the selection of the clock endpoint. Preserve the frozen theorem and show
that every comparison uses the same underlying data.

All small proofs within scope are allowed. Use modules under `QS/Lib/` or
`QS/Proofs/` beginning `IndependentClockExpansion`. Connect the result to
28 where possible. Do not edit frozen files, witnesses, generators or the
ordinary argument. Inspect the sources of any frozen statements you use.
Follow the targeted proof checks in the pressure guide. Build affected
modules and check their axioms. Commit named files and sync the lane.
