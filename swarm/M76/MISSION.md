Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5)

# M76: the v_s0 = 0 half of J11 exactly: the five lines first, then the chart's exceptional set (I50, I49)

You are lane M76 (Claude, Opus, maximum effort). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Cores 4-7 (`swarm/.state/M76.cores`), 3 GB per process (`SW_MEM_GB` up to 6 for one run at a time). Kind:
**computational lane**, local, no cluster requests (describe any run that needs the cluster under Next steps).
**Time budget: 150 minutes**, ending at a checkpoint (`rules/LANE.md` item 7): then finish the current step, start no
new long run, write `result.md` with "Next steps" and stop; the orchestrator decides what follows.

Read `PRIOR_ART.md` first: its tests change the plan of the question as first posed.

## Working style

- Create `NOTES.md` at once with a status line; write results (file, evidence word) and dead ends into it as they
  come. `swarm/sw sync M76 <TAG> "<one line>"` after each notable result. A successor must be able to continue from
  `MISSION.md` and `NOTES.md` alone.
- Regenerable outputs (content-factor caches, msolve/Singular inputs, large logs) go into `swarm/M76/scratch/`
  (git-ignored); commit the generator and the sha256 of each output a result cites. Logs `.txt`, nothing over 2 MB.
- The parts below are ordered; follow a better lead if you see one and say why in `NOTES.md`.

## The question

Notation of `swarm/M75/theorem.md` Sec. 0 and `swarm/X41/REVIEW.md` Verdict 1. The v_s0 = 0 half of J11: for every
(h0, g0) with g0 != 0 and every finite background a, J11(h0, g0, a) restricted to the normal columns other than s0 is
injective (on h0 = 0 modulo the tail -8 e_s7 + e_ni8). Fact 5dcb6653.

Known: exact off a curve d(r, z) = 0 of X41's chart D != 0 (f835a25f, ACCEPTED; Prop. 2, method K77); exact at five
rational points and for some kernel shapes (5dcb6653's entries); CLAIM (two primes) everywhere else: on the chart by
M75/LEAVES, on the five lines g0/h0 = -16, -8, 2, 8 and h0 = 0 by `swarm/M75/guardii2.py` on X41's line reductions.

What the prior-art test found (`PRIOR_ART.md`, items 1-3): K77 transfers to the lines in seconds (exact generic
statement on g0 = -16 h0), but with M75's pivot rule ("one of the 3-6 smallest candidate rows") the exceptional sets
are large common zeros of the pivot contents at which Prop. 1 still HOLDS: degree 3322 in tau on that line (32
F_p-points, Prop. 1 true at all), and on the chart a one-dimensional set with a component of projected degree 54
(Prop. 1 true at all 120 F_p-points found on it). With random pivot rows the line's candidate set fell to degree 8
for one u_m, with no common F_p-point.
So "exceptional values by Singular over Q" and "a one-parameter problem on each curve component" are the right
endgame only after the exceptional sets have been made small and exact.

## What is wanted

**Part A: the five lines (I50), exactly. Main deliverable.**

1. On each line (`swarm/X41/runs/guard11_{g_m16,g_m8,g_2,g_8,hzero}.json.gz`) run K77 with random pivot rows
   (`prior/linelim.py <line> 101,102,103,104`; one elimination took 20-70 s on g0 = -16 h0, 17-216 s on h0 = 0;
   diversity comes from the seeds, not the U-orders; the mod-p candidate step did not finish in 900 s on h0 = 0:
   restrict it to factor pairs or use more seeds): the last row e_u for every u_m and order, no common factor (gcds
   over Q: exact). Write the result as a proposition per line ("for tau off an
   explicit finite set E_line, injective at every background"), with the proof pattern of `swarm/M75/theorem.md`
   Prop. 2 (the Lemma on contents, then Gauss and Bezout in Q(tau)[A2]).
2. Make E_line explicit and exact: an explicit nonzero polynomial E_line(tau) in Q[tau] such that every point of the
   eliminations' common bad set lies over E_line = 0. Mod p first (`linelim.py` prints the candidate degree and its
   F_p-points); then over Q. Options, cheapest first: (a) pick two or three eliminations whose candidate set is
   already small mod p and compute exactly, factor-wise, gcd_k prod_psi Res_A2(phi, psi) for each factor phi of the
   first (bivariate resultants over Q in python-flint; time one pair first; pairs whose resultant is coprime to the
   running gcd can be dropped early); (b) more eliminations if the candidate set does not shrink; (c) if (a) is too
   slow, K65's one-parameter certificate for the nonlinear line system (`swarm/M53/cert_line.py`, an ACCEPTED tool,
   fact 8f6ac40d): D(tau) = sum C_i F_i over Q per chart of u, two column orders, gcd; the lines are [1] mod p in
   0.1-1.7 s with tau symbolic, so supports should be moderate. Say which route you took and why.
3. Each root orbit of E_line: decide it exactly. With tau0 algebraic of low degree, Prop. 1 at tau0 for every A2 by a
   Singular module std over Q(tau0)[A2] (M75's referee did this at rational (r, z) in seconds:
   `swarm/M75/review/indep_N.py`); where the criterion fails, the nonlinear system at tau0 by Singular std over Q
   (with the minimal polynomial of tau0), all charts of u (`swarm/M75/guardii2.py` with p = 0 shows the form).
4. Footing: X41's line reductions were read in logic only. Replay one (preferably all five) from qexp's raw J
   (`swarm/X41/prior/runs/J_L11.json.gz`, sha256 in `swarm/X41/guard_reductions.md`) with your own elimination code,
   or run K77 directly on the raw J restricted to the line, and compare the kernels; without this the line results are
   "accepted in outline" at best. Cross-check exceptional points (if any are F_p-rational) with e50
   (`swarm/M75/e50_ii.py`), a second engine independent of qexp.

**Part B: the chart (I49), only if Part A closes at least two lines.** The same programme on X41's chart, three
parameters (r, z, A2): (1) whether random pivot rows remove the degree-54 curve (`prior/contents.py 1 101,...`,
then `prior/curve_points.py`; a random-pivot chart elimination takes 2.5-3 min, six of them held 1.5 GB, so write
the cache per elimination; the check's run stopped before this was measured); (2) the two common cylinders
r + 4 = 0 and 18 r^2 - 30 r - z + 16 = 0 are rational: K77 on each with two parameters ((z, A2), resp. (r, A2)),
as in Part A; (3) what is left (curves or points) exactly. A clear measurement of what remains, with sizes, is a
good outcome if the exact statement does not fit the budget.

## What we learn

If Part A closes: the line part of 5dcb6653 becomes exact (relative to qexp, and to X41's line reductions unless
replayed), and the method "K77 with random pivots, then an exact small exceptional set" is calibrated for Part B and
for other K77 uses. If the exceptional sets do not shrink below what Singular over Q can handle, the lesson is that
K77's content certificates cannot finish a statement exactly and the remaining route is K65-type certificates of the
nonlinear system (lines) or a proper finite model (K75) for the chart; record the sizes that decide this.

## Standards

- Evidence words of `rules/COMMON.md`. Mod-p measurements (candidate sets, F_p-points) are CLAIM or heuristic; a
  statement for all tau needs tau symbolic and exact gcds or certificates. Implication directions (K33): Prop. 1 and
  the contents give sufficient conditions for injectivity; a failure of the criterion at a point is not a kernel.
- A claim that changes a fact needs a second engine or a hand-checkable certificate: exact identities (resultant,
  gcd, cofactor identities) are checked by a second program (Singular or sympy) on at least one line.
- msolve and Singular pitfalls: `knowledge/INDEX.md` (lint msolve inputs; `OMP_NUM_THREADS` under `ulimit -v`; Singular
  std over Q is exact, modStd is not a certificate). Kill only your own processes, by PID.

## Limits

- Local only; one heavy process at a time on cores 4-7 (two light ones are fine). Write only inside `swarm/M76/`.
- Not in this lane: stage 10 (b1f6d4ba: K77 fails there), escape along L (K78, I52), I48, Gamma11's points (I47).
- Stop at the time budget, when Parts A and B are answered, or when your context is nearly used.

## Required reading

`PRIOR_ART.md` and the scripts and logs in `prior/`; `swarm/M75/theorem.md` (all); `swarm/M75/REVIEW.md` (Verdicts
1-6, Open ends, Addendum); `swarm/M75/result.md` Sec. 1; scripts `swarm/M75/m75lib.py`, `mac.py`, `macelim.py`,
`generic_verify.py`, `guardii2.py`, `iiscaled.py`, `e50_ii.py`, `review/indep_N.py`, `review/line_rank.py`,
`review/line_lin.py`; `swarm/X41/guard_reductions.md`; `swarm/X41/REVIEW.md` Verdicts 1-2, 13-14. Facts
(`swarm/sw facts show <id>`): f835a25f, 5dcb6653, b1f6d4ba, a43ac028, 8f6ac40d. Knowledge: K77, K65, K75, K20, K33
in full; `knowledge/attempts.md`, (AX)(i), the M75 line. `rounds/R10/IDEAS.md`: I49, I50.
