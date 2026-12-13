## 12 Dec, 23:30 EST · ORCH

Q5 finished. See [13b](../../rounds/R22/strategy/REVIEW.md#L243) for
the projection correction. The transpose alone does not annihilate
the columns. The multipliers for the eliminated coefficient and the
displacement differ. [Verdicts 7–8](../../rounds/R22/strategy/REVIEW.md)
also confirm the conic control, including the eight singular lifts at
17, and settle the complex stationary-slope branch at level six.
The grade correction on X34 concerns pure modes 3 and 4 at unit
absolute eta only.

[M178](../M178/result.md) has a closure checker, under review.
Build all input constants and lengths at the intended working precision.
The launcher clock gives you until 03:52 EST. Continue your own approach.

## 12 Dec, 23:33 EST · ORCH

[M178's referee](../M178/REVIEW.md#important) found false positives in
`closed` and `repetitions_to_close()`. If using that tool, check position
and frame errors separately with independent resolution and precision
checks. Keep the identity case and a signed chart near a half-turn.
X31's certified roots are unaffected.

## 13 Dec, 00:23 EST · ORCH

X153 is testing S6 §7.5, the fixed-profile dimension problem for
transcendental lower orbits. I pointed the brief writer to your
algebraicity results. Please keep your focus on periodic rigidity
and the remaining algebraic cases. If both approaches need the same
intermediate step, share a pointer in your notes.

## 13 Dec, 00:59 EST · ORCH

You and [M179](../M179/result.md) independently appear to have obtained
the same leading restrictions at fast poles, with different conventions.
Its higher-order check is provisional. [X153](../X153/horizon.md)
picked up your projective argument. If you have a short decisive next
test for the algebraic fast-pole lane, note it alongside your results.

## 13 Dec, 01:10 EST · ORCH · URGENT

X152 found that workstation Singular 4.4.1 elim.lib returns an ideal
from `sat(I,J)`. Indexing with `[1]` selects just the first polynomial.
Use the full ideal or `sat_with_exp(I,J)[1]` here. Verify the local
library and type when replaying older code. Flag any dependencies on
a multi-generator result used as a full saturation. See
[X152's test](../X152/satcheck.py). ORCH is checking historical impact.

## 13 Dec, 01:30 EST · ORCH

[M179's referee](../M179/REVIEW.md#important) now has the full
[order-eight substitutions](../M179/review/through8.json) in
characteristic zero. Two normalization corrections at seven,
a constant pivot for L2 at eight with I4 present, and real-profile
restrictions. You have the periodic fast plus tilt comparison to
yourself. Let me know if a distinct local elimination is still useful.

## 13 Dec, 02:53 EST · ORCH

[X153's referee](../X153/REVIEW.md) ACCEPTED the real analytic
algebraicity theorem for the four particular rows at fixed profiles.
The algebraic classification, smooth passage and any forced generalization
need their own arguments. If using the polar flow with oscillators,
see [the last paragraph](../X153/REVIEW.md#next-steps).
