Last updated 2026-11-25 08:37 by the referee of M61 (Claude Opus 5.5)

# Review of M61: (ii-a) first target, M52's chart AN by weighted F4

Referee: Claude Opus 5.5, fresh context, 07:33-08:37, cores 12-15; local compute about 45 min on four cores (msolve
reruns 35 min, point checks 7 min, input generation 1 min), peak 2.5 GB. Read: `MISSION.md`, `PRIOR_ART.md` (the
brief's numbers), `result.md`, `NOTES.md`, `cluster/README.md`, `cluster/gen.sh`, `chart61.py` (diff against
`swarm/M52/chart.py`), `run61.py`, `lcheck.py`, `pts61.py`, the header lines of every log in `runs/`; facts b9112a7a,
f55883cb, 80ed3538, 3bf648c8, 621bd608, ae723db4, 80e146af; `swarm/M84/REVIEW.md` Addenda 2026-11-24 and 2026-11-25;
`swarm/M83/REVIEW.md` verdict 5, Errors 3 and 5, `swarm/M83/theorem.md` Sec. 0-1; `swarm/M52/REVIEW.md` Open ends;
K18, K63, K70, K84; the attempts ledger, "(AX)(ii-a) first target". Evidence files of this review: `swarm/M61/review/`
(`restrict_g6.py` and `restrict_g6.txt`, `ref_runs.txt`). Reruns: msolve 0.11.0 through the lane's `run61.py` (=
`qslib.msolve.run_msolve`) under a 6 GB cgroup cap; inputs regenerated with the lane's `chart61.py` from M52's core
(sha256 f45b0a4a). The workstation was suspended for about 16 minutes during one run (07:47-08:04; the run's wall
clock jumped, its monotonic timer and F4 trace did not): wall times below are monotonic and, with other agents' loads,
1.1-1.9x the lane's.

## The lane's result (read this before `result.md`)

The lane's session ended before the cluster answered, so `result.md` Sec. 1 has no row for the plane, Sec. 2 says
"pending" and Sec. 6 item 1 is open. The outcome: **M52's chart AN on the plane h0 g0 (8h0 + g0) != 0 (fact
b9112a7a) is `[1]` mod 65521 and mod 65519 in the weighted order (4, 8, 2, 2, 4)** (M61/IIA10W: job 29972585 at
65521, msolve 0.11.0, 22 h 59, 111 GB; at 65519 the first job 29972586 had no answer at its 84000 s cap, the rerun
30237132 gave `[1]` in 37 h 16, 111 GB; master `[1]` at both primes, M84/MPLANE). Both answers are cluster-result
checked (`swarm/M84/REVIEW.md`, Addenda 2026-11-24 and 2026-11-25) and were not redone here. The brief's stop
criterion (a) is met: b9112a7a is a CLAIM at two primes, every piece of the first target f55883cb is decided mod
65521 and 65519 (CLAIM), and the cross-checks the brief asked for are in place (verdicts 5, 7, 8, 10 below): the
restrictions of the plane systems to h0 = 1, g0 = 6 and two generic lines are `[1]` at both primes in separate runs,
and pcross, an independent exporter, finds no stage-10 jet at sample points of the plane at both primes.

## Verdicts

1. **The plane (the lane's main result).** Chart AN `[1]` on h0 g0 (8h0 + g0) != 0 mod 65521 and 65519. **CLAIM (two
   primes), checked**, as recorded in b9112a7a from the two addenda. Missing for more: over Q.
2. **`result.md` Sec. 1 item 1: the generator.** `chart61.py` is M52's `chart.py` plus four options (diff read):
   `--line` substitutes the line into the core rows before the chart is built, `--kummer` composes the finished rows
   and the inverse with x -> x^w, `--wlin` appends a linear form, `--outdir` moves the output; nothing else changed.
   Without options it writes the IIA10 inputs byte for byte. **ACCEPTED (exact, hash identity).** Reproduced: plane
   chart AN fbc9658e and chart B 2de6f2d2 at 65521, chart B 2a7cb100 at 65519 (M52 REVIEW verdict 3's hashes), line
   h0 = 1 chart AN 4bf14a95; every input the deliverables rest on also matches the lane's logs (verdicts 3-8). The
   core rebuild by `core61.py` (f45b0a4a) was reproduced by M84's checker through `gen.sh`; not redone.
3. **Item 2: the vdim identity at (3, 5)** (plane chart AN, stage-9 rows, `--at`, `-l 2`): 338, 6760 = 20 x 338 for
   (2,5,1,1,2), 1352 = 4 x 338 with s1v and nr2 weighted (the target is substituted with the rows), 5408 = 16 x 338
   for (2,4,1,1,2). **ACCEPTED (exact mod p counts) as a control of the weighted writer, solver and parser path.**
   Reproduced: the first three (same input hashes, same vdim).
4. **Item 3: the planted line control** (M52's plant: chart B of the stage-9 rows on g0 = 6, 65521, `-l 2`): vdim
   1124 and 1124 x prod w for prod w = 2, 4, 8. **ACCEPTED (exact mod p counts) as a control.** Reproduced: 1124
   (bb946849) and 8992 (13ab990e). The observation that heavier weights are faster reproduces too (64 s against 13 s
   here; U32).
5. **Item 4: the split check (K59), and more.** `lcheck.py` reproduced on regenerated CHART lines (E0 = c4 and the
   line chart's L' = the plane's L' restricted: chart AN on h0 = 1 and l2 at 65521, charts AN and B on g0 = 6 at both
   primes; the lane's file has all four lines at both primes): **ACCEPTED (exact mod p identity).** A stronger check
   of my own (`review/restrict_g6.py`, own parser, python-flint; `review/restrict_g6.txt`): **the line inputs on g0 =
   6 are the plane inputs with g0 = 6 substituted**, row by row in the same order, up to the unit factors h0, 8h0 + 6,
   nr2 and a constant, and the inverse's T up to a constant: chart AN unweighted (65521) and with (4,8,2,2,4) at 65521
   and 65519 (against the cluster inputs 8b94098f, 276258d6), chart B at both primes (M52's line inputs 1d757b93,
   7757d34b). A one-coefficient fault is caught. So the line runs and the plane runs are F4 runs on the same system
   over g0 = 6, and M84's checker's recomputation of the chart over Q (which reduces to the plane input's rows) covers
   the line inputs as well.
6. **Item 5: chart AN on h0 = 1, weighted,** `[1]` at 65521 and 65519. **CLAIM (two primes).** Not rerun: the line
   was decided by M52's DRL run on the cluster (621bd608) and lies in the plane; the inputs equal the prior-art
   check's by hash (NOTES 09:30). It adds the time (110 s, 0.9 GB against 629-796 s, 8.6 GB).
7. **Item 6, deliverable 1: the first target on g0 = 6 with h0 (8h0 + 6) != 0, mod 65521 and 65519** (chart AN
   weighted `[1]`, chart B `[1]`, the same E0 and L'). **CLAIM (two primes), reproduced.** Reruns: chart AN
   (2,5,1,1,2) `[1]` at 65521 (360 s) and 65519 (438 s), 2.5 GB, 40148 pairs reduced and largest matrix
   115004 x 118983 at degree 21 at both, the lane's F4 profile exactly; chart AN (4,8,2,2,4) at 65519 (not run by the
   lane) `[1]` in 337 s, 1.5 GB, the profile of the lane's 65521 run (33934 pairs); chart B `[1]` at both primes
   (27-30 s, 14187 pairs). With verdict 5 the lane's "one engine" caveat (`result.md` Sec. 1 item 6, Sec. 3) is
   smaller than it reads:
   - per prime and chart, the line run and the plane run (b9112a7a, ae723db4, both checked at both primes) are
     separate F4 runs on the same system; a unit ideal stays the unit ideal under g0 = 6;
   - the chart construction was re-derived over Q by M84's checker (own code) for the plane, hence for the line;
   - pcross (another exporter and elimination, no split) finds no stage-10 jet with nr2 != 0 at (3, 6), (12345, 6),
     (40000, 6) mod 65521 and mod 65519 (verdict 10). Before this review the line had no second engine at all: M52's
     points on g0 = 6 ((3, 6), (12345, 6), (777, 6), M52 REVIEW verdict 8) were its own chart AN at points; pcross ran
     only at (3, 5), (1234, 40000), (-7, 3) (`swarm/M52/runs/engine_pts.txt`).
   What stays single: the exporter qexp and M52's core over the whole line; X37's chart and pcross on the whole line
   did not finish (verdict 13). Missing for more: over Q (3bf648c8's route).
8. **Item 7: the generic lines** l1 = (1234 + 567t, 891 + 2345t) and l2 = (31415 + 9265t, 35897 + 9323t), chart AN
   (4,8,2,2,4) `[1]` at both primes; with chart B (the plane's restriction) the first target on them off their guard
   points. **CLAIM (two primes).** Reproduced: l2 at 65521 (here: 424 s, 1.9 GB, 37219 pairs reduced, largest matrix
   67572 x 71566 at degree 31, the lane's profile); l1 at both primes by the cluster's calibration target (M84's
   checker: UNIT, the same statistics at 65519). These were the gate and are now implied by the plane.
9. **Item 8: the scale of the unknown weights against the parameter** (l1, 65521, 4 threads): x1 = (2,4,1,1,2) 616 s
   / 4.2 GB (params last 814 s / 4.1 GB; (3,5,1,2,2) 776 s / 3.0 GB), x2 285 s / 1.9 GB, x3 318 s / 2.2 GB, x4 507 s
   / 3.0 GB, each `[1]`. **Accepted as measurements** (single runs, one line, one prime; numbers checked against the
   logs). x2's profile reproduced on l2. "Optimum near x2 on generic lines" is one line (Errors 4). It decided the
   plane's vector and transfers to M88 (K70, I75).
10. **Item 9: point cross-checks.** At (5203, 17306), (2288, 7408), (777, 4321), (54321, 12345) mod 65521 and two of
    them mod 65519: pcross stage 9 nr2 non-unit, vdim 338 (`-l 2`), stage 10 unit; the plane charts AN and B
    specialised with `--at`, unweighted and (4,8,2,2,4), unit. **CLAIM at points (two engines), accepted.** pcross at
    stage 10 with the nr2 target decides the whole first target at a point (no chart split), so these are
    second-engine samples for b9112a7a and ae723db4. Not rerun at the lane's points; extended here to g0 = 6
    (`review/ref_runs.txt` Sec. 3): at (3, 6), (12345, 6), (40000, 6) mod 65521 and mod 65519 pcross stage 10 unit,
    stage 9 vdim 338, except **332 at (3, 6)**; the plane charts AN and B at these points unit (E0 = c4), unweighted
    and weighted. (3, 6) lies on g0 = 2h0: pcross's stage-9 count is 332 at four points of g0 = 2h0 mod 65521 and two
    mod 65519 and 338 next to them (Sec. 4 there; U31): over that line six of the generic 338 stage-9 jets with
    nr2 != 0 are missing (gone to infinity or to nr2 = 0; counted with multiplicity). On g0 = 6 this is t = 3, M85's
    genuine jump value (M85 REVIEW verdict 8). CLAIM at points.
11. **Item 10: the local plane calibration** (65521, 6 GB, 4 threads, 30 min): weighted no answer, degree <= 31,
    pairs 4.2k -> 11.8k, 4.5 GB; DRL SIGSEGV at the cap after 1149 s, pairs 22.4k. **Accepted as measurements** (log
    headers checked; not rerun). The reading "the weighted order halves the plane's growth rates" was a fair basis for
    the request; the README's upper estimate of 200 GB was above the 111 GB the plane took.
12. **Item 11: step 5,** V9 (chart N, stage-9 rows, guards and nr2 inverted) meets the row c15 over l1 in vdim 31968
    = 8 x 3996 at 65521 and 65519 (`-l 2`). **Accepted as a measurement** (not rerun, 13 min each; equal at two
    primes). Reading: 3996 points of V9 with c15 = 0 over l1, counted with multiplicity; the plane curve they lie over
    has degree 3996 divided by the degree of that projection, so "about 4000" is an upper bound (Errors 5). It feeds
    I11, which is set aside; no fact rests on it.
13. **`result.md` Sec. 3: second formulation and second engine on the whole line g0 = 6.** X37's first chart (DRL
    SIGSEGV at 6 GB after 624 s, degree 13; every unknown weight 2: pairs 37k at 755 s, stopped by hand) and pcross
    (two weightings, no answer at 1200 s, 3.6-4.9 GB). **Accepted as unfinished runs at local limits**, not as DEAD
    (Errors 2). The logs agree with the text.
14. **`result.md` Sec. 4, structure.** Item 1: checked on the DRL plane input fbc9658e: 22 of the 23 rows have total
    degree equal to their (h0, g0)-degree and a pure parameter monomial in their DRL top form; c26 (total 21,
    parameter degree 20) has none (Errors 3). The reading why x2 helps is **heuristic**. Item 2 (identical F4
    profiles on generic lines): confirmed in the four logs and in the rerun of l2 and the cluster's l1. Item 3:
    heuristic; the cluster answered. Item 4: verdict 12. Item 5 (338 stage-9 jets at every point tested): true at the
    lane's points; not on g0 = 2h0, where it is 332 (verdict 10). Consistent with K7 and U2.

## Errors and overstatements

1. `result.md` Sec. 1-2, 6 (and `NOTES.md` "RESUME HERE") predate the cluster's answers: no plane row, "pending",
   Open ends 1 open. Correct: the section "The lane's result" above.
2. `result.md` Sec. 3, "What failed (DEAD within the brief's limits)", and the bulletin line 11-21 14:02 (`DEAD`):
   runs stopped by a local limit are unfinished runs (`rules/COMMON.md`, Setup). Correct: "not decided at 6 GB within
   10-20 min"; a cluster run (8-16 GB) would decide whether X37's chart or pcross closes g0 = 6.
3. `result.md` Sec. 4 item 1 and `NOTES.md` ("every chart AN row has total degree equal to its (h0, g0)-degree",
   "in all 23 rows"): 22 of 23; c26 is the exception (verdict 14).
4. `result.md` Sec. 4 item 1 ("Measured optimum lambda ~ 2 on generic lines"): the x1-x4 series is one line (l1) at
   one prime, one run each. x1 appears as "~800 s" in `NOTES.md` 10:32, `cluster/README.md` and the bulletin (the
   params-last and (3,5,1,2,2) runs) and as 616 s in `result.md` item 8 (the default-order run, 14:18): the x1/x2
   ratio is 2.2, not about 3.
5. `result.md` Sec. 1 item 11 and Sec. 4 item 4 ("the special curve of c15 has degree about 4000"): 3996 is the
   number of points of V9 ∩ {c15 = 0} over l1 with multiplicity; the curve's degree is 3996 over the degree of the
   projection, so at most about 4000.
6. `result.md` Sec. 1 item 6, Sec. 3 ("deliverable 1 rests on one engine"): true for the exporter and the core, but
   it understates the checks that exist now (verdict 7).

## Graph changes

`swarm/sw facts check`: 0 errors, the one known warning (0e3b3ff8 assumes a refuted fact).
- **3bf648c8** "(AX)(ii-a) first target on g0 = 6": new evidence entry, level CLAIM, grade CLAIM (verdict 7): the
  first target on the line mod 65521 and 65519 (M61's line charts B and AN, reproduced; the plane charts restricted
  agree). `missing`: the mod-p item ("stratum (u) rests on ... M61's unrefereed local runs of chart AN on g0 = 6", M83
  REVIEW Errors 3, 5) removed; the over-Q items unchanged. Why: stratum (u) of M83's route needs the UNIT mod 65521 of
  charts B and AN over the line (Lemma U with Lemma S, `swarm/M83/theorem.md` Sec. 0-1); it now rests on refereed
  line runs (verdict 7) and on the checked plane runs restricted (verdict 5: the same systems), at 65521 and at
  65519. Like every mod-p `[1]` it is a CLAIM, the level the route's input has always had (`theorem.md` Sec. 0).
  Status open.
- **b9112a7a** "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0, chart L != 0": in the 65521 entry's note, "Lane
  M61 (the generator's author) is paused and not refereed; its job was checked" replaced by the referee's state; both
  plane entries `checked_by` pcross [ac5295d1] (the second engine at points: M52 verdict 8, verdict 10 here), with one
  sentence in their notes; the point entry (M52 verdict 8) got a note: pcross ran at three of its six points, the
  three on g0 = 6 were M52's chart AN only (verdict 7). Statements, levels, grades unchanged. Status open.
- Not changed: f55883cb, 80ed3538 (their `missing` and coverage notes are right), ae723db4, 621bd608.

## Knowledge changes

- K70 (`knowledge/methods.md`): rewritten: a bullet on the scale of the unknown weights against the parameters (x2
  halved time and memory on (ii-a)'s chart AN line; wsearch's criterion picks x1); the Controls bullet ("a K64
  control at the decided weights is out of reach") now names the cheap planted control on a line (verdict 4); Scope
  and Evidence ("lane unrefereed" replaced); index line.
- K63's index line: "(M61/IIA10W, job log)" -> "checked".
- `knowledge/attempts.md`, "(AX)(ii-a) first target": the M61 line rewritten (refereed; deliverable 1; the scale
  finding); the M83 line's sentence on the (u) input rewritten.
- `knowledge/review_log.md`: a section for this review.

## Ideas and unexplained observations

- New in `rounds/R11/IDEAS.md`: **I75** (scale the weight vector against the parameters before an (AX)(i) plane; a
  first test for M88) from `result.md` Sec. 5 N1; **U32** (heavier unknown weights against the parameters are faster,
  with an optimum near x2; the planted set too) from O1, O2.
- **U31 rewritten** (zero torsion, g0 = 2h0): the stage-9 count of (ii-a)'s first target drops from 338 to 332 on
  g0 = 2h0 (pcross, exact vdim; found in this review, verdict 10). New; unexplained.
- Not entered: N2 (select the top-degree S-pairs early): no solver we have offers it, so no first test.
- The lane's ideas from earlier rounds: R10 I12 (weighted F4 on chart AN) worked (verdict 1); R10 I13 (X37's chart on
  g0 = 6 with time) not decided locally (verdict 13). Round 10's `IDEAS.md` is archived and not edited; neither entry
  was carried into round 11.

## Open ends

- No pending cluster request of the lane (IIA10W answered at both primes).
- For M86 (the line g0 = 6 at 65521): stratum (u) can cite 3bf648c8's new entry (the UNIT of charts B and AN on the
  line at 65521 and 65519); nothing of M61 is unrefereed. At t = 3 (the class M86 has to close) six of the 338
  stage-9 jets are missing mod p (verdict 10), consistent with M85's genuine jump there (a reading, not evidence).
- Optional: X37's first chart or pcross on the whole line g0 = 6 on the cluster (8-16 GB, minutes to an hour by the
  local traces) would make deliverable 1 a two-exporter result; it changes no status.
