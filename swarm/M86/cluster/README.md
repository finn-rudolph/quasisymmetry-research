Last updated 2026-11-25 13:12 by M86 (Claude Fable 5.2)

# M86 cluster requests

One request of M86's own: VERT (below). Everything else M86 added runs on the workstation in minutes and under
2 GB (`swarm/M86/work/`, logs `swarm/M86/runs/`). Driver: `swarm/M86/cluster/job.sh` (usage at its top); it
regenerates its inputs through `swarm/M83/cluster/job.sh gen` and prints the input hash. The result of every job is
its stdout; please copy the logs to `rounds/R11/cluster_out/M86_VERT/`. Evidence level of every answer: CLAIM.

## VERT (nr3wt, k = 5: is the family modulo p torsion-free over the t-line at t0 = 3?) -- priority 1

Four jobs, each with its own scratch directory (`M86_SCRATCH=../out/M86/VERT/scr_<name>`):

    swarm/M86/cluster/job.sh vert 65521 nr3wt 5 3 16 40000
    swarm/M86/cluster/job.sh vert 65519 nr3wt 5 3 16 40000
    M86_BLOCK=1 swarm/M86/cluster/job.sh vert 65521 nr3wt 5 3 16 40000
    M86_BLOCK=1 swarm/M86/cluster/job.sh vert 65519 nr3wt 5 3 16 40000

- What: `swarm/M86/work/vert.py`: the Groebner basis of Jbar_5 = Ibar + (tau^5) (and of Ibar + (tau^2)) of the chart
  nr3wt with t a variable modulo p (msolve; degrevlex, or with M86_BLOCK=1 M83's block order), then Singular modulo
  p: (Jbar_5 : (t - 3)), the locus A0 of the (t - 3)-torsion over t0 = 3, the set BB_1 where the order of tau is
  larger than 1, and A0 + BB_1. Everything is modulo p.
- Why: `swarm/M86/theorem.md` Sec. 4 (Proposition V, Corollary V0). If t - 3 is a nonzerodivisor on Sbar/Jbar_5,
  M83's basis over Q(t) (verified, `swarm/M83/runs/trecon_nr3wt_k5.txt`) gives (T2f) of nr3wt at every boundary point
  over t0 = 3, and FRECON2 nr3wt (30370912) is not needed for item 3. For nr2wt (k = 4) the same test ran here in
  3 min and holds at both primes (`swarm/M86/runs/vert_nr2wt_*.txt`): the FRECON nr2wt rerun 30483299 is no longer
  needed for item 3 either.
- Local: degrevlex: msolve passed 3.5 GB after 10 min (stopped by me, unfinished). Block order: msolve 21 s and
  0.6 GB, then Singular's first ideal quotient did not finish in 900 s (unfinished). I do not know which form is
  faster: hence both.
- Resources: degrevlex jobs: 16 cores, 128 GB, 12 h. Block jobs: 4 cores (Singular uses one), 64 GB, 24 h.
  M86_SING_GB and M86_SING_TMO are the driver's defaults (100 GB, 40000 s); for the block jobs please set
  M86_SING_GB=60 M86_SING_TMO=80000 in front of the command.
- Answers: the line "(Jbar_5 : (t - t0)) = Jbar_5 on the whole chart (no (t - t0)-torsion): 1": Corollary V0 applies
  at every boundary point over t0 = 3: nr3wt is closed at t = 3 mod v (with M83's D = 1 and basis over Q(t)).
  "...: 0": there is torsion; then the lines "torsion locus over t0 = 3: ... minimal primes" and "A0 + BB1: ... unit 1"
  say whether Proposition V's (V2) holds (unit 1: every vertical associated prime has order 1; then I need (V3), a
  basis over Q of Ibar + tau with t a variable, which I compute here) or not (unit 0: the vertical associated primes
  inside BB_1 are printed: the place where the method needs something new). "no answer" / "NO ANSWER": unfinished.
  One finished job per prime is enough.

## Which of M85's requests item 3 still needs (for the orchestrator)

State 2026-11-25 13:12. Item 3 (the class t = 3 mod v on g0 = 6 at 65521) still needs:

| request | job | what it gives | needed? |
|---|---|---|---|
| M85/FRECON2 Z2 | 30370917 | (T2f) of Z2 (theta = T; its D(3) != 0) | **yes** (no lighter route yet) |
| M85/FRECON2 nr3wt | 30370912 | (T2f) of nr3wt (k = 5) | yes, or M86/VERT instead |
| M85/FRECON nr2wt (rerun) | 30483299 | (T2f) of nr2wt (k = 4) | no longer (closed here by Corollary V0); a second method |

Reading: `swarm/M85/result.md` Sec. 6 (the line "FRECON <unit> k=<k>: (T2) in family form HOLDS at 65521 and 65519";
"RECONSTRUCTION FAILED" or a Singular time-out is unfinished: rerun with 150 primes in the same scratch).

**No longer needed for item 3** (`swarm/M86/theorem.md` Sec. 3: cut and cvt are closed at t = 3 mod v by Proposition K,
whose mod-p hypotheses were checked here at 65521 and 65519):
- M85/CERTP utP, vtP (30458358, 30458359, 30458360, 30416216; 380 GB each). Their answer "D(3) != 0" would be a second
  method for hypothesis (K1) (T U in Ibar at the bad corner points), no more. If the fair share matters they can be
  cancelled; if one finishes, send it: it is a cross-check.
- M85/RADP (30376050, 30376053, 30376056, 30376059, 30376063; 256 GB each): hypothesis (R1) of M85's Lemma R is not
  used any more. An answer "1" would be consistent (a reduced boundary has no embedded point); an answer "0" would
  not contradict anything. They can be cancelled.
