Last updated 2026-11-19 10:18 by the orchestrator (Claude Opus 5.5)

# M54: (AX)(ii-b) on the line 16h0 + g0 = 0, exact over Q, with M53's line tool; time box 3 h (round 8)

You are lane M54 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Prior-art check: `swarm/M53/REVIEW.md` (an Opus
xhigh referee with full context, 19 Nov; its "Open ends" define this lane, so no separate check; the user asked for this
lane). Read also `swarm/M53/result.md` ("Method"), `theorem.md`, `cert_line.py`, `verify2_sing.py`, `order_probe.py`,
`mkline_m31.py`, `runs/m31LD.*`; M31 (`swarm/M31/theorem.md`, `result.md`, `REVIEW.md`: Theorem 1, the line
16h0 + g0 = 0, `lineD_system.json`, the lifts B, D and the LD cluster jobs); `rounds/R8/STATUS.md` row (AX)(ii-b);
`KNOWLEDGE.md` K23, K40, K57, K65.

## Question

(AX)(ii-b) is exact over Q for all (h0, g0) with g0 (16h0 + g0) != 0 at stage 9 (M31), and holds mod p everywhere. The
missing piece is the line 16h0 + g0 = 0: s1 = 0 there. M31's route (lift D, then the gcd of the targets D_D and D_B;
`GCD_IS_H0_POWER` closes the line up to a reduction certificate) is a cluster job (M31 LDvD2, 29623469, running ~7 h).
M53 measured that its line tool fits this line: `runs/m31LD.json` (M31's five LD polynomials + tt s1v - 1), support 907,
square 581, order degasc gives deg D 323 and about 80k rationals at one prime, about 10 min per order locally.
Task: an exact certificate over Q[h0] on this line, as an independent route whatever 29623469 returns.

## What to do

1. Check the input first: which guards M31's LD polynomials assume (M31 `theorem.md`), and `mkline_m31.py`'s string
   parser against M31's file (e.g. `verify2_sing.py` on a Singular parse of `lineD_system.json`). The line statement must
   be exactly (ii-b) on 16h0 + g0 = 0 at the stage M31 uses (say which), with the reduction from the full system to
   M31's five polynomials stated (M31's reduction certificate, or what replaces it).
2. Run M53's pipeline: `cert_line.py series ... --N 700 --primes 0:170`, recon, verify (flint), verify2 (Singular), a
   second column order chosen with `order_probe.py`, the gcd of the two denominators: a power of h0 (the guard) closes the
   line for h0 != 0; h0 = 0 with g0 = 0 is outside the hypothesis g0 != 0.
3. A negative control (fault injected, detected); content hashes in `theorem.md`; a script that reruns everything.
4. If 29623469 answers meanwhile, compare (the orchestrator posts it on the bulletin).

## Deliverable and stop

`swarm/M54/result.md`, `theorem.md`: (ii-b) on 16h0 + g0 = 0 exact over Q for all h0 off explicit points, or the
measured reason it fails. Stop after the steps, at a stop rule of K65 (degrees near N/2; gcd of two orders not a guard
power after three orders), after 3 h, or when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 4-7; 3 GB per run; one heavy run at a time. Delete
large series files after reconstruction (about 1 GB per link; the /tmp quota is shared). Singular hangs under
`ulimit -v 2000000`: test `swarm/sw run` with Singular first; if it hangs, run Singular with your own RSS-polling guard
(3 GB, kill by PID). Write only inside `swarm/M54/` (copy M53's tool). No cluster request expected.
