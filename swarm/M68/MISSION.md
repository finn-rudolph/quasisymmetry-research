Last updated 2026-11-22 11:04 by the prior-art checker of M68 (Claude Opus 5.5)

# M68: the geometry of the stage-9 cover of (AX)(i): NOT LAUNCHED (recommendation)

Status: the prior-art check recommends not launching this lane (`PRIOR_ART.md`, "Recommendation"). The user decides.
Why, in three lines: the first test answered (1) (the monodromy group is S_536: no splitting, no blocks, no rational
sheet) and (2) to census level (U8 = an escape cone D of about 14 components, six of them planes, plus a branch
locus B of about one component); (3) is mis-posed (Z's container is π(E_T) from the odd sector, which is transverse to the
cover's ramification; U5 is not a monodromy question).

If the user wants a lane aimed at Z, the question is E_T (`PRIOR_ART.md`, last section). It needs its own prior-art
check before a brief is written; nothing below is that brief.

## Residual brief (only if the user launches the cover question anyway)

**Question.** Finish the picture of the stage-9 cover's degeneracy: (a) the escape cone D over Q: the equation of
every component (six planes are known: h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0, 5g0 = 12h0, 5g0 = 12s0; a seventh
plane-like component and about 7-8 components' worth of non-linear cone points are not identified), each with its drop
and the boundary point of P(1, B) its sheets go to (M42/M46's z5, z6, O*, C3, C4 or others); (b) why D is a cone: is
every escape decided by the quasi-homogeneous top forms (weights (3, 1, 4, 2, 3; 5, 5, 5), `prior/top_layers.txt`)?
(c) the branch locus B: its degree on a line, its components, its real part in D_ell (U14's folds); (d) the bad primes
29 and 41.

**What is known.** `PRIOR_ART.md` T1-T4 and `prior/`; M31 (`swarm/M31/theorem.md` l. 185-193), M42 (`result.md` rows
4-5, 10), M46 (`theorem.md` Prop. 4, Sec. 6; `result.md` Open 3, 5); M67's vdim samples; M69's `PRIOR_ART.md` (the
quadric cone is not in D or B).

**What is wanted.** A table of D's components (equation over Q, checked at two primes and at random points mod 65521,
drop, boundary point); a yes/no with evidence for (b); deg B on one line (or a lower bound) and the number of its
components; a sentence on 29 and 41.

**What we learn.** If it works: U8 and U10's "other drop planes" explained, censuses can skip D cheaply; nothing for
(i) or Z (`PRIOR_ART.md`, Reading 3). If it fails: the same, minus the table.

**Kind.** Measurement task, not an exploration lane. Model: Opus (max effort). Cores 4-7, 3 GB per process, at most
3 hours, no cluster.

**Required reading.** `PRIOR_ART.md` and `prior/`; the M42 and M46 sections above; K20, K31, K39, K54, K55 and the tool
pitfalls of `knowledge/INDEX.md`.

**Standards.** `rules/COMMON.md` and `rules/LANE.md`; every equation of a component checked at two primes and at
random points of a third (65521); msolve inputs through `qslib.msolve.write_input`; census statements are CLAIM.
