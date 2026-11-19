Last updated 2026-11-18 21:27 by the orchestrator (Claude Opus 5.5)

# M42: exact partial theorems for (AX)(i) and (ii-a): generic validity and the tangent cone (round 8)

You are lane M42 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K6, K8, K20, K23, K33, K40), `PRIOR_ART.md` in this directory, and the round-8
panel: `rounds/R8/panel/DOSSIER.md` and the answers `answer_fable.md` (approach 3 and facts F1-F3), `answer_opus.md`
(approach 5).

## Question

Nothing about (AX)(i) or (ii-a) is proved for an open set of parameters. Two exact statements look within reach and
would be the first unconditional results there:
(A) Generic validity over Q (Fable approach 3): "(i) holds for all (h0, g0, s0) off a proper algebraic subset" follows
    from one exact slice (exists: (1, -2, 3/2)) and one lemma: the generic degree of the stage-9 cover is 536 (no
    sheet at infinity over that slice). The BKK bound is 628; the 92 missing roots should sit on faces of the Newton
    polytopes (Fable: facets A = (2,3,2,3,2), B = (2,4,1,3,2) on (s1, s2, nr2, nr3, ni2)). Same for (ii-a) with 338.
    Consequence: Theorem 1 for all fields whose crossing data avoid a proper (not explicit) algebraic set.
(B) The tangent cone along the symmetric family (Opus approach 5): in the adapted variables the symmetric jets form the
    linear space L = {s_j = n_j = 0}, a_n free. The linear part J of the stage-10 conditions in (s0, s_j, nr_j, ni_j)
    along L is a matrix over Q[h0, g0, a_n]; where J has full column rank no non-symmetric jet is near L. Compute J, its
    degeneracy set Sigma, and prove the local statement exactly; relate J to Lemma F's indicial table at j = 0, 1
    (level 5).

## What to do (revised after `PRIOR_ART.md`: (A) for part (i) first, time-boxed; (B) a side item)

1. (A) for part (i), the main task. What must be proved: an UPPER bound, the generic fibre of the stage-9 cover over the
   algebraic closure of Q(h0, g0, s0) is finite with at most 536 points (slices and lines only give "at least 536",
   which proves nothing here). Together with an exact slice IN THE SAME SYSTEM (an exact rational univariate
   representation at p0 = (1, -2, 3/2): 536 simple points, the stage-10 conditions non-zero at each; X29's certificate is
   in another model) this gives "(i) holds off a proper algebraic subset", exact over Q.
2. The 92 roots lost against the BKK bound 628 are not countable face by face: the checker found no facial roots on
   Fable's facet A and a whole CURVE of facial roots on facet B (at p0 and at (3, 5, 7)): an excess-intersection
   problem. Treat it as such (e.g. a toric or weighted compactification adapted to that curve, or a Bernstein-type count
   for the specialised system), or find another route to the upper bound (for instance a degree bound through a
   triangular / RUR description that is uniform over an open set). If none works within about half of your budget,
   stop (A) and say exactly where it failed.
3. Phase 2, only after (i): (ii-a) is NOT "the same with 338": it has no exact slice yet, a 5-dimensional symmetric
   component, and sheets that fall into L at the slice are lost. Note that Theorem 1 off a proper algebraic set needs
   both (i) and (ii-a) generically.
4. (B), side item, at most 2 hours: the linear part J along L. The checker found J of full column rank already at stage
   9 at generic points (nine slices, random a), so (B) is correct but only local (it says nothing about the far sheets
   and does not explain why stage 10 is needed). If you do it, define Sigma up to the top-level tails (otherwise the
   plane h0 = 0 falls into Sigma) and post Sigma for lane M41.
5. Certificates checked by two independent scripts; KNOWLEDGE K40: at least one check off `qslib`.

## Deliverable and stop

`swarm/M42/theorem.md` (statement (A), and (B) if done, with proofs and certificates), `result.md`. Stop when (A)
for (i) is proved or shown to fail (say where), after phase 2 if (A) succeeded, or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 8-11; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only
through `qslib.msolve` or `swarm/sw run`. Cluster requests as in `rules/LANE.md` if needed.
