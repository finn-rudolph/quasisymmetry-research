Last updated 2026-12-02 21:15 by the referee of the brief writer's first test (Claude Opus 5.5)

# M133 review: the first test of "bring Theorem A_p to where Theorem 1 is" (not launched)

Scope. The brief writer's first test and recommendation in `BRIEF_NOTES.md` (no `BRIEF.md`). The lane as posed:
`rounds/R14/strategy/opus.md` P2, three items: (1) the footing of Theorem A_p to ACCEPTED; (2) the stage-11/12
obstructions with free profile tails over the whole domain; (3) a feasibility estimate for one full-domain mod-p run
of (AX_p). Read: `BRIEF_NOTES.md`, `brief/strata_extra.py` and its eight outputs, `swarm/M100/pcounts.py` (strata,
coordinate bookkeeping), M100's run files for the generic strata, the M47 rows of `rounds/R8/JOBS.md` (G4, G4G, I11),
`swarm/M134/REVIEW.md` (verdict list), the graph facts 190c9e49, 028c727c.

Reruns on cores 12-15 (`SW_THREADS=1 swarm/sw run M133 swarm/M133/review/strata_extra.py 65521 12 <stratum> <seed>`,
26 s each), outputs in `review/`:

| stratum, seed | output | result |
|---|---|---|
| (i) on a_1 = 0 (`ell1`), 3 | `rerun_pr_i_ell1_65521_s3.txt` | identical to `brief/pr_i_ell1_65521.txt` |
| (i) on 80 h^ + 3 g0 = 0 (`g80`), 3 | `rerun_pr_i_g80_65521_s3.txt` | identical to `brief/pr_i_g80_65521.txt` |
| (i) generic (control), 1 | `rerun_pr_i_gen_65521_s1.txt` | identical to `swarm/M100/runs/pr_i_gen_65521.txt` (so the code has not changed since M100) |

## Verdicts

1. **The footing (item 1): the gap in M35's verdict 2 is an unchecked computation (the Cartesian identity with all
   jets symbolic); A_p's proof uses M35 Prop. 1 at every level up to the stage, so either restate (AX_p) through the
   PDE or audit `pline.py`; M26's two transfers (tex l. 1768, 1777) are routine but unwritten.** ACCEPTED as a
   reading, and **superseded**: M134 did exactly this (engine audit = route (b), the symbolic Cartesian identity at
   levels 4-8, the two transfers in `m26_transfers.md`), and Theorem A_p [190c9e49] is ACCEPTED (M134 REVIEW, verdicts
   7, 10, 13).
2. **The records of past (AX_p) runs.** ACCEPTED (checked against `rounds/R8/JOBS.md`): G4 (four parameters, stage
   10): (ii-b) s1 UNIT at both primes, chart nr3 (br_chart) and chart B NO ANSWER at 31-57 GB, F4 degree 16; G4G: 9 of
   12 guard-locus targets UNIT, 3 NO ANSWER; I11s, I11c (stage 11, single lines): NO ANSWER at 20,000 s, 103 and
   36 GB. I did not check the (h^, g0)-plane and h^ = 0 rows.
3. **A full-domain mod-p run of (AX_p) at stage 11 is beyond the cluster.** Heuristic, and well founded: single lines
   at stage 11 did not finish (verdict 2), while the vacuum full domain needed 161 GiB and 14-27 h against 2 s for a
   line.
4. **Counts on new strata: no drop of the stage-11 or stage-12 obstruction on a_1 = 0 (boundary of (i)'s elliptic
   region), on g0 = 4 h^ (boundary of (ii)'s, for (ii-a), chart B, (ii-b)), and on 80 h^ + 3 g0 = 0.** CLAIM (mod p at
   random points of each stratum, one engine, as M100), reproduced. Against M100's generic counts, R - r_c is equal
   or larger and R - r_P is larger by the missing parameter direction: (i) 11/22 -> 11/23 (ell1) and 11/22 (g80);
   (ii-a) 12/23 -> 12/23; chart B 13/24 -> 13/24; (ii-b) 14/25 -> 14/25.
5. **Such counts cannot locate an exceptional set, since they never sample the solution variety.** ACCEPTED: the
   Jacobian is taken at random points of the coordinate space, not on the variety.

A side observation in the outputs (CLAIM, two primes and two seeds, `pr_i_ell1_*.txt`): on a_1 = 0 the profile tails
p_k, l_k first occur one stage later than generically (stages 7, 9, 11 instead of 6, 8, 10, 12): their columns vanish
at the entry stage. So their entry coefficient carries the factor a_1, the elliptic boundary.

## Errors and overstatements

None. Two remarks on the proposal at the end of the notes (below).

## Relation to the graph

Proposed note on 028c727c ((AX_p) expected-dimension count):

> Strata a_1 = g0/2 - 2 h^ + 2 s0 = 0 (part (i)), g0 = 4 h^ ((ii-a), chart B, (ii-b)) and 80 h^ + 3 g0 = 0 ((i),
> (ii-a)): R - r_c at stages 11 and 12 is the generic value or one more; no drop (CLAIM: mod p at a random point of
> the stratum, 65521 and for (i)/(ii-a) also 32003; M100's pcounts.py through `swarm/M133/brief/strata_extra.py`;
> refereed first test, `swarm/M133/REVIEW.md` verdict 4). On a_1 = 0 the profile tails enter one stage later than
> generically.

Nothing else is new: verdicts 1-3 restate records that are in the graph (190c9e49, 5120c321's parts).

## Does the test stop the lane?

Yes. Item 1 is done (M134). Item 2 was measured by M100 and X46 [58720bc9], and the new strata add no drop. Item 3 is
answered no by the records. The lane as posed has nothing left; the one hard place the notes name, h^ = 0 at stage 11
((ii-a) undecided there), is a computation the records show to be out of reach in the present formulation. The drop
stands.

## Alternative route (the notes' proposal for both pressure slots)

The stellarator-symmetric pressure class near the axis, at all constants, by an F_p census of the level-4 system. I
agree it is the right kind of question after P* (a census with the constants free found the exceptional point that
sampling missed), with two corrections to its premise:
- **M23's class is not a positive control for a census on a chart with Q != 0.** It is the zero-quadrupole class
  (P = T = 0; M126's Q = 0). In the rerun of X71's separants (`swarm/X71/REVIEW.md`, Errors) every condition's top-jet
  separants are P0 resp. T0 times a common factor, so the reduced flow is singular exactly there. M128's and M132's
  census charts need Q != 0 at a symmetry point. The only candidate control is X31's H = 0 component (outside zero
  quadrupole), and whether it has stellarator-symmetric members is not known. The zero-quadrupole class needs its own
  chart (with pressure, M126 Thm 6 fails, so Q = 0 is not excluded).
- **The level-4 question with pressure is "Killing, the known families, or new"**, and the known families die only at
  level 6 [1c5c866f]. So a survivor at level 4 would need levels 5 and 6 before it means anything. The census filter
  should include level 5 from the start if its cost allows (as M132 Next steps 3 proposes in vacuum).
- The cost estimate (10-11 census dimensions, 200-2000 times M132's 3-min vacuum census at p = 13) is heuristic; at
  the upper end it is about 100 core-hours, a cluster job.

**Verdict: first test reproduced; records and counts confirmed (counts CLAIM); item 1 superseded by M134. Drop
stands.**
