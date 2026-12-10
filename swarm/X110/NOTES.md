STATUS 15:58 | now: checking K5 | since last: both assigned proof modules built | next: full project check and dependency report

The proof in `QS/Proofs/TCoreOfParts.lean` follows X105. Mathlib already has
`Cardinal.lt_natCast_add_one_iff`, which converts the strict bound at three directly into
the weak bound at two. The wrapper in `QS/Proofs/TCore.lean` applies the five frozen inputs.
