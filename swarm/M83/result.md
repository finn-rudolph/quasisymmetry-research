Last updated 2026-11-24 10:40 by M83 (Claude Fable 5.2)

# M83 result (extension after checkpoint 1): stratum (a) on the line g0 = 6

The first result is `result_cp1.md`; the checkpoint review is `CHECKPOINT_1.md`. This file reports the extension
(brief: close stratum (a) on the line g0 = 6 off a finite list of t; the special values 1 and 2/3; (H0) exactly; the
step UNIT(B, AN) => UNIT(N)). The lane was told to wrap up while its cluster jobs were still running: **Sec. 5 says
how to put their answers in.** Evidence words of `rules/COMMON.md`; nothing here is refereed; "closed" means CLAIM
(one prime p = 65521 for the mod-p halves, one engine per step, lemmas unrefereed). (ii-a) is NOT proved; no fact
changes. Lemmas and the cover: `theorem.md` (Sec. 0 Lemma S and (H0); Sec. 6 item 1; Sec. 8; **Sec. 9: the cover that
is being finished**). Memory: `NOTES.md`. Scripts `work/`, driver `cluster/job.sh`, logs `runs/`.

## 0. Summary

- **Stratum (a) on the line g0 = 6 is reduced to ten units and two emptiness statements** (theorem.md Sec. 9.2: a
  chain of Lemma V and two uses of Lemma V'). As they stand: **5 units closed** (a3vwt, a2vwt, nr3wt, nr2wt, crt), both
  emptiness statements hold over the whole line, **5 units have one or both halves pending on the cluster** (Bs, cut, cvt, Bn: (T2); Z2: both). No unit has failed for a mathematical reason. The line is
  closed (CLAIM) when the pending jobs of Sec. 5 answer as expected.
- **All high order sits on one point and one curve** of the boundary of M72's weights wt = (2, 4, 1, 1, 2): the point
  Pb (order 4) and Lambda' = {a2v = a3v = nr2 = 0} (order 5 to 9). In charts adapted to the rays e = (0, 0, 1, -1, 1) and
  e'' = (0, 0, 1, -2, 2) the order is 1. The checkpoint's "no fan is needed" is true, but the fan pays: order-1 units
  cost seconds to minutes; at order 4 the family of nr2wt did not fit in 4 GB here, and the corner of q~ at order 6
  costs minutes per prime on 32 cores.
- **(H0) is exact on the line** and **UNIT(B, AN) => UNIT(N) is written** (Lemma S): Sec. 4.
- New tool: **Lemma C / `work/t1cert.py`**: (T1) as one polynomial D(t) with D(t) theta^k in I + theta^(k+1) (+ a
  localisation). It gives short exceptional lists (D = 1 for a3vwt, a2vwt, nr2wt, Bn, Bs: no exceptional t at all for their (T1)).
- t = 1: no longer special for the charts at infinity; it remains excluded only through a leading coefficient
  of the family of Bs. t = 2/3 (g0 = 9h0) stays excluded (a3vwt, nr2wt, cvt). The eight escape places of the
  stage-9 cover on this line (31962, 16089, 17766, 30594, 42376, 31325, 11923, 54288) are NOT exceptional for any
  unit as the lists stand (Sec. 3).

## 1. Method added in the extension (theorem.md Sec. 6 item 1, Sec. 8, Sec. 9)

1. *Overlap*: a boundary point with x_c-coordinate != 0 lies in the chart c; it needs to be closed in one chart.
2. *Lemma V'* (weighted blow-up of a bad locus): a zero reducing to the locus is an integral point of one chart of
   the blow-up; if the leading coordinate is not tau it reduces to the corner {T = U = 0}.
3. *Empty corners*: where the chart ideal modulo p has no zero, nothing reduces; a mod-p check suffices.
4. *theta = T*: where all components of the zero set lie in T = 0 (the strict transform of the old boundary),
   Corollary T is used with theta = T: J'_k = I + T^k are top pieces of ONE grading.
5. *Lemma C* (theorem.md Sec. 9.1): D(t) theta^k in I + theta^(k+1) + (h_j theta^k) modulo p gives (T1) at every point
   of {theta = 0} where the h_j vanish, for every t0 with D(t0) != 0. One degrevlex basis with t a variable (msolve)
   and normal forms (Singular).
6. *Lemma G'* with a basis reconstructed from msolve bases at 28 (or 72) primes and verified in Singular over Q(t)
   (`work/trecon.py`; now with the exact rows, `work/rows_full.py`).
7. *Where to blow up and with which weights*: the transversal Newton data of the rows along the locus of high order
   (minimal monomials in the transversal variables); along the axis of the chart nr3 they are quasi-homogeneous for
   (tau; y2, y3, yn2) = (1; 2, 4, 3), which is the ray e''.

## 2. The cover and the status of its units (line g0 = 6; p = 65521; rows over Q exact)

The cover (proof: theorem.md Sec. 9.2; cones checked by `work/cover.py` on a box): a non-integral zero is an
integral point of a wt-chart (Lemma V); a3v, nr2 or a2v leading: units a3vwt, nr2wt, a2vwt; nr3 leading: nr3wt (on
its axis); s1v alone leading: blow-up of the vertex with weights (1; 2, 4, 2, 1): unit Bs, or a corner point of u~,
v~, r~ (units cut, cvt, crt), or the origin of q~; there a second blow-up with weights (1; 2, 4, 3): unit Bn, or the
triple corner of Z2 (those of Z3 and ZN give nothing new). Chart formulas: `work/units.sh`.

| unit | chart; theta; k; where it is used | (T1) modulo p | (T2): Lemma G' over Q(t) | status |
|---|---|---|---|---|
| a3vwt | wt-chart a3v; tau; 1; every boundary point | done: D = 1 (`runs/cert_order1_65521.txt`); also J_2 = J_1 (`runs/batch_t1_65521.txt`) | done: 29 leading monomials (`runs/trecon_a3vwt_k1.txt`) | **closed** |
| a2vwt | wt-chart a2v; tau; 4; boundary points with yn2 = 0 (the others lie in the chart nr2) | done: order 1 there, D = 1 localised at yn2 = 0 (`runs/cert_order1_65521.txt`) | done: 61 leading monomials (`runs/trecon_a2vwt_k4.txt`) | **closed** |
| nr3wt | wt-chart nr3; tau; 5; the axis y2 = y3 = yn2 = 0 (the others lie in the charts above) | done twice: J_6 = J_5, 24 minimal leading monomials, sha256 7e1113e442f97280: local (`runs/batch_t1_65521.txt`) and cluster job 30349428 (`rounds/R10/cluster_out/M83_T1HIGH/T1HIGH_30349428.txt`) | done: 23 leading monomials (`runs/trecon_nr3wt_k5.txt`) | **closed** |
| nr2wt | wt-chart nr2; tau; 4; every boundary point (order 4 only at Pb) | done: D = 1, cluster job 30349426 (`rounds/R10/cluster_out/M83_T1HIGH/T1HIGH_30349426.txt`; 189 basis elements, 569 s, 3.1 GB) | done: 33 leading monomials (`runs/trecon_nr2wt_k4.txt`) | **closed** |
| Bs | chart B_s; n; 1; every boundary point (20 over a generic t) | done: D = 1, cluster job 30349430 (`rounds/R10/cluster_out/M83_BSU/BSU_30349430.txt`; 269 basis elements, 218 s, 4.1 GB; locally it was killed at the 3 GB cap) | **pending: RECON72** job 30350453 (28 primes: reconstruction failed, `runs/trecon_Bs_k1.txt`) | (T2) pending |
| cut | corner T = U = 0 of u~ (chart utT); T; 1 | done: D of degree 9, localised at U = 0 (`runs/cert_corners_65521.txt`) | **pending: RECON72** job 30350455 (28 primes: reconstruction failed, `runs/trecon_utT_k1.txt`) | (T2) pending |
| cvt | corner T = W = 0 of v~ (chart vtT); T; 1 | done: D of degree 9, localised at W = 0 (same log) | **pending: RECON72** job 30350456 (local run with 28 primes: reconstruction without failures, 424-bit coefficients, 44 leading monomials, (G'1) passed, (G'2) not reached: Singular stopped at the wrap-up, `runs/trecon_vtT_k1.txt`) | (T2) pending |
| crt | corner T = Z = 0 of r~ (chart rtT); T; 1 | done: D of degree 8, localised at Z = 0 (same log) | done: 24 leading monomials, 387-bit coefficients (`runs/trecon_rtT_k1.txt`) | **closed** |
| Bn | chart B_n; n; 1; every boundary point | done: D = 1 (`runs/cert_order1_65521.txt`) | **pending: RECON72** job 30350454 (not run locally) | (T2) pending |
| Z2 | chart Z2 of the cone (wt, e'', e); T; 1; its triple corner T = U = Y = 0: the one point R = 0, V = -2/(3t) | **pending: Z2U** jobs 30349452, 30349455 | **pending: Z2U** jobs 30349457/59/61/62, 30349463 | both pending |
| (ZN) | triple corner of ZN | no zero over the whole line: UNIT with t an unknown (`runs/corner_Z_line.txt`) | not needed | **done** |
| (Z3) | triple corner of Z3 | its zeros are R = 0, W^2 = -3t/2; with W = 0 added: UNIT (same log), so they lie in Z2 | not needed | **done** |
| cqt (fallback for Bn + Z2) | corner of q~ (chart qtT); T; 6 | done: J_7 = J_6, 25 minimal leading monomials, sha256 bbfcbd0548dcaf8a, cluster job 30349465 (`rounds/R10/cluster_out/M83_QTT/QTT_30349465.txt`) | pending: QTT jobs 30349466-69, 30349470 | only needed if Z2U fails |

Orders: pointwise at 5 to 19 parameter values (`runs/orders_at_wt.txt`, `runs/corner_orders_at.txt`,
`runs/orders_new_units.txt`, `runs/orders5_wt.txt`). The units of the w-cover closed earlier (nr2w, a2vw, vT,
corners of u, r; theorem.md Sec. 8.1-8.2) remain valid statements and are not needed by this cover.

## 3. The exceptional values of t

For a unit: the roots modulo p of (a) the leading coefficients of the basis over Q(t), (b) the leading coefficients of
the family of J_k modulo p, (c) D(t) (or the leading coefficients of the family of J_(k+1)); the guards t = 0, -3/4
are excluded throughout. `work/lists.py` collects them from the logs and files; the parts are stored in
`runs/lists_65521.json`, the printout is `runs/lists_65521.txt` (every factor explicitly, modulo p).
As the lists stand (nine units; Z2 is missing, and so are the parts (a) of the units whose (T2) is pending):
- union over the nine units computed: 103 irreducible factors modulo 65521 (59 linear, i.e. 59 residues t0 in F_p; 44 of
  degree 2 to 60, the three largest, of degree 38, 47, 60, from the family of Bn): 372 values in the algebraic closure;
- per unit: a3vwt 12 factors, a2vwt 10, nr3wt 15, nr2wt 5, crt 13, cut 20, cvt 28, Bn 18,
  Bs 21 (parts (a) pending where (T2) is pending; in the units computed (a) and (b) coincide, so they should add nothing);
- exceptional among the values tested: 3 (all nine units), 6 and 27/5 (Bs, Bn and the three corners), 9/4 (a3vwt, a2vwt,
  the corners), 2/3 (a3vwt, nr2wt, cvt), 21/8 (a3vwt, cvt), 15/4 (a2vwt, cut), 3/4 (crt, cvt), 27/4 (nr3wt), 1 (Bs only);
- NOT exceptional: the eight escape places of the stage-9 cover on this line, 31962, 16089, 17766, 30594, 42376, 31325,
  11923, 54288 (`PRIOR_ART.md` Sec. 3.2), and 5/2, 2.
In the lists the corner units appear under their chart names: crt = rtT, cut = utT, cvt = vtT.
Small rational names of the residues ("-114/115") are only names of elements of F_p.

## 4. (H0), UNIT(N), and the special values 1 and 2/3

- (H0) on the line, **exact**: `work/chart72Q.py` is the generator with rational arithmetic. Its 23 rows over Q[t]
  reduce to the generator's rows at 65521, 65519, 1000003, 2147483629 term by term, and the reconstructed pieces used
  before equal the exact ones (`runs/h0_exact.txt`). The plane is not addressed.
- Lemma S (theorem.md Sec. 0): UNIT(B) and UNIT(AN) give UNIT(N) (a ring in which L is a unit and nilpotent is 0).
  It uses the generator's docstring for steps 3 and 4 (read, not re-derived).
- t = 1 (g0 = 6h0): special only for the w-chart nr2 of checkpoint 1; in the cover of Sec. 2 it is exceptional only
  for Bs, through part (b) (a leading coefficient of the family of J_1); whether that is an artefact of the basis
  is not decided.
- t = 2/3 (g0 = 9h0): exceptional for a3vwt, nr2wt and cvt. Not closed. (In the w-closure C_a leaves the chart nr2
  there; the Groebner criterion at the rational point itself holds in the chart nr2, `runs/exact_point_nr2_k3.txt`.)

## 5. Pending cluster jobs: how to put the answers in

All jobs run `swarm/M83/cluster/job.sh` from a worktree pinned to commit 765ee61 (requests and commands:
`cluster/README.md`). Logs arrive as `rounds/R10/cluster_out/M83_<request>/<request>_<job id>.txt` (a sacct header,
then the job's stdout); `swarm/sw jobs M83` lists the SUB and OUT rows. Every answer is a CLAIM (one prime, one
engine) until the cluster-result check. Lines quoted below are printed verbatim by the scripts.

**General procedure for one finished job.** (1) Read the log; find the verdict lines listed under its request.
(2) Change the cell of the unit's row in the table of Sec. 2 (and in the copy in theorem.md Sec. 9.3) from
"pending" to "done: <what>, cluster job <id> (<log path>)"; set the status to **closed** when both halves of the unit
are done. (3) Add the exceptional values with `work/lists.py` (the command is given per request; it loads and saves
`runs/lists_65521.json`; redirect the printout to `runs/lists_65521.txt`), and refresh the numbers in Sec. 3.
(4) When all ten units are closed (or cqt in place of Bn and Z2), replace the first bullet of Sec. 0 by "stratum (a)
on the line g0 = 6 is closed off the list of Sec. 3 (CLAIM)" and say so in theorem.md Sec. 9.3; the statement then
proved is at the end of this section. A job that was killed or printed "NO ANSWER"/"unfinished" is unfinished, not a
result: the unit stays pending.
The lists.py call (one line; add the unit arguments given below; AT is any list of values to test):

    swarm/sw run M83 swarm/M83/work/lists.py 65521 --load swarm/M83/runs/lists_65521.json <UNIT ARGUMENTS> --save swarm/M83/runs/lists_65521.json --at 31962,16089,17766,30594,42376,31325,11923,54288,5/2,2,6,3,2/3,1,9/4,21/8,15/4,27/5,3/4,27/4 > swarm/M83/runs/lists_65521.txt

### T1HIGH: (T1) of nr2wt (order 4) and of nr3wt (order 5)
- 30349428 (nr3wt t1fam): **done**, in the table. 30349429 (nr3wt cert): a cross-check only. Success: the line
  "D(t) of degree d with D(t) theta^5 in J_6; certificate reduce(D theta^k, G) == 0: 1": then (T1) of nr3wt also holds
  off the roots of D; record it in the nr3wt row as a second confirmation (unit argument
  `nr3wt:5:d=rounds/R10/cluster_out/M83_T1HIGH/T1HIGH_30349429.txt`; note that lists.py takes the UNION of all parts,
  so adding D cannot shorten the list: to use D INSTEAD of the family of J_6, remove the "(c)" and "(b/c)" entries of
  "nr3wt:5" from the json first). Failure of this job changes nothing.
- 30349426 (nr2wt cert): **done, in the table**: "D(t) of degree 0 with D(t) theta^4 in J_5; certificate
  reduce(D theta^k, G) == 0: 1", D = 1: (T1) of nr2wt holds at every t0 (guards excepted); the unit nr2wt is closed.
  Already in `runs/lists_65521.json` (it adds no value).
- 30349424 (nr2wt t1fam): now only a cross-check. Success: "T1FAM nr2wt k=4 p=65521: SAME minimal leading monomials
  for J_4 and J_5 (sha256 d9c59e22f40fb680)" (its first family line must repeat the local one: 75 basis elements, 34
  minimal leading monomials, that sha256): record it in the nr2wt row as a second confirmation; do NOT add its roots
  to the list. "DIFFERENT" would contradict the certificate: report it. No answer: nothing changes.

### BSU: (T1) of Bs (order 1)
- 30349430 (cert): **done, in the table**: "D(t) of degree 0 with D(t) theta^1 in J_2; certificate reduce(D theta^k, G)
  == 0: 1", D = 1: (T1) of Bs holds at every t0 (guards excepted); already in `runs/lists_65521.json` (it adds no
  value). The unit Bs is closed when RECON72 has given its (T2).
- 30349450 (t1fam): now only a cross-check. Success: "T1FAM Bs k=1 p=65521: SAME minimal leading monomials for J_1
  and J_2 (sha256 e8f2a57933599fc7)" (the local J_1: 85 basis elements, 17 minimal leading monomials, that sha256):
  record it in the Bs row as a second confirmation; do NOT add its roots to the list (D = 1 is the sharper
  statement; lists.py takes unions). "DIFFERENT" would contradict the certificate: report it. No answer: nothing
  changes.

### RECON72: (T2) of Bs, Bn, cut (chart utT), cvt (chart vtT)
- Jobs: 30350453 (Bs), 30350454 (Bn), 30350455 (utT, i.e. cut), 30350456 (vtT, i.e. cvt); one job per unit,
  `job.sh recon <unit> 1 72 16 900`, each with its own scratch directory.
- Success, for each unit: "reconstructed from 72 primes ...; failures 0 (must be 0)", "divisible by 65521: False",
  "terms whose support differs ...: 0 (must be 0)", "G1 lead(G) in lead(std(G)): 1", "G1 lead(std(G)) in lead(G): 1",
  "G2 generators of J_k not reducing to 0 modulo G: 0 of 24", then the factors of the leading coefficients.
  Then **(T2) of that unit holds**: Bn, cut, cvt are closed ((T1) is done); Bs is closed if BSU succeeded.
  Unit arguments: `Bs:1:ql=<log>`, `Bn:1:ql=<log>`, `utT:1:ql=<log>`, `vtT:1:ql=<log>`.
- "RECONSTRUCTION FAILED (more primes needed)": the coefficients exceed 1116 bits; unfinished; extend CRT_MORE in
  `work/units.sh` and rerun with more primes. A "primes with another structure ... dropped" line is harmless as
  long as "failures 0" follows. A G1 or G2 line different from the above: J_1 of that chart is not flat over
  Z_(p)[t] at the generic t: the unit needs more than this computation (a localised criterion at its points);
  say so and leave it open.
- If "divisible by 65521: True" appears: the place 65521 is a bad prime of that basis: the unit is open at this
  prime (take 65519 for the whole cover or another basis).

### Z2U: both halves of Z2 (order 1 at its triple corner)
- 30349452 (cert, localised "U;Y"): success "D(t) of degree d with D(t) theta^1 in J_2; certificate ... == 0: 1":
  **(T1) at the triple corner**. Unit argument `Z2:1:d=rounds/R10/cluster_out/M83_Z2U/Z2U_30349452.txt`.
- 30349455 (t1fam): success "T1FAM Z2 k=1 p=65521: SAME minimal leading monomials for J_1 and J_2": (T1) on all of
  T = 0. It also carries part (b) of the list (its line "k = 1"): unit argument
  `Z2:1:fl=rounds/R10/cluster_out/M83_Z2U/Z2U_30349455.txt:1` (and `...:2` in addition if the cert job failed).
  If this job does not reach its "k = 1" line, part (b) has to come from a run of `job.sh fam 65521 Z2 1 16 20000`
  (the fams jobs cut their lines at 300 characters).
- 30349457, 30349459, 30349461, 30349462 (fams) only fill the scratch directory; 30349463 (recon) gives **(T2)**:
  success lines as in RECON72 with "reconstructed from 28 primes". Unit argument
  `Z2:1:ql=rounds/R10/cluster_out/M83_Z2U/Z2U_30349463.txt`. "RECONSTRUCTION FAILED": rerun
  `job.sh fams Z2 1 16 20000 31 75` and `job.sh recon Z2 1 72 16 20000` in the same scratch directory.
- With (T1) from either of the first two and (T2): **Z2 closed**; together with Bn this closes step 5 of the cover
  and QTT is not needed.

### QTT: the fallback for Bn + Z2 (corner of q~ at order 6)
- 30349465 (t1fam, k = 6 against 7): **done, in the table**: "T1FAM qtT k=6 p=65521: SAME minimal leading monomials
  for J_6 and J_7 (sha256 bbfcbd0548dcaf8a)" (61 basis elements each, 238 s and 420 s on 32 threads): (T1) of cqt
  holds off the roots of the leading coefficients of both families (J_6: -173/76, -191/60, -213/40, -98/129, 149/53,
  152/153, 3, 3/4, 9/4 and factors of degree 2, 2, 3, 9; J_7: in addition 270/91 and a factor of degree 11).
  30349464 (cert "Y") would give the same half with a shorter list ("D(t) of degree d with D(t) theta^6 in J_7;
  certificate ... == 0: 1"); its failure changes nothing.
- 30349466-30349469 (fams) fill the scratch directory; 30349470 (recon, k = 6) gives **(T2) of cqt**: the success
  lines of RECON72 with "reconstructed from 28 primes" and "0 of 24". Then the unit cqt is closed, and in the cover
  (theorem.md Sec. 9.2) step 5 may be replaced by "unit cqt at the corner points of q~" (the alternative stated at the
  end of 9.2): the rows Bn, Z2, (ZN), (Z3) of the table are then not needed. qtT is NOT in `runs/lists_65521.json`
  (it is not part of the cover as it stands); if cqt is used, add it with the unit argument
  `qtT:6:ql=rounds/R10/cluster_out/M83_QTT/QTT_30349470.txt,fl=rounds/R10/cluster_out/M83_QTT/QTT_30349465.txt:6,fl=rounds/R10/cluster_out/M83_QTT/QTT_30349465.txt:7`
  (or `d=<cert log>` in place of the second fl) and take Bn and Z2 out of the union by hand.
- If Z2U succeeded, QTT is a cross-check of the same corner; its failure changes nothing.

### What remains open
- **If every job succeeds:** stratum (a) on the line g0 = 6 is closed, i.e. (CLAIM, p = 65521) *for every algebraic t,
  integral at the place, whose reduction is not 0, -3/4 or a root of the list of Sec. 3, the rows of chart N over
  (t, 6) have no non-integral zero with nr2 != 0*. Open on the line after that: the excluded residues (2/3, 3, 6, 9/4,
  15/4, 27/5, 21/8, 3/4, 27/4, 1 and the others of `runs/lists_65521.txt`; each needs another prime or a local
  argument); the strata of theorem.md Sec. 6 other than (a): (u) rests on the UNIT of M52/M61 (CLAIM), (n) on (n1)
  (holds on this line modulo 65521, CLAIM, checkpoint 1), (c1)-(c3) (t not integral or a guard in the maximal ideal)
  are not analysed; the referee of the lemmas (new: Lemma C, Lemma V' chain of Sec. 9.2, Lemma S); a second prime and
  a second engine for the grades; steps 3-4 of the generator behind (H0) are read, not re-derived. The plane is the
  next size.
- **If Z2U and QTT both fail:** open is exactly step 5 of the cover without Bn: the zeros that reduce to the origin
  of q~ and are not integral in B_n, i.e. valuation vectors in the interior of the cone spanned by wt, e'' and e with
  a2v and a3v leading at the wt-rate and a3v/a2v^2 -> -2/(3t), nr2 below it (one boundary point c0 of Z2 over each
  t). Pointwise the order of T there is 1 (`runs/orders_new_units.txt`), so this would be a matter of computing
  size (other variable orders for Z2 or Z3, or the chart Z3), not of a new idea, unless the recon job reports a G1
  or G2 failure.

## 6. What failed or is unfinished

- Local families at high order: J_5 of nr2wt (block order) killed at the 4 GB cap; degrevlex with t a variable no
  answer in 500 s (the cluster needed 569 s on 16 threads and 3.1 GB, and gave D = 1). (J_6 of nr3wt had finished locally; a note of mine in
  `runs/batch_t1_65521.txt` said otherwise and is corrected there.)
- Reconstruction with 28 primes failed for Bs and utT (coefficients above 434 bits); the reruns with 72 primes and
  the run for Bn were not started locally because of the wrap-up: RECON72. The local vtT run (28 primes) reconstructed without failures and passed (G'1); its (G'2) reduction was stopped by the lane after 12 minutes of Singular: unfinished (`runs/trecon_vtT_k1.txt`).
- Local certificates: Bs was killed at the 3 GB cap (the cluster needed 4.1 GB and gave D = 1); the localised forms
  for nr2wt at Pb and nr3wt on its axis were prepared (`work/batch_local4.sh heavy`) and not run.
- Toric charts with two or three boundary variables are heavy: X2 (cone (wt, e'')) at k = 1 gave no answer in 300 s
  in either form, Z2 none in 100 s; the corner charts of the vertex blow-up are cheap (1 to 9 s per prime).
- The w-chart a3v (order 4): Lemma G' failed at 28 primes; superseded (a3vwt has order 1).
- The cover of 8.3 with orders 4, 4, 5, 6 is superseded by Sec. 9 (same charts, order 1 where the unit is used, and
  Bn + Z2 for the corner of q~).
- Raw core over the line: stopped at 2.6 GB (unfinished); in `runs/raw8.txt` the lines "part off L" are wrong (a
  bug in `work/raw8.py`: the first generator of the saturation was read as the ideal); the route is not pursued.
- The machine was suspended 22:05-06:54; run times that span it are meaningless.
- Mistakes of mine without effect on results: a pattern kill that killed my own shell; outer `timeout` wrappers
  that left processes behind (killed by PID); file headers with times typed by hand (corrected from `date` at
  10:17); an in-place edit of `cluster/job.sh` during a local run (two "syntax error" lines at the end of
  `runs/trecon_rtT_k1.txt`, after the result).

## 7. What this says about the structure (heuristic unless marked)

- The ghost structure at infinity of the stage-10 rows is organised by three rays: wt = (2, 4, 1, 1, 2) (M72's),
  e = (0, 0, 1, -1, 1) and e'' = (0, 0, 1, -2, 2). The last two are raw-finite directions (nr2 -> 0 with S = s1v nr2
  finite, resp. S -> 0 and N = nr3 nr2 finite): they come from the blow-up of L that the ratio chart is, not from
  infinity of the raw space. In adapted charts every boundary zero has order 1 (pointwise, 5-19 values): the ghost
  is "thin" (M46's L0 = 0 situation) everywhere on this line, except at Pb.
- Pb = (a2v/nr2^2, s1v/nr2) = (-16/3, -16/3), independent of t, is the one place of higher order (4 in wt, 3 in
  the w-chart): the component C_b of checkpoint 1. It is the only non-toric feature found (the rows are linear in
  all five local coordinates there, so no weighting of the coordinates resolves it).
- The exceptional values are few small rationals shared by several units (3, 6, 9/4, 27/5, -98/129, 2/3) plus
  factors that look like artefacts of the bases; 3, 6, 27/5 are where corner zero sets jump (at t = 3 the corners
  of u~, v~, q~ carry curves).

## 8. New ideas, unexplained observations

- (idea) Lemma X (extension across a divisor; NOTES.md): if M[1/U] is p-torsion-free and U is a nonzerodivisor on
  M/pM then M is p-torsion-free. It would reduce (T2) at a corner to the open chart plus a mod-p statement; not
  used because the family form of "U nonzerodivisor" costs as much as the direct check.
- (idea) lists by D(t) instead of leading coefficients for every unit ((T1) part), and a flatness test by constant
  length for the finite boundary schemes (Bs: 20 points), would shrink the excluded set.
- (observation, unexplained) D(t) is the same polynomial of degree 9 for the corners of u~ and v~ and divides it
  for r~ (degree 8, without the root 3); the values 27/5, 6, -98/129 and two quadratics recur in Bn and Bs.
- (observation) the triple corner point of Z2 is a3v = -2/(3t) a2v^2 with nr2 below: a rational curve of
  would-be asymptotics in t, like C_a = (-76, 68)/(9t - 6) in the w-closure.

## Next steps

1. **Put in the cluster answers** (Sec. 5); an hour once they are there. If a reconstruction needs more primes,
   one more cluster round.
2. **Referee** theorem.md Sec. 9 (Lemma C; the chain of 9.2 with its two uses of Lemma V'; the use of k = 4 where the
   order is 1) together with Sec. 0 (Lemma S) and Sec. 2-3 (Lemma N, G'): two hours.
3. **The excluded residues**: repeat the mod-p halves at 65519 (the bases over Q(t) are the same): a value excluded
   at both primes is a real special value; then t = 2/3 and t = 3 need the local analysis of theorem.md Sec. 6 item 3.
4. **Pb in the plane**: the point is independent of t on the line; check that it is independent of (h0, g0) and
   whether the order stays 4: it is the only place where the cover of the plane needs more than order 1.
5. **The plane**: the same ten units over Q(h0, g0); all of them order 1 except nr2wt, a2vwt, nr3wt, which can be
   replaced by order-1 units off Pb and the axis (the localised certificates of `work/t1cert.py`). Cluster.
