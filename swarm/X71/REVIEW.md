Last updated 2026-12-02 21:15 by the referee of the brief writer's first test (Claude Opus 5.5)

# X71 review: the first test of "the pressure hierarchy to its first overdetermined level" (not launched)

Scope. The brief writer's first test and recommendation in `BRIEF_NOTES.md` (no `BRIEF.md`). The lane as posed:
`rounds/R14/strategy/fable.md` P3. Read: `BRIEF_NOTES.md`, `brief/sep_p.py` and both outputs, fable's P3,
`swarm/X28/higher_order_reduction.md` (H5)-(H6), the graph facts 5b666e97, e9ddaa30, 1c5c866f (`swarm/sw facts show`).

Rerun on cores 12-15: `swarm/sw run X71 swarm/X71/review/sep_p.py 3` (1 s), output `review/rerun_sep_p_order3.txt`,
identical to `brief/sep_p_order3.txt`. The order-4 run of the notes was killed at 2 GB; it is unfinished and not
used.

## Verdicts

1. **Order convention: X28/M23 order n = M126 level n + 1.** ACCEPTED (bookkeeping; it agrees with the graph's
   "fifth order (= level 6)" in 1c5c866f).
2. **Count: cumulative free functions +2, +1, -1, -4, -8 at levels 2-6; the first overdetermined level is 4, as in
   vacuum.** Accepted in outline, as bookkeeping. It is X28's (H6) (n - 1 scalar conditions at order n, f_n
   determined), which X28 states with pressure on the particular beta branch (5b666e97, accepted in outline). The
   vacuum version is already in the graph (5b666e97, note: X8's count +1, -1, -4 at orders 2-4, "bookkeeping, not an
   independence proof"); the same caveat applies.
3. **Constants: 11 through level 4 in M23's normalisation (8 vacuum ones and I2, pp, I4).** ACCEPTED as a reading of
   the engine's output: the order-3 conditions contain exactly b20, b11, b02, c30, c21, c12, c03, j2, I2, pp, I4
   (rerun). "About one profile constant per level" beyond that is heuristic.
4. **At orders 2 and 3 the jet orders and separants of every condition and of f_2, f_3 equal the vacuum ones; the
   pressure parts have strictly lower jet order.** ACCEPTED (exact, M23's EngineP unchanged, rerun). Scope: X28's
   particular beta branch, M23's variables (P, T), orders <= 3.
5. **Hence levels <= 4 with pressure are a flow on M23's 7 numbers inside one hypersurface, with 11 constants.**
   Heuristic (the notes say so): equal separants make M23 Thm 3's elimination plausible; it was not run.
6. **Lemma 4.2 survives with pressure** (hand sketch). CLAIM: the sketch is not written down. Its Garren-Boozer form
   is X28's (H6) (f_n algebraic, pressure only in sources), accepted in outline, on the particular beta branch.
7. **Level 4 is not rigid with pressure: M23's non-Killing families pass it and die at level 6.** ACCEPTED (from the
   graph: e9ddaa30 ACCEPTED, 1c5c866f; the class has non-constant curvature, so it is not Killing).
8. **The stellarator-symmetric members of M23's class need c03 = 0.** CLAIM, unchecked (the notes say "to be
   checked").

## Errors and overstatements

None in the notes. One precision the notes omit, relevant to their proposal: in the rerun output the P- and T-separants of
every condition (the ODEs of orders 2, 3 and c2), and of f_3, are P0 resp. T0 times a common factor (e.g. (8/3) P0 and
(8/3) T0 for the order-2 ODE; (2/3) nui^2 k0 (k1 - k0 P0) times P0 resp. T0 for the order-3 ODE). So the reduced flow
obtained by solving for the top jets is singular on the zero-quadrupole set P0 = T0 = 0 (besides k0 = 0 and
k1 = k0 P0), which is where M23 Thm 6's class lives (M126 Thm 6's Q = 0 in M126's variables). See `swarm/M133/REVIEW.md`, "Alternative route".

## Relation to the graph

Verdict 4 is new evidence for 5b666e97's pressure extension. Proposed note on 5b666e97:

> With pressure (particular beta branch), at orders 2 and 3 (M126 levels 3, 4) every condition and the free
> functions f_2, f_3 have the vacuum jet orders and the vacuum separants, and the pressure terms have strictly lower
> jet order; the order-3 conditions carry 11 constants (b20, b11, b02, c30, c21, c12, c03, j2, I2, pp, I4). Exact
> (M23's EngineP), one engine; refereed first test of X71 (`swarm/X71/brief/sep_p.py`, `sep_p_order3.txt`;
> `swarm/X71/REVIEW.md` verdicts 3-4). The separants of the conditions vanish on P0 = T0 = 0: the reduced flow is
> singular on the zero-quadrupole set, where M23 Thm 6's class lies.

Verdict 2 adds nothing beyond the existing count note. Verdicts 5, 6, 8 are not ready for the graph.

## Does the test stop the lane?

Yes. The lane asked three questions; two are answered by accepted material (X28's (H6), the count) plus the exact
separant check, and the third (Lemma 4.2) by X28 in outline. What a lane would add is the explicit reduced system in
M126's variables. Fable's P3 already said that success "proves nothing about existence"; it was meant as the entry
ticket for transferring P1 (argument at infinity) and P2 (census) to pressure. P1 is dropped (X68). For P2 the reduced
system is only an input, and it belongs in that lane's gate (the notes estimate an hour with M23's engine). The drop
stands; it removes no route that is not covered by the census proposal.

## Alternative route

The notes point to the symmetric pressure census at level 4 (`swarm/M133/BRIEF_NOTES.md`); my comments on it are in
`swarm/M133/REVIEW.md`. In short: worth doing after M132's census is refereed, but M23's class lies on the reduced
flow's singular set, so it is not a positive control for a census on a chart with Q != 0. Only X31's H = 0 component
(outside zero quadrupole) can be one, if it has stellarator-symmetric members.

**Verdict: first test reproduced; separants ACCEPTED (exact), count accepted in outline, the reduction to a
7-number flow heuristic. Drop stands.**
