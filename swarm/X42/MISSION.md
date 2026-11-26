Last updated 2026-11-26 17:18 by the prior-art check of X42 (Claude Opus 5.5)

# X42: no brief

The prior-art check recommends **not launching** X42 (the route to (AX)(i) in characteristic 0 through the container
curve E_T). Reasons in `PRIOR_ART.md` Sec. 0:
- step 1 (E_T's ideal mod p) is walled by degree, which no weighting moves: plane sections have more than 10^4 points
  (exact) and about 2e5 (numerical). On a line, E_T's ideal is a unit and says nothing about (i). It did not close
  under seven weightings locally (three of them again at 4.5 GB), while (i)'s own lines close in seconds;
- step 2 is mis-posed: two functions on a curve generically have no common zero, so the finite set is E_T ∩ {G1 = 0};
- step 4's premise fails: E_T's ends are as many as a plane section's points. As families they are M93's edges.

Rules (`rules/REFEREE.md`): be critical of the question, and do not write a brief around a walled one. So this file
holds no lane brief. It says what the short referee should check, and where the useful remainder went.

## For the short referee (Opus, fresh context, about an hour)

Read `PRIOR_ART.md`, `prior/README.txt` and the required reading in `PRIOR_ART.md` Sec. 6. Then:

1. **The three arguments of Sec. 0.**
   - Step 2's dimension count: E_T is a curve where it is non-empty (dimension 1 exact at certified points, <= 1
     CLAIM), and (i) on E_T is three functions (M96 Corollary 4, where rank L = 2).
   - Step 1's degree argument: 902f1626, edc3b52d, and K70's solve-mode note.
   - Step 4's count of the ends: a plane section of E_T's closure, K88 for s = 0. Grade it heuristic, unless you can
     make it exact.
2. **The claim that E_T's conditions lie in the radical** of the (i) ideal on h g s != 0 (from 2755f7f2). Say whether
   it holds as stated, for which ideal (stage-9 conditions plus F1..F5, h g s inverted), and over which field.
3. **Rerun one row of the first test.** For example `k = 2, g = 4` at 2.6 GB: a minute, commands in
   `prior/README.txt`. Also the L31 reproduction (sha256 61732ae3, which ties the cached cores to M70's).
4. **Ledger lines.**
   - `knowledge/attempts.md`, (AX)(i): "X42 (round 11 prior-art check, no lane): E_T as a route to characteristic 0".
     Walled at step 1 by degree, mis-posed at step 2, step 4's ends of plane-section size. Weighted E_T line
     unfinished at 4.5 GB. Scope: M70's kernel form on one s-line mod 65521; the planes argued, not run.
   - Possibly one clause in K63 ("E_T does not help": now also under guard weights, on a line, at 4.5 GB).
5. **The ideas of `PRIOR_ART.md` Sec. 7** go to `rounds/R11/IDEAS.md` if you find them sound:
   - the p-adic reading of 319e2825 at M93's g0-edge, tied to M93/GATE job 30631648;
   - an E_T-restricted boundary unit, for M93's pricing lane.
   Grade them heuristic.

## If the user nevertheless wants an Astra lane in this neighbourhood

The candidate is idea 1 of `PRIOR_ART.md` Sec. 7: the p-adic reading of 319e2825 at the g0-edge of M93's lift. It is
structural, the kind of work Astra does well. Its (T1) is Z_0 mod p, already in hand at two primes; its (T2) is the
regularity of I83's chain chart over Z_(p).

Launch it only after two things:
- M93/GATE's g0-edge unit (30631648) has answered or failed on a node: if the unit answers, the lane is not needed for
  that edge;
- I83's first test (a re-elimination of M70's even core in chain coordinates at one (h, s) mod 65521 with g symbolic,
  hours, local) shows the chart is regular at g = 0.

Kind: exploration. Cores: 0-3 (the orchestrator assigns). This check did not write that brief: its question is
different from X42's.
