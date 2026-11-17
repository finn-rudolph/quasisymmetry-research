# M38: a real search for stage-10 jets with strain at generic points (the general case, far from symmetry)

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M38. Your cores are 6-9
(`swarm/sw run M38 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-9` and a `timeout`; msolve and
Singular never under `ulimit -v` (they hang): RSS watchdog as in `swarm/M27/msrun.sh`). **Memory: at most 3 GB per process,
one heavy process at a time.** Large computations go to the MIT cluster: a standalone job in `swarm/M38/cluster/` with a
README and an ASK line on the bulletin; the orchestrator submits it. msolve caveats (`swarm/ORCH/HANDOFF.md`, cluster facts):
reduce coefficients mod p, every coefficient first in its monomial, no parentheses.

Other lanes now: M35 (pressure) is paused; M37 (the axis-point statement (AXG_10) by structure) has ended, its cluster
jobs TS10e/TS10h are queued. No other lane works on generic points.

## Read

`reports/guide.tex` (Section 3.3 "The general case far from symmetry", Section 4 (jets, Definition 4.1, Prop. 4.2, the count
table), Question 5 of Section 7); `swarm/M36/result.md`, `theorem.md`, `NOTES.md` (its coefficient-space engine
`jetsys.py`, `jetlib.py`: staged Gauss-Newton, tangent spaces, random walks, monodromy; its Krawczyk certificate
`cert9.py`; and its LESSON: a naive count predicted that non-symmetric stage-9 jets at axis points do not exist over generic
second jets, yet a whole real 3-fold of them exists, invisible to random second-jet slices) and the M36 referee section near
the end of `swarm/ORCH/referee_round3.md`; for the generic-point problem: `swarm/M21/result.md` (strain form, the stage-10
core on U, the A63 / M33 exports), `swarm/X12/result.md` (interval-arithmetic non-extension near X3's point),
`swarm/X13/result.md` (exact exclusion of one 3-jet; the full stage-10 models), `swarm/M18/theorem.md` (normal forms on U;
Lemma 3: no non-trivial isometry fixes a jet in U), `swarm/X15/theorem.md` (rigidity near regular symmetric jets),
`swarm/M28/result.md` Sec. 1; and the failed exact runs of the former cluster lane K1: `git show
origin/cluster-K1:swarm/K1/NOTES.md` (read-only; every exact stage-10 run at one second jet ran out of memory at 380 GB).

## The question

Guide Question 5, first decisive instance: **is there a real stage-10 jet (chi, u) of the vacuum system E at a point of the
rank-two set U (generic point: dF and dG independent) whose strain S_u(0) is non-zero?** Then stage 11, 12. The counts say
non-symmetric jets should stop at stage 10 or 11 and they provably exist through stage 9; near regular symmetric jets the
answer is no (X15); exact elimination at a single second jet never finished. M36 showed that counts can hide real
components; a direct REAL search, with certification of whatever it finds, is what has not been tried.

## Suggested route

1. **Engine at generic points.** Adapt M36's coefficient-space engine to a normal form at a generic point of U (M18 / M21
   normal forms; the gauge group; which second-jet parameters remain). Validate: stage-9 jets with strain exist (known);
   reproduce a known stage-9 jet (X3 / X12 / X13 points) and the counts of the guide's table.
2. **Search.** Staged Gauss-Newton / Levenberg-Marquardt from many starts (random real and complex; near the symmetric
   family with a small non-symmetric perturbation; near the known stage-9 points; along curves where the stage-10
   defect is small), minimising the stage-10 residual with S(0) != 0 held away from zero (normalisation, e.g. |S| = 1 by
   the dilation). Record the distribution of the minimal defects (a near-miss map) and, at near misses, which stage-10
   equations fail and how the defect scales.
3. **If a real stage-10 jet with strain is found:** certify it (Krawczyk in ball arithmetic as in `cert9.py`, with guide
   Prop. 4.2 checked at that normal form), push it to stages 11 and 12, and post it at once. That would be a first-order
   finding: a candidate germ for a non-symmetric quasisymmetric vacuum field. A real jet at every stage would not yet be a
   field (formal solutions; convergence; nested tori), so say exactly what is shown.
4. **If none is found:** the evidence (how many starts, which regions, smallest defects, any structure in the near
   misses: a lower bound of the defect away from the symmetric family?) and a reason, if you see one. A certified lower
   bound of the stage-10 defect on a compact piece of the stage-9 set (interval arithmetic) would be a rigorous local
   exclusion like X12's, on a larger region.
5. Optional, if cheap: the same search at stage 11 with pressure (X24 / X33 models), only after the vacuum search.

Whatever is decided only numerically or mod p is a CLAIM; a certified computation (ball arithmetic, exact identity) or a
hand proof is needed for LEMMA. Final: `swarm/M38/result.md` (each claim with its evidence level), `swarm/M38/theorem.md`,
`swarm/M38/NOTES.md` (status line at top). Jets are not fields: say so where it matters.
