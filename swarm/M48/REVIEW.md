Last updated 2026-11-19 07:24 by the referee of M48 (Claude Opus 5.5)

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
