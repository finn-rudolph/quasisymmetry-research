# X273 · Memory assessment for ORCH

At abcd6dc, ORCH reported 253003324 KiB and rising for ClockProfileIdentity
in 33403879 (259.1 GB, 241.3 GiB). The preceding ClockProfileSteps
completed at 135703660 KiB (139.0 GB, 129.4 GiB). These are separate
module measurements in a sequential build with one Lean thread.
768 GiB is the reservation. Neither the final peak nor an arithmetic
verdict was available. Leave that job running.

**One simple split.** The likely driver is M through order six. Its
packed row has 763 decoded terms, compared with 241 for the cubic
row and 45 for the quadratic. U² times that series at order six
already needs orders zero through six. Checking the seven projected
rows one at a time would repeat lower mixed orders while retaining
the largest calculation. Instead separate the terms involving slots
25 and above from the earlier terms, retaining the original right fold.
One auxiliary input for the seven coefficients of that suffix per
profile allows two successive exact kernel decisions. No need to
recheck the triangular solves or either downstream computation from
scratch. Preserve the running pin as fallback.

## Scope and evidence

The generator checks the split index on the actual sorted 881-term
input. The 211 terms before the split use only slots 0 through 24.
The remaining 670 involve a parameter slot, including terms that
decode to zero. The two sets have different costs. This split avoids
holding both sets of products in a single kernel decision. The reduction
in peak is unmeasured.

The one additional file holds 414 monomials per profile over seven
coefficients of the suffix, 161660 bytes together. The generator uses
the existing X242 arithmetic on the suffix and divides the series by
U². Lean compares the result directly with J.packed on the dropped
input at every order through six, once per profile. J.packed_append
resumes the right fold without an associativity assumption on lists.
The old formula is used beyond order six. Steps.Valid.splitMixed proves
equality to the original M as a function at *all* orders. Neither the
solves nor the seven projected rows nor the downstream checks change.

If this still exceeds roughly 256 GB, stop here. The simplest choices
are to retain the cheaper verified version at its measured peak or
ask the user whether to pursue another split of the same fold. If
33403879 passes first, keep that working pin and its artifacts until
the full comparison is available. Drop the extra generated input if
the split does not justify its cost. No second optimization proposed.

## Verification

[Pin d513403 and cached commands](cluster/README.md#parameter-terms).
The generator completed. The [fourth register row](REGISTER.md) is a
draft for ORCH. A shared-slot build passed for QS.Lib.ClockProfileTail
and QS.Data.ClockProfileTail after qualifying Steps.mixed in the proof.
The [symbolic test](TailShape.lean) typechecked the decidable goals
without computing them. [Four axiom queries](tail.txt) reported only
propext, Classical.choice and Quot.sound. The two closed Tail checks
and both complete agreements remain pending.
