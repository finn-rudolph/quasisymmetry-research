Last updated 2026-11-18 21:07 by the orchestrator (Claude Opus 5.5)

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

## What to do

1. First hour: the facial systems of the five stage-9 polynomials for the facets named above at two slices (msolve,
   torus solutions with multiplicity): do they account for 92, independently of the slice? And `qexp.py --L 10 --s0 sym`
   (30 s) with the linear part along L extracted.
2. (A): prove the degree statement (or the weaker "degree >= 536" and what follows from it), then the generic theorem
   for (i) and for (ii-a), with every step exact; state precisely what "generic" means and that the exceptional set is
   not explicit.
3. (B): compute J and Sigma over Q (fraction-free elimination over Q[h0, g0, a]), prove the local theorem, and list
   Sigma as targets for lane M41 (post them).
4. Certificates checked by two independent scripts; KNOWLEDGE K40: at least one check off `qslib`.

## Deliverable and stop

`swarm/M42/theorem.md` (statements (A), (B) with proofs and certificates), `result.md`. Stop when both are proved or
one is shown to fail (say why), or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 8-11; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only
through `qslib.msolve` or `swarm/sw run`. Cluster requests as in `rules/LANE.md` if needed.
