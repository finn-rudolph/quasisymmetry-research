Last updated 2026-11-24 15:31 by M85 (Claude Fable 5.2)

# M85 cluster requests

All commands run from the repository root through `swarm/ORCH/cluster/shell_job.sbatch M85 '<command>'` (conda env
qs: python-flint, sympy, Singular; msolve 0.11). One driver: `swarm/M85/cluster/job.sh` (usage at its top). It
regenerates its inputs through `swarm/M83/cluster/job.sh gen` (needs `swarm/M52/work/core_iia_L10_nr2_top_allow.json`
in the checkout) and prints the input hash. Scratch: `$M85_SCRATCH` (default `swarm/M85/scratch`). **The result of
every job is its stdout**; please copy the logs to `rounds/<round>/cluster_out/M85_<request>/`. Evidence level of
every answer: CLAIM (one or two primes, one engine; the lemmas are in `swarm/M85/theorem.md`, unrefereed).
Background: `swarm/M85/theorem.md` Sec. 1-2 (family form of Corollary T: t a ring variable; (T1f) by M83's
certificate D(t); (T2f) by one Groebner basis over Q with rational numbers as coefficients).

## CERTP ((T1) in family form for the corner units with theta = the product of the boundary variables) -- priority 1

    swarm/M85/cluster/job.sh cert 65521 utP 1 16 80000 "T;U"
    swarm/M85/cluster/job.sh cert 65521 vtP 1 16 80000 "T;W"
    swarm/M85/cluster/job.sh cert 65521 rtP 1 16 80000 "T;Z"
    swarm/M85/cluster/job.sh cert 65521 Z2P 1 32 80000 "T;U;Y"
    swarm/M85/cluster/job.sh cert 65519 utP 1 16 80000 "T;U"
    swarm/M85/cluster/job.sh cert 65519 vtP 1 16 80000 "T;W"
    swarm/M85/cluster/job.sh cert 65519 rtP 1 16 80000 "T;Z"

- What: M83's `t1cert.py` (Lemma C) for the charts utT, vtT, rtT, Z2 with theta = T U (T W, T Z, T U Y) instead of
  theta = T, localised at the corner: one degrevlex basis (msolve, t a variable) of
  Ibar + (T^2 U, T U^2) (for Z2P: Ibar + (T U Y)(T, U, Y)), then the polynomial D(t) with D(t) theta in it.
- Why: with theta = T the certificates have D of degree 9, 9, 8, 2; their roots (3, 6, 27/5, -98/129, two quadratics;
  the roots of 42t^2 - 108t - 5) are the only residue classes left on the line once (T2) is taken in family form.
  D(3) = 0 for utT and vtT is the whole difficulty of the class t = 3 mod v (the lane's item 3). On thickenings
  t = t0 + s, s^4 = 0, at each rational root the product theta lies in the ideal and T alone does not
  (`runs/thick_t3.txt`, `runs/thick_roots.txt`, `runs/thick_Z2.txt`).
- Local: utP at 65521 was killed at the 3 GB cap after 5.5 min (unfinished); rtP runs locally.
- Resources: utP, vtP, rtP: 16 cores, 128 GB, 24 h each. Z2P: 32 cores, 380 GB, 48 h (the theta = T certificate of Z2,
  job 30349452, took 3842 s and 22 GB; this ideal is smaller, so the basis is larger).
- Answers: "D(t) of degree 0 ... certificate reduce(D theta^k, G) == 0: 1" -> D = 1: (T1f) of the corner unit holds
  at EVERY t0 (guards excepted): no exceptional class from (T1) for that unit; in particular the class t = 3 needs
  only (T2f) (request FRECON). "D(t) of degree d > 0" with the factors listed: (T1f) holds off those roots; if 3 is
  not among them the class t = 3 is still covered. "no relation ... NOT certified": the order of theta at the corner
  is larger than 1 over the generic point; then rerun with K = 2. NO ANSWER: unfinished.

## FRECON ((T2) in family form: one Groebner basis over Q per unit, t a variable) -- priority 1

Six jobs, each with its own scratch directory:

    M85_PAR=4 swarm/M85/cluster/job.sh frecon rtP   1 drl   72 8 20000
    M85_PAR=4 swarm/M85/cluster/job.sh frecon utP   1 drl   72 8 40000
    M85_PAR=4 swarm/M85/cluster/job.sh frecon vtP   1 drl   72 8 40000
    M85_PAR=4 swarm/M85/cluster/job.sh frecon nr2wt 4 block 72 8 40000
    M85_PAR=8 swarm/M85/cluster/job.sh hprof  Bn    1 drl  600 4 900 4000
    M85_PAR=8 swarm/M85/cluster/job.sh hprof  Bs    1 drl  600 4 900 4000

- What (`frecon`): the reduced Groebner basis of J_k = I + theta^k (+ zg g(t) - 1) with t a ring variable at 65521,
  65519, 1000003 and 72 31-bit primes (`work/ffam.py`: msolve -g 2, degrevlex, or M83's block order for nr2wt), M85_PAR
  runs at a time; then `work/frecon.py`: CRT + rational reconstruction of the FULL basis as rational numbers,
  validation at the three hold-out primes, Singular over Q ((G'1) std(G) keeps the leading ideal, (G'2) the generators
  of J_k reduce to 0), and (G'3) at 65521 and 65519 in Singular alone. rtP, utP, vtP: the corner charts with
  theta = T Z, T U, T W (J_1 = I + theta; with D = 1 from CERTP this is the certificate ideal, so the CERTP logs give
  the cost of one prime: rtP 722 elements, 94 s). nr2wt, k = 4: M83's block-order family (53 s per prime here); at 28
  primes one element of 75 is not reconstructed (`runs/hprofile_nr2wt_block.txt`).
- What (`hprof`): the degrevlex families of Bn and Bs (5 s and 11 s per prime here) at 600 primes and the height
  profile of 4000 sampled terms (`work/hprofile.py`): how many primes a reconstruction would need. Locally, at 59
  primes (915 bits), 7 % of Bn's sample is reconstructed (424 elements, 279044 terms).
- Local: a3vwt and rtT (theta = T) are verified here (`runs/frecon_a3vwt_k1.txt`, `runs/frecon_rtT_k1.txt`; Singular
  3 s and 54 s); rtP costs 105 s per prime on 2 threads; utP and vtP gave no answer in 140 s (the utP certificate was
  killed at 3 GB).
- Resources: frecon jobs: 32 cores, 256 GB, 48 h each (Singular over Q on 700 and more elements may take hours;
  limits M85_SING_TMO = 80000 s, M85_SING_KB = 60 GB are the driver's defaults). hprof jobs: 32 cores, 128 GB, 12 h.
- Answers (`frecon`): the last line "FRECON <unit> k=<k>: (T2) in family form HOLDS at 65521 and 65519" (with
  "failures 0", "G0 ... 1", "G2 ... 0 of 25", "G1 ... 1" twice, and the two "(G'3) ... by Singular alone" lines
  without "**"): (T2f) of that unit at EVERY t0: with (T1f) (CERTP: D = 1) the unit is closed at every residue class,
  the class t = 3 included. "RECONSTRUCTION FAILED (more primes needed)": unfinished; rerun with 150 in place of 72
  in the same scratch (the families are kept). "primes with another set of leading monomials (dropped)" naming
  65521: 65521 is a bad prime of this basis: report it (that would be a genuine obstruction at this prime).
  A G1 or G2 line other than the above, or "NOT verified": report it. A Singular time-out is unfinished.
- Answers (`hprof`): the line "all: n:count ..." (sampled terms reconstructed with the first n primes). If the count
  reaches the sample size at some n <= 600, a full reconstruction of Bn/Bs needs about that many primes (then the
  question is the Singular verification of a basis of that height); if it stays far below, the degrevlex basis is
  out of reach and the units Bs, Bn need another certificate (`swarm/M85/theorem.md` Sec. 3).
- Not requested yet: Z2P (theta = T U Y). Its cost per prime is that of the CERTP job 30365381; requested when that
  job has answered.

## FRECON2 ((T2) in family form for nr3wt, a2vwt, Z2) -- priority 1

Three jobs, each with its own scratch directory:

    M85_PAR=4 swarm/M85/cluster/job.sh frecon nr3wt 5 block 28 8 40000
    M85_PAR=4 swarm/M85/cluster/job.sh frecon a2vwt 4 block 28 8 40000
    M85_PAR=4 swarm/M85/cluster/job.sh frecon Z2    1 drl   72 8 80000

- What: as FRECON. nr3wt (k = 5) and a2vwt (k = 4): M83's block-order families at 65521, 65519, 1000003 and the 28
  primes of CRT28, full basis. Locally both reconstruct from these 28 primes without failures (62 elements, 355 bits;
  139 elements, 321 bits; `runs/fstruct_block.txt`); what is missing is the Singular verification over Q: for nr3wt
  it did not finish in the local hour (`runs/frecon_nr3wt_k5.txt`, unfinished), a2vwt was not started.
  Z2, k = 1, theta = T: the degrevlex basis of J_1 = I + T with t a variable at 72 primes; one prime gave no answer in
  150 s here on 2 threads (unfinished).
- Why: the (T2f) halves of nr3wt, a2vwt and Z2. With (T1f) (D = 1 for nr3wt, a2vwt; Z2: D = 42t^2 - 108t - 5 for
  theta = T, job 30349452) the units are closed at every t0 (Z2: off the two roots of D), the class t = 3 included.
- Resources: 32 cores, 256 GB, 48 h each (Z2: 380 GB; the certificate basis of Z2 took 22 GB on 16 threads).
- Answers: as FRECON ("FRECON <unit> k=<k>: (T2) in family form HOLDS at 65521 and 65519" is the success line;
  "RECONSTRUCTION FAILED" and Singular time-outs are unfinished; a dropped 65521 or a G1/G2 line other than
  1/1/0 is to be reported).

## Jobs no longer needed

- FRECON hprof Bn and hprof Bs (height profiles of the degrevlex bases of Bn, Bs): the units Bs and Bn are now
  treated without a Groebner basis in Q[x, t] (`swarm/M85/theorem.md` Sec. 3: Singular's basis over Q(t), which
  takes seconds, plus Lemma E; `runs/etale_ms_Bs.txt`, `runs/bn_mp0.txt`). They may be cancelled; if they have
  finished, their "all: n:count" line is still worth a line in K84 (the size of the degrevlex form).

## RADP ((R1) of Lemma R: is the chart ideal modulo p reduced at the corner points?) -- priority 1

    swarm/M85/cluster/job.sh rad 65521 utP 16 80000 3,6,27/5,12345
    swarm/M85/cluster/job.sh rad 65521 vtP 16 80000 3,6,27/5,12345
    swarm/M85/cluster/job.sh rad 65521 rtP 16 80000 3,6,27/5,12345
    swarm/M85/cluster/job.sh rad 65519 utP 16 80000 3,6,27/5,12345
    swarm/M85/cluster/job.sh rad 65519 vtP 16 80000 3,6,27/5,12345

- What: the degrevlex basis of J = Ibar + (theta), theta = T U (T W, T Z), with t a variable modulo p (`work/ffam.py`;
  rtP: 722 elements, 70-105 s), then Singular modulo p (`work/radp.py`): R = radical(J), C = (J : R) + (boundary
  variables), and C + (t - t0) for the listed t0. Everything is modulo p; no reconstruction.
- Why: `swarm/M85/theorem.md` Sec. 4. The Groebner certificate for (T2) of the corner units with theta = product is
  out of reach (FRECON rtP: 94 % of the terms not reconstructed at 1116 bits). Lemma R replaces it: (R2) is covered
  by certificates already in hand, and (R1), reducedness of the chart ideal modulo p at the corner points, is this
  computation. With CERTP (D(3) != 0) it closes cut and cvt at the class t = 3, which is the last open piece of
  the lane's item 3 (apart from verifications that are already running).
- Local: Singular's radical of rtP modulo 65521 gave no answer in 165 s (unfinished). Its cost is not known; if a job
  runs out of time or memory, say so (unfinished), and I will write a lighter test (minimal primes of the corner
  locus only).
- Resources: 16 cores (Singular uses one), 256 GB, 48 h each. M85_SING_TMO and M85_SING_KB are the driver's defaults
  (80000 s, 60 GB); for these jobs please set M85_SING_TMO=160000 M85_SING_KB=240000000 in front of the command.
- Answers: "C = (J : radical) + (...): unit ideal: 1": J is reduced at every corner point over every t0: (R1) holds
  everywhere. "unit ideal: 0" with "over t0 = 3: ... : 1": (R1) holds at the corner points over t0 = 3 (enough for
  item 3); "over t0 = 3: ... : 0": (R1) FAILS over t0 = 3: the chart ideal is not reduced along the corner curve
  there; that is then the concrete obstruction of item 3 for this unit. "no answer": unfinished.

## FRECON3 ((T2) in family form for utT, theta = T) -- priority 1

    M85_PAR=4 swarm/M85/cluster/job.sh frecon utT 1 drl 72 8 20000

- What: as FRECON: the degrevlex basis of J_1 = I + T of the chart utT with t a variable at 72 primes (25 s per
  prime here), reconstruction, Singular over Q.
- Local: the reconstruction succeeds (172 elements, 26121 terms, 634 bits, no failures); the Singular verification
  did not finish in 3000 s (`runs/frecon_utT_k1.txt`, unfinished). The same check took 54 s for rtT (529 bits) and a
  few minutes for vtT (391 bits).
- Why: (T2f) of cut with theta = T (cut closed off the roots of its D), and the piece of hypothesis (R2) of Lemma R
  that cut needs at the class t = 3 (`theorem.md` Sec. 4).
- Resources: 32 cores, 128 GB, 24 h.
- Answers: "FRECON utT k=1: (T2) in family form HOLDS at 65521 and 65519": done. A Singular time-out: unfinished.
