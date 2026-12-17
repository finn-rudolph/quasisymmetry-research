# Ordinary divergent check at 256 GiB

ORCH reported that job 33408938 at `1f4912d3bbba0e0fe65259103fe21701583145fb` reached approximately 256 GiB with paging from about 09:00 EST. This is observed job usage. No final accounting or individual process peak has been supplied. The target is a single module with two kernel proofs. The earlier failure at the default heartbeat limit concerned only the joint four-row calculation.

Try a balanced row sum before requesting more memory. The original code builds a right-associated sum over packed input terms. A merge repeatedly traverses a growing polynomial. Even the scalar coefficient of a monomial is multiplied via a full convolution with a constant series. The calculation combines all orders, the substitutions and the elimination in one kernel proof. These row expansions are a plausible source of large retained intermediates. We have no per-stage memory profile.

The easy change is to evaluate the shifted scalar multiple directly and use the existing balanced `Packed.collect`. This preserves all four inputs, guards, order limits, projections and final elimination. The running version remains pinned for fallback.
