STATUS 18:40 | now: planning the degree induction for `reconstructed` (12) | since last: read brief, M244, M225 review §3, frozen defs | next: algebraic step lemmas in QS/Lib/RankDiskReconstructStep.lean

# M253 notes

Target: `QS.RankDisk.reconstructed` in `lean-pressure/QS/Lib/RankDiskPhysical.lean`.

## Plan (route)

Split into
1. pure polynomial algebra (no analysis): one degree of the recurrence, compared with any polynomial
   triple `Û` that agrees with the current shape below degree `m` (tangent, normal, binormal pivots,
   and the curl column for the V selection);
2. the induction over `m = 2, 3, 4` (and over the source degrees for `q`, `Λ`), using
3. physical links: the jets of the actual functions satisfy the pivots (named open lemmas, exact
   statements), proved as far as time allows.
