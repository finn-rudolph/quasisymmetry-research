STATUS 16:00 | now: complete | since last: project check passed, K5 proved, TCore has seven upstream obligations | next: referee review

The proof in `QS/Proofs/TCoreOfParts.lean` follows X105. Mathlib already has
`Cardinal.lt_natCast_add_one_iff`, which converts the strict bound at three directly into
the weak bound at two. The wrapper in `QS/Proofs/TCore.lean` applies the five frozen inputs.
The [result](result.md) and [check excerpt](check.txt) give the remaining dependencies.
