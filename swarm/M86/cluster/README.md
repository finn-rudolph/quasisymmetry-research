Last updated 2026-11-25 22:39 by M86 (Claude Fable 5.2)

# M86 cluster requests

**State 2026-11-25 22:39: nothing of M86 is pending.** VERT answered (degrevlex jobs 30489653, 30489655; the block-order jobs were
cancelled as duplicates); VERT2 answered (30492525, 30492526: "TEST (V2): ... : 1" and "y2 is a nonzerodivisor on
Gamma: 1" at both primes): nr3wt is closed at t = 3 mod v by Proposition V. FRECON2 Z2 (30370917) HOLDS. Item 3 is
answered (`swarm/M86/result.md`). M85/FRECON2 nr3wt (30370912) is a cross-check now (`result.md` Sec. 1).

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

**VERT answered 2026-11-25 13:39** (degrevlex jobs 30489653, 30489655; logs `rounds/R11/cluster_out/M86_VERT/`): at both primes
the nr3wt family Jbar_5 HAS (t - 3)-torsion; its support over t0 = 3 is the surface W = {t = 3, tau = 0, yn2 = 0,
y2^2 = -(9/2) y3} and contains the axis over t0 = 3 (= BB_1 there). Corollary V0 does not apply; Proposition V does if
no associated prime of the torsion lies in the axis: request VERT2. **The two block-order VERT jobs (30489654,
30489656) compute the same quantity and can be cancelled.**

## VERT2 (nr3wt, k = 5: does a vertical associated prime over t0 = 3 lie in the axis?) -- priority 1

Two jobs, each in the scratch directory of the finished degrevlex VERT job of the same prime (the bases are
reused; then only Singular runs):

    M86_SCRATCH=<scratch of VERT 30489653> swarm/M86/cluster/job.sh vert2 65521 nr3wt 5 3 16 40000 y2
    M86_SCRATCH=<scratch of VERT 30489655> swarm/M86/cluster/job.sh vert2 65519 nr3wt 5 3 16 40000 y2

- What: `swarm/M86/work/vert2.py` (Lemma V2 of `swarm/M86/theorem.md` Sec. 4): Sat = (Jbar_5 : (t - 3)^infinity),
  the support of the torsion Gamma = Sat/Jbar_5, and the test (Jbar_5 : B0) ∩ Sat = Jbar_5 with
  B0 = ((Ibar + tau^2) : tau) + (t - 3) (the axis over t0 = 3); the same with y2 in place of B0. Modulo p only.
- Why: if no associated prime of Gamma lies in the axis, every vertical associated prime at an axis point over
  t0 = 3 has y2, y3 != 0 generically: there the order of tau is 1 ((V2)) and (T2f) with k = 1 is known from the unit
  a3vwt, which is the same chart up to a finite etale cover ((V3), Lemma W). With M83's basis over Q(t) ((V1)) and
  M83's D = 1, Proposition V then closes nr3wt at t = 3 mod v without FRECON2 nr3wt.
- Local: the degrevlex basis of Jbar_5 needs 4.9 GB (the cluster's VERT log), above what the workstation's shared
  cap allows me; the Singular part took 119 s here for nr2wt (which has no torsion).
- Resources: 4 cores, 64 GB, 6 h each if the scratch is reused (msolve prints "cached answer"); if not, 16 cores,
  128 GB, 12 h (the basis took 672 s and 4.9 GB on 16 threads).
- Answers: the line "TEST (V2): (Jbar_5 : B0) ∩ Sat = Jbar_5: 1": no vertical associated prime over t0 = 3 lies in
  BB_1: nr3wt is closed at t = 3 mod v (CLAIM) by Proposition V. "...: 0" with the minimal primes of V(A2): the
  axis over t0 = 3, or points of it, carry associated primes of the boundary scheme modulo p where the order of tau
  is 5: Proposition V does not apply there; nr3wt then depends on FRECON2 nr3wt (30370912). The line
  "y2 is a nonzerodivisor on Gamma: 1/0" must agree with the TEST line. "no answer": unfinished.

## Which of M85's requests item 3 still needs (for the orchestrator)

State 2026-11-25 13:12. Item 3 (the class t = 3 mod v on g0 = 6 at 65521) still needs:

| request | job | what it gives | needed? |
|---|---|---|---|
| M85/FRECON2 Z2 | 30370917 | (T2f) of Z2 (theta = T; its D(3) != 0) | **yes** (no lighter route yet) |
| M85/FRECON2 nr3wt | 30370912 | (T2f) of nr3wt (k = 5) | yes, or M86/VERT2 instead |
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
