Last updated 2026-11-20 20:40 by the cluster-result checker (Claude Opus 5.5)

# M48 review (round 8): (AX0)(i) at stage 10 for all (h, s, g_1), mod p

I read MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, `cluster/README.md`, `cluster/gen10.sh`, `j48.py`,
`core.py`, `chart.py`, `chartB_sub.py`, `census_plane.py`, `census10.sh`, `solvefile.py`, `symtest.py`,
`ax0_adapted48.py`, the run files, `rounds/R8/cluster_out/M48_C10SYM/C10_65521_B.txt`, the M48 rows of
`rounds/R8/JOBS.md`, and M34 `theorem.md` Sec. 3-4 and `ax0_par.py`.
- Reruns were made on a scratch copy (`.../scratchpad/ref_M48/work`), on cores 12-15. Each run used at most 0.4 GB, and
  all my processes have ended.
- My own scripts are not in git: `scripts/rawcheck.py` (the raw system: the g1 slot and the unknowns without a pivot)
  and `scripts/chartcheck.py` (it parses the two cluster inputs independently and checks that they cover h s g1 != 0).

## Verdicts

1. **g_1 as a parameter and the stage-10 core** (Lemmas 1-2, `j48.build_raw`, `j48.eliminate`). **ACCEPTED** (an
   exact construction mod p; the reductions are elementary).
   - **The code, read line by line.** A pivot is the v-coefficient of a row of degree 1 in v. It must be a single term
     in (h, s, g1) only. The substitution is fraction-free: cf^d g(v = -r/cf). Only parameter-monomial content is
     divided out; non-monomial content is kept, which is sound for a `[1]`.
     - The variable slot that becomes g1 (omega) is empty before the promotion: no raw equation at stage 6 or 8
       contains it (`rawcheck.py`). So g1 occurs only in g1poly - g1 = 0.
   - **The pivots.** All 18 symbolic pivots are constants times s, h, s g1 or h s g1. The guards are exactly h, s and
     g1, and nothing is non-monomial.
   - **Rebuild.** I rebuilt the core at 65521 and at 101 (106 s each) and the h = 0 core (16 s). Pivots, degrees and
     term counts are identical to the lane's.
     - The chart inputs I regenerated are byte-identical to the cluster's: sha256 6b25c452... (B) and 14e4d06d... (AN).
     - The h = 0 input is byte-identical to the lane's (1bcf554f...).
   - **Equivalence with the raw stage-10 system on U = {h s g1 != 0}.** It holds, with one correction (Errors 1).
     - k8v1 leaves the system without a pivot. It occurs in 6 raw rows, always with coefficient const*(2h + s) and in
       fixed proportion to k8v0, so it drops out when k8v0 is eliminated.
     - So k8v1 is a free coordinate of the fibre. The projection from raw zeros to core zeros is onto, with affine
       fibres. Emptiness is equivalent, and emptiness is all that the lane uses.
     - 2h + s is never a pivot, so it is not a hidden guard.
   - **Cross-check against M34's raw formulation** (`ax0_par.py`, g_1 free with a guard, no M48 code), stage 9 mod 101.
     The census hits of the core, (68, 8) and (23, 5), have exactly one jet in msolve and in Singular. (4, 8) is unit
     in both.
2. **The charts** (Lemmas 3-5). **ACCEPTED.**
   - My parser of the cluster inputs (`chartcheck.py`) checks the following.
     - AN = the 17 core polynomials + zg0 h s g1 Q - 1.
     - B = the same 17 with E0 replaced by r0 and Q, plus zg0 h s g1 - 1.
     - E0 = c h^3 g1 Q k3v1 + r0.
     - Q is irreducible mod 65521.
   - So the two charts cover h s g1 != 0 completely. Any factor Q of the k3v1-coefficient would do; this Q is the one
     that makes chart B cheap.
   - Every line was run on both charts with the same E0 and the same single Q (I checked the run files). Subsets of the
     core (`--maxdeg 20`) are sound for a `[1]` (Lemma 4).
3. **Sign symmetry** (h, s, g1, k3v1) -> -(h, s, g1, k3v1) of the core. **ACCEPTED as a fact mod p.**
   - The lane checked it at 65521 and 65519. I reran `symtest.py` at the five census primes 101, 103, 107, 109 and
     113, and it holds there too.
   - It is not shown over Q, and nothing needs it there.
4. **Lines s = 1 and s = 2** (h and g1 symbolic), mod 65521 and 65519. **CLAIM.**
   - I did not rerun them (12-21 min and 2 GB per chart AN).
   - The logs are consistent: unit answers, the same E0 and Q in both charts, and `-l 44` only at p > 2^15, which is
     sound for a `[1]`.
5. **Line h = 1** ((s, g1) symbolic; the symbolic core specialised at h = 1, which is valid because the pivots are
   monomials). **CLAIM, two primes; reproduced** at 65521.
   - msolve: chart B `[1]` in 1.5 s; chart AN `[1]` in 31 s on all 17 equations (all have degree <= 19 at h = 1),
     0.19 GB.
   - Singular `std` (input written from the flint polynomials, not through qslib): chart B `[1]` in 37 s. Chart AN gave
     no answer: Singular stopped with "no more memory" after 479 s, under the 3 GB address-space cap.
6. **Guard locus h = 0** ((s, g1) symbolic), mod 65521 and 65519. **CLAIM, two primes; reproduced** at 65521: native
   `[1]` in 101 s, 386 MB.
7. **Second engine** (model A = M35's `pcross`, its own writer; msolve and Singular on text converted by `ms2sing.py`).
   **CLAIM (a K40 leg, on slices).**
   - **Reproduced at (91, 1) mod 101.** At stage 9 both solvers give vdim 1, one jet (so the leg detects non-units).
     At stage 10 both give unit (14 s and 5 s).
   - At that jet model A's g_M is +1/8 and model J's g1 is -1/8. This is a sign convention between the two
     definitions; it is immaterial for g1 != 0.
   - The symbolic objects (lines, the full core) have one engine, model J. Their only solver-independent leg is my
     Singular run on the line h = 1.
8. **Census** (27,924 points at p = 101-113, stage 10). **CLAIM (census).**
   - The tallies check out from the run files: 50, 51, 53, 54 and 56 rows, with h running over 1..p-1 in each. Every
     point is unit; there are no hits and no missing answers. The half plane is valid by item 3 at those primes.
   - My reruns at 101:
     - stage-10 rows s = 1 and s = 8: 200 points, all unit (0.11 s each);
     - stage-9 control row s = 8: hits at h = 68, 73, 97, as the lane found.
   - **Reading.**
     - The census rules out a component of the exceptional set that is defined over Q and has positive dimension.
       Such a curve would give about p points per plane; the stage-9 curve gives 14 in 16 rows.
     - It is weak against a finite set. Five primes is below K54's 15-25 for a negative, and a generic orbit escapes
       with probability about 8 %.
9. **Cluster C10SYM, chart B of the full core at 65521: `[1]`** in 46 min, 14.9 GB. **CLAIM (one prime).** The input
   is the one I regenerated (item 1).
10. **(AX0)(i) for all (h, s, g1)**: **open until the cluster answers.** Pending: chart AN at 65521 (job 29629338),
    chart B at 65519 (job 29635418), and chart AN at 65519 (not yet submitted).

**Meaning once both charts are `[1]` at 65521 and 65519.**
- **The statement.** For p in {65521, 65519}, the mod-p reduction of model J's stage-10 (AX0) system has no zero over
  the algebraic closure of F_p with s g1 != 0. The second jet is (0, h, 1, h, 2s - h), and h, s, g1 are all free. The
  case h s g1 != 0 comes from the charts, and h = 0 from item 6.
- **Its grade.** This is (AX0)(i) at stage 10 for all parameters: CLAIM mod two primes, with one engine on the symbolic
  system and second-engine legs on slices.
- **Together with (ii).** (AX0)(ii) at stage 10 is already known mod 65521 and 32003 for all h
  (`referee_round3.md`, M34 addendum 3). So (AX0) at stage 10 would then hold mod p for all parameters (CLAIM).
- **What Theorem A0 still needs.**
  - (a) Its statement must change. M34 states (AX0) at stage 9, which is false for both parts: (i) fails on a curve
    (CLAIM) and (ii) at 1554 values of h. Theorem A0 must assume (AX0) at stage 10. The proof does not change: the
    Taylor jet at x0 is a stage-L jet for every L.
  - (b) Exactness over Q, for (i) and for (ii). A `[1]` mod p does not imply `[1]` over Q.
  - g1 = 0 is not a gap. It is outside A0's hypothesis (a simple zero); a double zero is (AX0_2) / Theorem A0^(M).
  - h = 0 is covered for (i) mod p.

## Errors and overstatements

1. `theorem.md` Sec. 2, Lemma 2, last paragraph: "this map is a **bijection** (each eliminated unknown is a function of
   the rest on U)". Not every raw unknown is eliminated: k8v1 drops out free (item 1). Correct statement: the
   projection V(R') ∩ U -> V(core) ∩ U is surjective, with fibres the affine spaces of the free coordinates. In
   particular V(core) ∩ U is empty iff V(R') ∩ U is empty. Harmless for every conclusion drawn.
2. `swarm/M34/theorem.md` Sec. 0 and 3 state (AX0) as "a finite statement at stage 9" and assume it in Theorem A0. At
   stage 9 it is false (CLAIM): (i) fails on a curve (this lane) and (ii) at 1554 values of h. Correct: Theorem A0
   assumes (AX0) at stage 10. This is not M48's file, but the STATUS row must change.
3. `result.md` #8 and `theorem.md` (census) use "s <= (p-1)/2 by the symmetry". The lane verified the symmetry only mod
   65521 and 65519. I checked it at 101-113, so the statement stands.
4. `runs/h0_10_native.txt` is a hand transcription ("abridged by M48"), not the program's output. My rerun confirms
   it.
5. The STATUS convention "mod p = 65521 and 32003/32009" does not hold here: M48's second prime is 65519. Every STATUS
   line about M48 must name it.
6. `result.md` #8: "one finite Galois orbit escapes 5 primes with probability about 8 %". This is right for a generic
   sign-symmetric orbit (39 % per prime, K54). K54 also says that orbits whose Galois action rarely fixes a point are
   not excluded, and that a negative needs 15-25 primes. The lane does say "not a proof".

## STATUS changes (`rounds/R8/STATUS.md`)

**Now**, replace the row (AX0)(i) with:

| (AX0)(i) simple zero | one slice (stage 9, M34) | stage 10, g_1 promoted to a parameter (M48 core: 17 equations in 3 unknowns, pivots constant x monomial in h, s, g_1): lines s = 1, s = 2 (h, g_1 symbolic), h = 1 and the guard locus h = 0 ((s, g_1) symbolic) mod 65521 and 65519; (h, s, g_1) symbolic: chart Q = 0 `[1]` at 65521 (C10SYM); census: no (h, s) in (F_p^*)^2 with a stage-10 jet at p = 101-113 (27,924 points). Stage 9 is NOT enough (exceptional curve in (h, s), census) (`swarm/M48/REVIEW.md`) | (h, s, g_1) symbolic: chart Q != 0 at 65521 (29629338), both charts at 65519 (29635418 = B); Q |

**When AN at 65521 and both charts at 65519 are `[1]`**, the mod p column becomes: "all (h, s, g_1) with s g_1 != 0,
stage 10, mod 65521 and 65519 (M48 + C10SYM; h = 0 locally); second engine (pcross, Singular) on 4 slices; stage 9
is NOT enough (curve)". The Missing column becomes: "Q".

**Theorem A0 row.** Change "(AX0) -> as Theorem B in that case" to "(AX0) **at stage 10** -> as Theorem B in that case
(M34 states stage 9, where (AX0) fails; the proof is the same)". The status stays "proved in outline". When C10SYM is
`[1]` at both primes, append: "(AX0) at stage 10: CLAIM mod p for all parameters ((i) M48, (ii) M34 AX0P2s10);
missing: Q".

**Q3** (open questions), append: "(AX0) at stage 10 for the simple zero: (ii) mod p all h; (i) mod p on lines,
h = 0 and chart Q = 0 for all parameters (M48), chart Q != 0 on the cluster".

## KNOWLEDGE entries

### K-new (method). Promote a guarded coordinate to a parameter, eliminate top-down, specialise the symbolic core
- Lesson: if a guarded jet coordinate (here g_1, with hypothesis g_1 != 0) is affine in one unknown with a constant
  coefficient, add it as a parameter. The top-down linear elimination (M43's order) then needs only pivots of the form
  constant x parameter monomial.
  - (AX0)(i) at stage 10 became 17 equations in 3 unknowns, built in 85 s and 130 MB. In M34's formulation (g_1 free,
    with a Rabinowitsch guard) the same question timed out on the cluster at 11 h and 38 GB, and smallest-pivot-first
    did not finish in 595 s.
  - Decide lines by specialising the symbolic core, not by rebuilding with a parameter fixed. Fixing h first loses the
    monomial pivots: 5 unknowns, and chart Q != 0 undecided in 1700 s. The specialised core decides h = 1 in 33 s.
- Scope: (AX0)(i), model J, stage 10. The cost sits in h (h-degree up to 32): an h-line takes 30 s, an s-line 12-21 min
  and 2 GB, and the full chart Q = 0 took 46 min and 15 GB on 32 cores.
- Evidence: exact mod p (construction; the referee's rebuild is byte-identical); the `[1]`s are CLAIM. Source: M48
  `j48.py`, `theorem.md`, `REVIEW.md`; added 2026-11-19 by the referee of M48

### K-new (tool). msolve on dense cores: cap the pairs, do not trust a live log
- Lesson: on cores with dense rows, F4 rounds that select 1000+ pairs stall for minutes and gigabytes; `-m 300` removes
  the stall (chart Q != 0 of the line s = 1: `[1]` in 721 s, 2 GB).
  - msolve's log stays block-buffered even under `stdbuf -oL`. A healthy run that looked frozen for 9 min was killed.
    Judge progress by CPU time and read the log after the run.
  - For a second prime with `-l 44`, take one in (2^15, 2^16), such as 65519. Below 2^15 msolve silently uses `-l 2`,
    which was 3-4x slower here.
- Scope: msolve 0.11.0; M48's cores (stage 10, 5-7 variables).
- Evidence: measured (M48 `NOTES.md` 04:35 and 05:14-05:22). Source: M48; added 2026-11-19 by the referee of M48

### K7 update (one line, to append under K7)
- Update (M48, 19 Nov): for (AX0)(i), stage 9 fails on a CURVE in (h, s), not at isolated values: a stage-9 hit on every
  line s = 1, 2, 3 mod 101 and 103, and 14 hits in 16 rows mod 101. Stage 10 holds on the lines s = 1, s = 2, h = 1, h = 0
  (two primes) and at every F_p-point at 5 primes. Plan L+1 worked; the word "isolated" in K7's title does not cover
  this case.

## Open ends

- **Cluster.**
  - Chart AN at 65521 (29629338) is running.
  - Chart B at 65519 (29635418) was submitted.
  - Chart AN at 65519 is to be submitted once AN at 65521 is `[1]`.
  - If AN times out (24 h), it is not resubmitted (brief). Next, use the cheap h-lines: an eliminant in h interpolated
    from h-lines, or Singular over F_p(h) as coefficient field (K58); or an h-line census.
- **Second leg on a symbolic object.** Model A has been run only on slices. A cheap next step is model A on one
  h-line, or Singular on chart AN of h = 1 without the 3 GB cap (it ran out of memory here).
- **Over Q.** The core has monomial pivots, like (AX)(i)'s CORE10. A K58-type exact elimination over Q(h, s, g_1)
  should therefore be cheap, and it is the first step of a generic-validity argument (the M46/M49 route). That
  argument would still leave an inexplicit exceptional set.
- **M34 `theorem.md`.** Restate (AX0) and Theorem A0 at stage 10 (orchestrator).

## Addendum 2026-11-20: cluster-result check

By the cluster-result checker (Claude Opus 5.5), 20 Nov 20:30-20:40, fresh context. Read: the job logs
`rounds/R9/cluster_out/M48_C10SYM/C10_65521_AN_29629338.txt` (job 29629338) and
`rounds/R8/cluster_out/M48_C10SYM/C10_65519_B.txt` (job 29635418), `C10_65521_B.txt`, the M48 rows of
`rounds/R8/JOBS.md` and `rounds/R9/JOBS.md`, `MISSION.md`, `result.md`, `cluster/README.md`, `cluster/gen10.sh`,
`qslib/cluster/gen_solve.sh`, the run and answer code of `qslib/msolve.py`, facts ea4faafd, 43c16443, d5c9a75c,
57feea1d. No cluster access. No msolve rerun: chart B at 65519 took 45 min and 15 GB on 32 cores, and chart AN is far
beyond a local run.

### Reading

1. **Chart AN (Q != 0) at 65521, all (h, s, g_1) with h s g_1 != 0, job 29629338: NO ANSWER (timeout).**
   - msolve was killed by gen_solve's own timer: rc=-9, timed_out=1, 84003 s against the 84000 s cap. The last start
     ran 23 h 21 of the 24 h Slurm limit, so neither the Slurm limit nor a preemption ended it. The two earlier
     preemptions restarted the job from scratch, and the log is the last start's (`qslib/msolve.py` opens it "wb").
   - Not a crash and not memory: the msolve log ends in regular F4 rounds with no error message; peak 46.3 GB of the
     380 GB requested, no address-space limit; the answer file is empty. Slurm's FAILED 1:0 is gen_solve's exit 1
     ("at least one target has NO ANSWER", its header).
   - Where F4 stood: degree 20 complete; 19 complete rounds at degree 21 (300 pairs each, the -m cap; 8692-9983 pairs
     in the list; the last matrix 366786 x 756447), the 20th cut by the kill. The core's equations have degrees 13-37.
     The log gives no estimate of the remaining work.
   - Input: 7 variables, characteristic 65521, 18 polynomials, lint OK, sha256 14e4d06d... (1766212 bytes), the
     generator's output in this job (its sha256sum line); the same file the chart-B job generated on 19 Nov 05:10 and
     the one I regenerated (Checks). Guard h s g_1 Q (the CHART line; checked on the regenerated file below): chart AN
     as `cluster/README.md` defines it. Flags as requested (-G g2 -l 44 -m 300 -t 84000, 32 threads, prime 65521).
   - The JOBS row of 20 Nov 20:30 reads all of this correctly.
2. **Chart B (Q = 0) at 65519, all (h, s, g_1) with h s g_1 != 0, job 29635418: `[1]`.**
   - rc=0, 2720 s, 14.9 GB; answer UNIT (1 elements, mode g2), head `[1]:`. qslib calls UNIT only a complete g2 output
     with a header whose basis is exactly `[1]` (`parse_answer`).
   - Input: 7 variables, characteristic 65519, 19 polynomials, lint OK, guard h s g_1 (zg0 h s g_1 - 1), sha256
     5250f2ec... (1765820 bytes) = my regeneration. 65519 is prime and > 2^15, so -l 44 is sound for a unit.

### Checks done

- **Regeneration.** Scratch copy of `swarm/` and `qslib/` from HEAD 1f42641 (`git archive`; `gen10.sh`, `core.py`,
  `chart.py`, `j48.py` and `qslib/msolve.py` are unchanged since 19 Nov 05:02, before both jobs). Command, per prime,
  under `ulimit -v 3000000`: `PYTHON=.venv/bin/python taskset -c 16-19 bash swarm/M48/cluster/gen10.sh <p> <dir>`;
  both primes in parallel, 49 s each, 185 and 189 MB. All four sha256 equal the logged ones in full:
  - 65521 AN 14e4d06d7f85fa410fa65e5d6266b707aad54b6a220c6168227ef067d8bd52b3 (1766212 bytes): job 29629338;
  - 65521 B 6b25c452f2f562f0cbe8db8f5a29230c142a808bb8d5c92a530def26f899df17 (1765960): job 29629335, verdict 1;
  - 65519 B 5250f2ec092454ac460c4b6c3e2b4f64100630d187fb34d129dda294f6f450c3 (1765820): job 29635418;
  - 65519 AN 00e04aa1f2e1ca4a3bcf9abfd6e8f1542de0168e155c480998af0c10d0447da3 (1766072): the generator line of job
    29635418 (never solved).
  The RAW, CORE and CHART lines of my runs match the logs (including the term counts 13586 and 6199 at 65519 against
  13587 and 6200 at 65521).
- **Lint.** `python -m qslib.msolve lint` on the regenerated 65521 AN and 65519 B: clean.
- **Chart structure at both primes** (my own parser, no M48 or qslib code; scratch `c10chk/scripts/chk.py`, not in
  git; 0.4 s per prime):
  - AN = the 17 core polynomials + zg0 h s g_1 Q - 1;
  - B = the same 17 with E0 replaced by r0 = E0(k3v1 = 0), + Q + zg0 h s g_1 - 1;
  - E0 = (9/16) h^3 g_1 Q k3v1 + r0 (170 terms);
  - Q = h^2 s^2 + h s^3 + (2/3) h^2 k3v3 + h s k3v3 + (2/3) s^2 k3v3 + k3v3^2 + (1/48) s g_1 - (1/24) k3v3 at both
    primes (rational reconstruction).
  So at 65519, as at 65521 (verdict 2), the two charts cover h s g_1 != 0.
- **Cross-prime sanity check.** The 65521 and 65519 inputs hold the same polynomials in the same order with the same
  supports (66094 terms in AN), except two coefficients that vanish mod 65519 (the term counts above). 73 % of the
  coefficient pairs reconstruct to rationals mod 65521 x 65519. This is consistent with one rational system reduced at
  two primes; it is not a proof.

### Grades

- **A1. Chart AN at 65521: NO ANSWER, read correctly** (a timeout at the cap, on the generator's input). It decides
  nothing. It is not evidence for or against (AX0)(i), and says nothing about exceptional parameters in Q != 0.
- **A2. Chart B at 65519: CLAIM (one prime), input checked.** With verdict 9: (AX0)(i) at stage 10 in the chart
  Q = 0, for all (h, s, g_1) with h s g_1 != 0, is a **CLAIM mod two primes (65521, 65519)**. One engine (model J,
  M48's core) and one solver (msolve).
- **A3. (AX0)(i) for all parameters (verdict 10): open.**
  - Chart Q != 0 is decided only on the lines s = 1, s = 2, h = 1, on the guard locus h = 0 (verdicts 4-6) and on the
    census (verdict 8).
  - The brief's one symbolic job is spent (`MISSION.md` item 2: not resubmitted on timeout). So chart AN at 65519 was
    rightly not submitted.
  - Theorem A0 (881d8f5d) still lacks this input. The next routes are those under Open ends above (an eliminant in h
    from h-lines, the core over F_p(h), an h-line census). A new cluster job on (AX0)(i) needs a new brief.

### Graph changes

1. **43c16443 "(AX0)(i), chart Q = 0, all (h, s, g_1)".** Second evidence entry (primes 65519):
   - grade "unrefereed" -> "CLAIM";
   - verdict -> "CLAIM (M48 REVIEW, Addendum 2026-11-20, A2)";
   - add verdict_refs = ["swarm/M48/REVIEW.md#Addendum 2026-11-20"];
   - files -> ["rounds/R8/cluster_out/M48_C10SYM/C10_65519_B.txt"];
   - add note = "job 29635418: [1] in 2720 s, 14.9 GB; input sha256 5250f2ec regenerated byte-identical; -l 44 at
     65519 > 2^15".
   Keep requests = ["M48/C10SYM"]. In the first entry (65521), add files =
   ["rounds/R8/cluster_out/M48_C10SYM/C10_65521_B.txt"]. Status stays open: two primes are a CLAIM.
2. **ea4faafd "(AX0)(i)".** No new evidence entry: a no answer is not evidence. Status stays open.
   - missing -> "chart Q != 0 (AN) for all (h, s, g_1) with h s g_1 != 0: no answer at 65521 (M48/C10SYM, job
     29629338: 84000 s cap, F4 degree 21, 46 GB; the brief's one symbolic job, not resubmitted; 65519 not run); needs a
     new formulation. Over Q."
   - Body, add: "C10SYM chart AN at 65521 gave no answer (M48 REVIEW, Addendum 2026-11-20, A1); attempts:
     `knowledge/attempts.md`, (AX0)(i)."
3. **57feea1d "M48's core".** Body, append: "On 20 Nov the cluster-result checker regenerated all four C10SYM inputs
   (65521 and 65519, charts B and AN) byte-identical from HEAD 1f42641 (M48 REVIEW, Addendum 2026-11-20)." No
   evidence change.
4. Nothing else: d5c9a75c, 6aa2ca0d, 67940337, 881d8f5d and 1c24dc9b are unchanged. No new fact: a part fact for chart
   Q != 0 would have no evidence beyond d5c9a75c and the census.

### Attempts ledger (`knowledge/attempts.md`, section (AX0)(i))

In the M48 bullet, replace "at both primes (46 min, 15 GB; the 65519 run unrefereed); chart Q != 0 (AN) pending
(request M48/C10SYM). All CLAIM (M48 REVIEW verdicts 4-9)" with: "at both primes (46 min, 15 GB each; both checked);
chart Q != 0 (AN; 17 equations + guard, 7 variables): NO ANSWER at 65521 at msolve's 84000 s cap (32 threads, -m 300,
-l 44; F4 at degree 21 with about 9000 pairs pending, matrix 366786 x 756447, 46 GB; job 29629338). It was the brief's
one symbolic job: not resubmitted, 65519 not run. All CLAIM (M48 REVIEW verdicts 4-9, Addendum 2026-11-20)".
