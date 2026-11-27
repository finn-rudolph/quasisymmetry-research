Last updated 2026-11-27 18:51 by the batched short referee of R12 (Claude Opus 5.5)

# Review of M93's prior-art check (the lift of W11ALL to characteristic 0), short referee

Batched short referee (`rules/ORCH.md`, "A lane's life" 2), with M107, M108, X43's check and M109. Read:
`PRIOR_ART.md`, `MISSION.md`, `prior/` (scripts and logs), the M93/GATE rows of `rounds/R11/JOBS.md` and
`rounds/R12/JOBS.md`, facts cec55bc5, 2e47fe33, 029cccaf, 0ff527cf. Reruns: `review/ref_reruns.txt` (cores 0-3).
No Stacks citations in the files (`swarm/sw stacks check`: none found).

## Verdicts

1. **Framing** (Sec. 1): W11ALL's `[1]` is a statement in F_p[h0^+-1, g0^+-1, s0^+-1][5 unknowns]; a counterexample over
   Q-bar must be non-integral or have a non-unit parameter at every place above p; every stratum must close at 65521;
   (T2) needs characteristic-0 data; the statement to lift is on the torus (s0 = 0 carries L). **Accepted in outline.**
   The argument is right (pivots c h0^a g0^b s0^c with c a p-unit; standard spreading out). Sec. 3 item 2 (a UNIT on
   the torus makes (T1) automatic in every chart, tau in rad(Ibar)) is right.
2. **The boundary at jet infinity is never empty** (57781 weightings at a point of the calibration line, 7501 at a
   three-parameter point; best P(1; 2,1,3,2,2)). **CLAIM** (mod 65521, one engine pair, sample points). Not rerun.
3. **(T1f) orders on the calibration line, family form: charts nr3, s1v, nr2, ni2, ni3 of orders 1, 3, 3, 3, 8 with
   D = 1.** **CLAIM** (mod 65521). Rerun: the ni3 vertex, 571 elements, order 8, identical.
4. **Parameter edges at finite core coordinates: s0, h0, g0 -> 0 of orders 8, 4, 3; single parameters at infinity
   empty.** **CLAIM** (one random line per edge). Not rerun.
5. **Three-parameter units:** the order-1 chart nr3 has a 24-element basis and tau in Jbar + tau^2 (D = 1 on the whole
   torus; rerun: identical hash and basis, 11.6 s); every order >= 3 unit was unfinished at 3.5 GB. **CLAIM** for the
   first; the second is an unfinished run, correctly reported as such.
6. **The gate (cluster, after the check; job logs, no cluster-result check):** chart nr2 at order 3 answered in 74 s
   at 5.2 GB (122 elements, tau^3 first; at zg^4 212 elements in 56 s); the g0-edge unit (order 3) out of memory at
   128 G, at 380 G (plain) and at 128 G (zg^4); the ni3 vertex (order 8) at 128 G, 192 G (zg^4) and 380 G (plain,
   after 20 h 46); the s0-edge (order 8) at 128 G and 192 G (zg^4), its plain 380 G rerun 30644422 still
   running. By the check's own reading: the order-8 vertex and the g0-edge do not fit a node in M60's core coordinates.
   The workstation cap was no predictor (nr2 failed 3.5 GB locally, took 5.2 GB on a node).
7. **Price and recommendation** (about 5 % for the full lift; gate first, then a pricing lane; the line lift as the
   exact alternative). **Heuristic; the recommendation was sound and followed:** the gate ran, no lift lane was
   launched, and the g0-edge was taken pointwise instead (X45, X48, X51: K93).

## Errors and overstatements

1. Sec. 3 item 3: "(T2) ... can fail at 65521 only through a genuine counterexample reducing there, or an accident of
   that prime". (T2) is sufficient, not necessary (X50, 029cccaf): a failed (T2) can also be removable p-torsion. Minor.
2. Sec. 0 item 3, Sec. 4: "every unit of order >= 3 tested exceeds 3.5 GB" is true, but it was read as a sign of node
   size; the gate's nr2 unit took 5.2 GB. Minor.
No error affects the recommendation.

## Graph changes

- 0ff527cf "(AX)(i) at stage 11 on h0 g0 s0 != 0 (M88)": `missing` gains the stratum the list lacked, jet infinity
  over the parameter torus (M93's five charts; (T1f) mod p only for nr3 and nr2; ni3's order-8 unit out of memory at
  380 G; no (T2f)). `swarm/sw facts check` passes.

## Knowledge changes

- `attempts.md`, (AX)(i): new line for M93 (check and gate).
- K84 (`methods.md`): Scope gains the three-parameter sizes of (i)'s lift (verdicts 3, 5, 6); evidence line.
- `review_log.md`: section "Batched short referee (R12)".

## Ideas and unexplained observations

The check's leads stay in `PRIOR_ART.md` (`rules/ORCH.md`, "A lane's life" 2): a weighted blow-up of the ni3 vertex
(Lemma V') to lower its order 8; the line lift on (3, 2t - 7, 2 + 11t) (about 12-15 units, seconds each mod p).
R12 I117 (core poles of (AX)(i), U47) is where jet infinity of (i) now sits; its state names this review.

## Open ends

- M93/GATE s0-edge plain at 380 G (30644422) running; a cluster-result check only if it answers (a basis, priced).
- The jet-infinity stratum of (i)'s lift (0ff527cf `missing`): no route chosen; the pointwise route (K93) has not
  been tried at x-infinity.
