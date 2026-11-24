Last updated 2026-11-24 10:24 by M83 (Claude Fable 5.2)

# M83 cluster requests

Purpose: the mod-p families that finish stratum (a) on the line g0 = 6 (`theorem.md` Sec. 8, 9; cover: nr2wt,
a2vwt, a3vwt, nr3wt, Bs, Bn, the corners of u~, v~, r~, and the triple corner of Z2) and do not fit on the
workstation. All commands run from the repository root through `swarm/ORCH/cluster/shell_job.sbatch M83 '<command>'`
(conda env qs: python-flint, sympy, Singular; msolve 0.11.0, the driver's default: the block orders of the `fam` jobs
must be the ones of the local runs). One driver: `swarm/M83/cluster/job.sh` (usage at its top). It regenerates its
inputs: the generators `swarm/M72/prior/chart72.py` and `swarm/M83/work/chart72Q.py` need
`swarm/M52/work/core_iia_L10_nr2_top_allow.json` (git-ignored, 22 MB, sha256 f45b0a4addfcc69e...) in the checkout.
Scratch: `swarm/M83/scratch` of the checkout (git-ignored) or `$M83_SCRATCH`; the jobs of one request share it
(pickles of the family bases). **The result of every job is its stdout** (a few lines: basis sizes, sha256 of the
minimal leading monomials, the roots and factors of the leading coefficients or of D(t), the verdict lines);
please copy the logs to `rounds/<round>/cluster_out/M83_<request>/`.
Arguments: `job.sh <mode> ... TH TMO`: TH = msolve threads (= the cores of the job), TMO = seconds per msolve run.
Variable orders are fixed in `swarm/M83/work/units.sh` (array ORD; free coordinates first, zg before theta, theta
last, t last of all); they are printed by each run.

Evidence level of every answer: CLAIM (one prime, one engine). Statement proved by a (T1) answer: "for every t0 in
the algebraic closure of F_65521 off the printed roots, theta^k lies in I(t0) at every boundary point of the chart
(or at the points of the localisation)", which is hypothesis (T1) of Corollary T (`theorem.md` Sec. 2).

## T1HIGH ((T1) at the orders 4 and 5 of the wt-charts nr2 and nr3) -- priority 1

Four jobs, two formulations per chart (either one suffices; they cross-check each other):

    swarm/M83/cluster/job.sh t1fam 65521 nr2wt 4 16 80000
    swarm/M83/cluster/job.sh cert  65521 nr2wt 4 16 80000
    swarm/M83/cluster/job.sh t1fam 65521 nr3wt 5 16 80000
    swarm/M83/cluster/job.sh cert  65521 nr3wt 5 16 80000

- What: `t1fam`: the block-order families (msolve -g 2 -e, t last) of J_k and J_(k+1) = I + tau^(k+1); order
  y2,y3,ys,yn3,zg,tau (nr2wt), y2,y3,ys,yn2,zg,tau (nr3wt). `cert`: one degrevlex basis of J_(k+1) with t a variable,
  then normal forms in Singular: the polynomial D(t) with D(t) tau^k in J_(k+1).
- Local: J_5 of nr2wt was killed at the 4 GB cap after 4 min (3 threads); the degrevlex form had no answer in 500 s
  (1.2 GB, 1 thread); J_6 of nr3wt was at 1.5 GB after 1 min. J_4 of nr2wt: 53 s, 75 elements, sha256 d9c59e22f40fb680;
  J_5 of nr3wt: 51 s, 62 elements, sha256 7e1113e442f97280 (the cluster run must reproduce these two lines).
- Resources: 16 cores, 128 GB, 24 h each, mit_preemptable. If a job is killed for memory: 380 GB, 32 cores.
- Answers: "T1FAM ... SAME minimal leading monomials" -> (T1) of the unit holds off the printed roots and factors;
  with the (T2) already verified (`runs/trecon_nr2wt_k4.txt`, `runs/trecon_nr3wt_k5.txt`) the unit is closed.
  "DIFFERENT" -> the order over the generic point is not k (it is at 19 parameter values, `runs/orders_at_wt.txt`):
  report. `cert`: "D(t) of degree d ... certificate ... : 1" -> (T1) off the roots of D (a sharper list).
  NO ANSWER -> unfinished.

## BSU ((T1) of the unit Bs, order 1) -- priority 1

    swarm/M83/cluster/job.sh cert  65521 Bs 1 16 80000
    swarm/M83/cluster/job.sh t1fam 65521 Bs 1 16 80000

- What: chart B_s (a2, a3, sig, n, m; boundary n = 0; 20 boundary points over a generic t): n in I + n^2.
  Order a2,a3,sig,m,zg,n.
- Local: `cert` killed at the 3 GB cap after 3 min; J_2 (block order) no answer in 140 s; J_1: 15 s, 85 elements,
  17 minimal leading monomials (sha256 7ff6a5adb3c8063d with the order of `fam5.py`; `t1fam` recomputes J_1).
- Resources: 16 cores, 64 GB, 12 h each.
- Answers: as in T1HIGH. (T2) of Bs is run locally (reconstruction with 60-72 primes).

## Z2U (the triple corner of the chart Z2: replaces the corner of q~, whose order is 6, by order 1) -- priority 1

    swarm/M83/cluster/job.sh cert  65521 Z2 1 16 80000 "U;Y"
    swarm/M83/cluster/job.sh t1fam 65521 Z2 1 16 80000
    swarm/M83/cluster/job.sh fams  Z2 1 16 20000 0 8
    swarm/M83/cluster/job.sh fams  Z2 1 16 20000 8 16
    swarm/M83/cluster/job.sh fams  Z2 1 16 20000 16 24
    swarm/M83/cluster/job.sh fams  Z2 1 16 20000 24 31
    swarm/M83/cluster/job.sh recon Z2 1 28 16 20000        # after the four fams jobs (afterany); same scratch

- What: Z2 = chart of the cone spanned by wt = (2,4,1,1,2), e'' = (0,0,1,-2,2) and e = (0,0,1,-1,1) with a2v leading:
  a2v = T^-2, a3v = V T^-4, s1v = 1/(T U Y), nr2 = R U^2 Y / T, nr3 = 1/(T^2 U^2 Y); theta = T; order V,R,Y,U,zg,T.
  `cert` with "U;Y": D(t) T in I + T^2 + (U T, Y T), i.e. (T1) at the points T = U = Y = 0. `t1fam`: the same on all
  of T = 0. `fams` + `recon`: Lemma G' over Q(t) for J_1 = I + (T) (31 primes; the families are cached as pickles
  in the scratch directory, so the recon job only reconstructs and verifies in Singular).
- Local: J_1 (block order) no answer in 100 s with 2 threads. Pointwise (6 values of t0): order of T is 1 on T = 0,
  the triple corner is one point (`runs/orders_new_units.txt`).
- Resources: 16 cores, 64 GB, 24 h each.
- Answers: cert/t1fam as above. recon: "failures 0", "G1 lead(G) in lead(std(G)): 1", "G1 lead(std(G)) in lead(G): 1",
  "G2 generators of J_k not reducing to 0 modulo G: 0 of 24" -> (T2) off the roots of the printed factors;
  "RECONSTRUCTION FAILED" -> more primes: rerun fams with indices 31 75 and recon with 72 in place of 28.

## QTT (the corner of q~ at its order 6, directly: the fallback for Z2U) -- priority 2

    swarm/M83/cluster/job.sh cert  65521 qtT 6 32 160000 "Y"
    swarm/M83/cluster/job.sh t1fam 65521 qtT 6 32 160000
    swarm/M83/cluster/job.sh fams  qtT 6 32 40000 0 8
    swarm/M83/cluster/job.sh fams  qtT 6 32 40000 8 16
    swarm/M83/cluster/job.sh fams  qtT 6 32 40000 16 24
    swarm/M83/cluster/job.sh fams  qtT 6 32 40000 24 31
    swarm/M83/cluster/job.sh recon qtT 6 28 32 40000       # after the four fams jobs

- What: chart q~ of the vertex blow-up (a2v = Up/T^2, a3v = Vp/T^4, s1v = 1/(T Y), nr2 = R Y/T, nr3 = 1/(T^2 Y)),
  theta = T, k = 6; order Up,Vp,R,Y,zg,T. Needed only if Z2U fails; it is the heaviest request (six top pieces).
- Local: not run at k = 6 (the open chart nr3wt at k = 5 takes 51 s per prime).
- Resources: 32 cores, 256 GB, 48 h each.
- Answers: as in Z2U.

## RECON72 ((T2) of the units Bs, Bn, cut, cvt: Lemma G' for J_1 with 72 primes) -- priority 1

    swarm/M83/cluster/job.sh recon Bs  1 72 16 900
    swarm/M83/cluster/job.sh recon Bn  1 72 16 900
    swarm/M83/cluster/job.sh recon utT 1 72 16 900
    swarm/M83/cluster/job.sh recon vtT 1 72 16 900

- What: Lemma G' over Q(t) for J_1 = I + (theta) of the charts B_s, B_n (theta = n) and u~, v~ (theta = T): the
  block-order family at 75 primes (65521, 65519, 1000003 and 72 31-bit primes; 1 to 15 s each on the workstation),
  Chinese remaindering and rational reconstruction, verification in Singular over Q(t). One job per unit, each with
  its own scratch directory (each generates its 75 line systems, 6 s apiece).
- Local: with 28 primes the reconstruction FAILED for Bs and for utT (coefficients above the 434-bit bound;
  `runs/trecon_Bs_k1.txt`, `runs/trecon_utT_k1.txt`); rtT passed with 28 primes (387 bits; `runs/trecon_rtT_k1.txt`,
  Singular took 3 min). The local runs with more primes were stopped at the wrap-up (the lane was told to hand back).
- Resources: 16 cores, 64 GB, 12 h each.
- Answers: "failures 0", "G1 lead(G) in lead(std(G)): 1", "G1 lead(std(G)) in lead(G): 1", "G2 generators of J_k
  not reducing to 0 modulo G: 0 of 24" -> (T2) of the unit off the roots of the printed factors: with the (T1)
  certificates already found (`runs/cert_corners_65521.txt`, `runs/cert_order1_65521.txt`) the units cut, cvt and
  Bn are closed; Bs then needs only BSU. "RECONSTRUCTION FAILED" -> the coefficients exceed 1116 bits: unfinished
  (the list CRT_MORE in `work/units.sh` would have to be extended). A G1 or G2 line other than the above -> J_1 of
  the chart is not flat over Z_(p)[t] generically: report (the unit then needs a localised criterion).

## Earlier prepared requests (N1PLANE, JKPLANE): not registered, see `result_cp1.md` Sec. "Next steps"; their
commands are in the history of this file (commit a0c9d21 and before).
