Last updated 2026-11-27 18:55 by the batched short referee of R12 (Claude Opus 5.5)

# Review of M107's prior-art check ((AX0)(i) over Q, R11 I101), short referee

Batched short referee (`rules/ORCH.md`, "A lane's life" 2), with M93, M108, X43's check and M109. The check launched
X47, whose referee already checked the check's exact pieces (`swarm/X47/REVIEW.md` verdicts 3-5, fact d4dedf66).
Read: `PRIOR_ART.md`, `MISSION.md`, `prior/` (scripts, logs), facts ea4faafd, d4dedf66, 23824c47, 6957894c. Rerun:
`review/ref_reruns.txt` (cores 0-3 under M93's ID: M107's block 4-7 was X58's). No Stacks citations in the files.

## Verdicts

1. **T1, the model-J core over Q** (17 rows, 18 pivots c s, c h, c s g1, c h s g1; denominators from 2, 3, 5, 7, 13,
   37, 151; equal to M48's mod-65521 rows as a set). **ACCEPTED** as a construction: X47 REVIEW verdict 3 rebuilt it
   (sha256 a8059a6b) and compared it mod p; the same file is M108's input.
2. **T7, jet infinity over the parameter torus closed exactly at 65521** (weights (5, 1, 4), two empty charts, the
   k3v3 chart: tau^5 in Ibar + tau^6, 64-element basis over Q from 4 primes, Lemma G'' checked). **ACCEPTED (exact at
   65521)** through X47 REVIEW verdict 4, which reran these scripts; in d4dedf66.
3. **T8, the s-edge** (order 4, D = 1; 62-element basis over Q from 18-19 primes; Singular check unfinished at 1400 s).
   Correctly reported unfinished; X47 finished it: **ACCEPTED (exact at 65521)** through X47 REVIEW verdict 5.
4. **T2-T6, the boundary inventory mod 65521** (never-empty fibre boundary over 439 weights; edge orders h 6, s 4,
   g1 2; face dimensions; h = s = 0 kills every row; h-edge and corner units unfinished at 2 GB; the g1-edge's
   (T1f) fails with D = 1). **CLAIM** (one prime, sample points). Rerun of the g1-edge unit: identical (646 elements,
   g1^2 not in Jbar + g1^3). Consistent with later work: the g1-edge order is 3 on M108's C_V and C_13, and X47/X49
   stopped exactly at the faces and corners this table marks.
5. **T9, direct Groebner over Q:** one line `[1]` mod p in 3.8 s, unfinished over Q at 560 s; msolve's characteristic-0
   mode and Singular's modStd do not prove a `[1]` (their final tests are trivial for (1)). **Accepted** (the reasoning
   is right; the run is unfinished, not a result).
6. **The plane h = 0 is a separate piece over Q.** **Accepted**; X47 proved it (23824c47).
7. **Routes and odds** (lift 30-40 % for piece A, 60-75 % for h = 0, 25-30 % overall; K67 15-25 %; I92 10-25 %; direct
   under 3 %). **Heuristic.** Outcome: h = 0 proved; piece A off D(h, s) = 0 over Q by a Cramer circuit (route 2's
   family, not the lift); the lift closed the torus, s-, h- and rank-two g1-edge strata and stopped at the (h, s)
   corner, as Sec. 5 expected. The recommendation (launch) was sound.

## Errors and overstatements

1. Sec. 0 item 1 and Sec. 3 item 3 call T7 "closed" and "the first unit ... closed exactly"; it was exact but
   unrefereed then, as the text says elsewhere. Superseded by X47 REVIEW verdict 4. Minor.
No error found.

## Graph changes

None: T1, T7 and T8 are in d4dedf66 (X47 REVIEW verdicts 3-5); T2-T6 are pricing data, not statements.

## Knowledge changes

- `attempts.md`, (AX0)(i): new line for M107 (the check's inventory and the direct-over-Q run); X47's line unchanged.
- `review_log.md`: section "Batched short referee (R12)".

## Ideas and unexplained observations

None new: the open strata are in ea4faafd's `missing`; R12 I115, I117 and I119 carry the corner.

## Open ends

None from the check.
