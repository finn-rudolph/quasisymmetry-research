Last updated 2026-11-26 21:21 by the prior-art check of M106 (Claude Opus 5.5)

# M106: Route D for (AX0)(i) (R11 I96): no lane proposed

**The prior-art check answered the question, so this file is not a brief.** Read `PRIOR_ART.md`: Sec. 0 has the
result, Sec. 7 the referee's checklist, Sec. 11 the recommendation.

## What the check found

M48's model-J chart AN of (AX0)(i), with (h, s, g_1) all symbolic, is the input C10SYM ran: no answer at 84000 s on
32 cores. Weighted by Kummer substitution it gives `[1]` on the workstation:
- weights: unknowns (k3v1, k3v3, k4v4) -> (3, 2, 4), guard zg0 -> zg0^16;
- msolve master, `-g 2 -l 44 -m 300`, 4 threads;
- 65521: 206 s, 4.07 GB; 65519: 213 s, 4.08 GB.

Chart B (M48, both primes) gives `[1]` in 13 s in the same weighting. With M48's h = 0 run, this decides (AX0)(i) at
stage 10 mod 65521 and 65519 in model J, for all (h, s, g_1) with s g_1 != 0. It is a CLAIM and not yet refereed.

What it adds against M97's route: no kappa_6 identity, no model matching, and two engines on the whole statement.

What it does not touch: Z_0, 319e2825's open strata, and characteristic 0.

## What is proposed instead of a lane

1. **A short referee of this check** (Opus, fresh context; `rules/REFEREE.md`, "A prior-art check that launched no
   lane"; about an hour; cores 0-3).
   - Rerun at both primes on the committed qslib: about 4 min and 4.1 GB per prime with `SW_MEM_GB=5`.
   - Check the hashes, the Kummer files and the answers.
   - Check the cover (charts AN and B on the same E0 and Q; h = 0 from M48 #6).
   - Make the graph and knowledge changes listed in `PRIOR_ART.md` Sec. 11 and Sec. 8.
2. **No cluster job is needed.** One optional twin (a second weighting, zg0^8, both primes, minutes at 32-64 GB):
   `PRIOR_ART.md` Sec. 7 item 2, with its hashes.
3. **The question that is left: (AX0)(i) over Q**, Theorem A0's only gap. It is a new question for the user. A
   candidate target or exploration lane on Opus or Fable; first-test sketch in `PRIOR_ART.md` Sec. 9. It is not
   briefed here.

Kind, model and cores, had a lane been launched: a target lane on Opus (a pipeline), cores 0-3. Not needed: the
deliverable such a lane would have had is in hand.
