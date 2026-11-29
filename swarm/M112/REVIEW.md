Last updated 2026-11-27 23:12 by M112 (Claude Opus 5.5)

# M112 REVIEW: the astra-AX experiment, parts (i) and (ii-a) at L = 15

Object: `/home/d92/Code/astra-AX/PROOF.md` and its scripts, written by an agent that saw only `STATEMENT.md` and was
stopped by a 4 GB memory cap at 20:53. Copies, sha256 pinned: `swarm/M112/astra/` (`SHA256SUMS.txt`). M112's scripts
and logs: `swarm/M112/review/`. Nothing in the graph, the knowledge base or the astra-AX directory was changed.

## Short answer

- **Correct, as far as can be checked without the rank runs.** The reduction to line and plane data, the choice of
  equations, the weighted truncation and the certificate logic are right (re-derived; verdicts 1, 2, 4). An
  independent engine written here from STATEMENT.md's definitions confirms the experiment's jet recursion through
  stage 8 (verdict 1). Every step before the rank computations reproduces exactly with the final code. The rank
  computations were not rerun (brief); the experiment's logs show the parameter-field bounds passing on matrices
  identical to the final code's: (ii-a) with two engines, (i) with one, and (i) only after PROOF.md was written.
  Grade: accepted in outline. ACCEPTED needs the cluster rerun AXREPRO (`swarm/M112/cluster/README.md`).
- **(ii-a) is new.** The graph has no proved result on the (ii-a) first target [f55883cb] at any stage or at any
  point; every entry is a mod-p CLAIM at stage 10. The experiment gives an exact one at stage 15: on a nonempty
  Zariski-open set of (h0, g0), and at the explicit points (h0, g0) = (-1, 2) and (1, -2).
- **(i) is not new.** (AX)(i) generic validity [fc3ae9bc] is proved at stage 10 off a proper closed set, which is
  stronger. **(ii-b)** is in the graph at stage 10 [cefabb8d]; the experiment's stage-15 proof reruns cleanly
  (verdict 3).
- **Theorem 1 does not change.** The open set is implicit, so no point of pi(E_A(R)) cap D_ell,0 (4fdfb117, 5b284e96),
  the only place where Theorem 1 still needs the first target, is decided. But once the symbolic bound is
  reproduced, deciding whether a given rational point lies in the set takes one rank mod p (seconds). The method is
  much cheaper than the swarm's stage-10 route (Ideas).

Conventions. STATEMENT.md's (h0, g0, s0) and nominal stage are the graph's: normal form k0 = 1, W(0) = 2 g0, and
stage w consists of the coefficients of T and D of degree w - 4 (qexp [8da8c3b8]: raw rows are T and D by degree,
stages 5-11). The experiment writes b = -h0, g = g0/2, a = -2 s0. `forward.py` checks h0 = -b, W(0) = 4g and
s0 = -a/2 directly from STATEMENT.md's definitions.

## Verdicts

1. **Reduction (PROOF.md Sec. 1): the identities (1), the parities, U_1 in (2), the recursion (3)-(5), and the
   necessity of every Delta P coefficient used, for k <= L - 3 = 12.** ACCEPTED (proved). I read the section line by
   line and re-derived each step:
   - [U,B]chi = 0, [U,B]F = 0 and [U,B]G = T/W, with d chi, dF, dG a basis near 0 (det = W);
   - div U = -D/W^2 (div N = 0) and 2 S_U B = grad(U.B) - [U,B];
   - U_1 from d_j U_x = -F_yj/2, G_z = -2g and s0, giving c = b + g;
   - (3) from the degree-k part of U.B = 1 and the degree-(k-1) part of S_U B;
   - (4) from harmonicity, with Cauchy data from sigma-parity and (3); C(f, h) solves the plane Poisson problem;
   - (5) from the y-derivatives and the divergence on y = 0.

   The code (`verify.py`: JET_PROCS, `equations`) implements exactly these formulas. Independent engine:
   `review/forward.py` builds jets with the experiment's own recursion at rational points, solving Delta P_k = 0
   linearly. It then computes B, F, G, H, N, W, T, D, u and s from the polynomial with its own truncated series
   arithmetic and checks, each as predicted:
   - chi is harmonic and sigma-odd; (N1) and (N2) hold; h0 = -b, W(0) = 4g, u(0) = e_y, s0 = -a/2;
   - T and D vanish through degree K - 3 (nominal stage K + 1);
   - the line data n_k = r_k + i i_k, b_k and t_{k,l} match.

   It ran at K = 5 (stage 6, s0 != 0), K = 7 (stage 8, s0 != 0, line data through n_5) and K = 6 (stage 7, s0 = 0),
   each in under 1 s. Control: adding a harmonic sigma-odd quintic breaks T and D. Logs: `review/forward_K5_a.txt`,
   `forward_K7_a.txt`, `forward_K6_s0.txt`.
2. **Equation selection and weighted truncation (Sec. 2), equation (6), pivots 2g and 6g.** ACCEPTED.
   - Cutoffs: from the parities and the minimum weights (every component of degree >= 1 has weight >= 1; Bz and Uz
     have weight >= 2) I re-derived Q through n, A through n - 1, E_x and E_z through n - 2, Delta P through n - 5,
     chi through n + 1, U_y through n, U_x and U_z through n - 1. Every selected coefficient has weight <= 2M - 3.
   - With and without truncation, the 29 selected equations at M = 6 coincide at (b, g, a) = (2/3, -5/7, 3/11) and
     (-3/5, 7/4, 0) (`review/trunc_check_m6_*.txt`; 6 s against 46 s). The group sizes are 1, 2, 5, 8, 13, as
     stated.
   - Symmetric family (Sec. 7): at a = 0 all 29 equations vanish identically in b2..b5 when r = i = t = 0, at
     (b, g) = (-3/5, 7/4) and (1, 1). Control: at a = 3/11 none of them vanishes (`review/sym_check*.txt`).
   - `verify.py low` passes with the final code: equation (6) and the pivots 2g and 6g (`review/other_runs.txt`).
3. **(ii-b) (Sec. 3).** Correct: `verify.py cubic` (1 s) and `quadratic` (169 s) pass with the final code. Not new:
   [cefabb8d] proves it at stage 10 for all complex (h0, g0).
4. **(ii-a) at stage 15 on a nonempty Zariski-open set (Sec. 5). This is the new claim.**

   Statement: let rho = h0^2 and gamma = -g0/(2 h0). There is a proper Zariski-closed set Z' of the (h0, g0)-plane,
   containing h0 = 0 and given by a rank condition in (rho, gamma) (not explicit), such that for every complex
   (h0, g0) with g0 != 0 outside Z', every invariant stage-15 jet over (h0, g0, 0) has n2 = 0 (nr2 = ni2 = 0: both
   targets). Its real points are dense.

   Argument: correct.
   - Lower bound: the rank over Q(rho, gamma) is at least the rank at (rho, gamma) = (7, 5) mod 32003.
   - Upper bound: a bound rank A_O <= |O| - nu over the parameter field bounds every specialisation (its minors
     vanish identically).
   - Where rank A >= n - nu, the row space contains the coordinate subspace off O. So r2 and the rescaled t2,1 lie
     in the ideal, and (6) gives i2 = 0.
   - The eliminations divide only by monomials in rho and gamma. The code checks the rescaling i, b, t -> b * (new)
     and the even powers of b.

   Rerun with the final code up to the symbolic bound (`review/pipeline.txt`, 49 s): 17 polynomials in r2, r3, t2,1,
   b2..b5. A is 4812 x 4430, nu = 581 at (7, 5) mod 32003, |O| = 1394, and the targets lie outside O. A_O has 2396
   nonzero rows, and the schedule has 813 = |O| - nu pivots.

   The symbolic bound itself was not rerun (brief). The experiment ran it twice, with two engines, on exactly this
   matrix (`review/compare.txt`):
   - its Singular elimination over Q(p, g): `.symII.sing` equals the final A_O entry by entry up to one global
     factor, and its log ends "exact symbolic rank bound verified" with no `?` line (20:31). A top-level ERROR does
     not stop a Singular script, but it prints a `?` line to the same log.
   - the final `generic.py ii-a`, with FLINT (`.final_II.log`, 20:47).

   Membership (`review/membership.py`, given the bound): a point lies in the set if b != 0 and the rank mod p at that
   point is n - nu. The nullity is 581 at each of (rho, gamma) = (1, 1), (1, -3), (4, -3/4), (1, 4), (1, 8),
   (9, 2/3), (2, 5), (1, -2). These are (h0, g0) = (-1, 2), (-1, -6), (-2, -3), (-1, 8) [on 8h0 + g0 = 0],
   (-1, 16) [on 16h0 + g0 = 0], (-3, 4), (-sqrt 2, 10 sqrt 2) and (-1, -4) [on g0 = 4h0], and their mirror images
   (-h0, -g0) (`review/membership_ii-a.txt`).

   Grade: accepted in outline. The argument is right; the decisive rank bound is reported by two of the experiment's
   engines on the identical matrix but has not been reproduced by the swarm. Missing for ACCEPTED (exact,
   computer-assisted): AXREPRO steps 1 and 4.
5. **(ii-a) at (h0, g0) = (-1, 2) and (1, -2), stage 15, over Q (Sec. 4).**
   - Rerun up to the rational rank (`review/pipeline.txt`): A is 4812 x 4427, nu = 578, |O| = 1391, and the targets
     lie outside O.
   - The rational rank 813 of A_O was reported by the experiment (`.allchecks.log`, 20:46, run with `verify.py` and
     `rank_check.c` as they were before their 20:50 edits); not rerun.
   - Corroboration: msolve master gives [1] mod 65521 and 65519 on the same 17 polynomials with the Rabinowitsch
     targets r2 and t2,1 (CLAIM level; `review/other_runs.txt`).
   - It also follows from verdict 4, since (rho, gamma) = (1, 1) is in the set.

   Grade: accepted in outline; ACCEPTED with AXREPRO step 3, or with steps 1 and 4 plus the membership run. New:
   yes. Both points lie in D_ell,0 (g0 (g0 - 4h0) = 12).
6. **(i) at stage 15 on a nonempty Zariski-open set (Sec. 5).** Correct.
   - Rerun up to the symbolic bound (`review/pipeline.txt`, 152 s): 14 polynomials in i2, t2,1, r2, r3, i3. A is
     2762 x 2079, nu = 86 at (alpha, gamma, rho) = (3, 5, 7), |O| = 564. A_O has 1322 rows, and the schedule has 478
     pivots.
   - The final `generic.py i` never finished (empty log at 20:46:07; stopped at 20:53).
   - An earlier program, `.rankpoly.c` (the same fraction-free elimination, single-threaded), printed "rank upper
     verified" at 20:50:48. Its input `.rankpoly.dat` is exactly the final code's: all 30043 entries agree with
     factor 1, and the 478-pivot schedule is the same (`review/compare.txt`). One engine.
   - Membership, given the bound: (alpha, gamma, rho) = (1, 1, 1), (-1, -2, 1), (2, -3, 5), (-1/2, 4, 9), (1, 8, 1)
     are in the set (`review/membership_i.txt`).

   Grade: accepted in outline; ACCEPTED with AXREPRO step 2. New: no. [fc3ae9bc] is stage 10 off a proper closed set:
   stronger in stage, the same in kind. The experiment's engine shares nothing with qexp or CORE10, so it is an
   independent corroboration of [f785685f]'s generic part at stage 15.
7. **(i) at (h0, g0, s0) = (-1, 2, -1/2) and (1, -2, 1/2), stage 15, over Q (Sec. 4).** Correct.
   - Rerun: A is 2762 x 2079, nu = 86, |O| = 564 (`review/pipeline.txt`). The rational rank 478 was reported by the
     experiment, not rerun.
   - msolve gives [1] at 65521 and 65519. Singular std over Q did not finish in 20 min (0.14 GB): unfinished, not a
     result (`review/other_runs.txt`).
   - It is a corollary of verdict 6.

   Grade as verdict 5. Not new in substance: the graph's exact point at stage 10 is (1, -2, 3/2), and generic validity
   covers the rest.
8. **Sec. 6 (stage 6 admits jets with arbitrary r2 and r3) and Sec. 7 (symmetric jets at s0 = 0 at every stage).**
   Consistent with the checks above: `forward_K5_a.txt` has a stage-6 jet with r2 = -1/2 and r3 = 6. Not checked in
   general and not new (stages 5-8 impose nothing on the low jets, K9; the symmetric family is known). Not graded.

## Errors and overstatements

1. PROOF.md Sec. 5 (table) and its header state the (i) parameter-field bound 478 as computed. When PROOF.md was last
   written (20:49:31) no three-parameter run had finished: the final `generic.py i` log is empty, and `.rankpoly` ended
   at 20:50:48 (`review/timeline.txt`). Correct statement: the bound was verified 77 s later by `.rankpoly.c` on the
   identical matrix (verdict 6); the final code never completed it.
2. The reproduction commands of PROOF.md (`verify.py`, `generic.py i`, `generic.py ii-a`) never completed in their
   final form. `verify.py` (20:50:48) and `rank_check.c` (20:50:21) were edited after the last complete logged run
   (`.allchecks.log`, 20:46:43), and `generic.py i` never finished. This is not an error in the mathematics: the final
   code reproduces every input matrix (verdicts 4-7), and the ranks await AXREPRO.
3. "The nonempty Zariski-open parameter sets specified in Section 5" (header) reads as if the sets were explicit. They
   are given by a rank condition only, like Z in [fc3ae9bc]: no point outside h0 = 0 is known to fail it, and no
   explicit region is claimed. A given point can be tested (verdict 4).

## Graph changes

None made (the brief). Proposed, best after AXREPRO (or now at the grade "accepted in outline"):
- A new fact, "(AX)(ii-a) at stage 15 on a nonempty Zariski-open set of (h0, g0), with the points (-1, 2), (1, -2)
  (astra-AX)", a part of (AX) at finite stages [71997388]. Kind theorem, group (AX)(ii-a). Statement as in verdict 4.
  Evidence: exact, computer-assisted, grade as in verdicts 4-5. Files: `swarm/M112/astra/`, `swarm/M112/review/`.
  Checked by: M112's `forward.py` (the jet dictionary), Singular (second engine of the bound).
- [71997388], Missing: the (ii-a) first target at a finite stage now holds off an implicit closed set Z' (stage 15).
  It stays open on Z', on h0 = 0, and at the points Theorem 1 needs ([4fdfb117]).
- Notes on [f55883cb] (generic at stage 15, pointing to the new fact), on [f785685f] (verdicts 6-7: an independent
  stage-15 corroboration) and on [cefabb8d] (verdict 3: an independent stage-15 derivation). No status changes.

## Knowledge changes

None made (the brief). Proposed:
- methods, a new entry (or an extension of K7 and K9): **overdetermine the low jets at a higher stage with a weighted
  subsystem, then certify by linear algebra over the parameter field.**
  - Lesson: at stage 15, keep only the Delta P coefficients of weight <= 2M - 3 under (x, y, z) -> (2, 1, 2): 29
    equations for M = 6. After constant-pivot elimination they involve 5 unknowns for (i) and 7 for (ii-a). A
    Macaulay matrix, with multipliers from one `lift` mod p, then decides both statements generically and exactly,
    in minutes within 4 GB.
  - Compare [b9112a7a]: stage 10, the plane, mod p only, 6-37 h and 111-185 GB per run.
  - Scope: generic points, with an implicit exceptional set; given the symbolic bound, any rational point is decided
    by one rank mod p.
- `attempts.md`, one line: "(AX)(ii-a) first target: the astra-AX experiment (outside the swarm, 27 Nov; an agent given
  only STATEMENT.md). Stage 15, exact on an implicit Zariski-open set and at (-1, 2), (1, -2); accepted in outline
  (M112). Stopped at h0 = 0 by its 4 GB cap: its elimination order has no constant pivots there. swarm/M112/REVIEW.md."
- A `review_log.md` row for whichever entries are written.

## Ideas and unexplained observations

Not written into `rounds/R12/IDEAS.md` (the brief: commit only `swarm/M112/`); for the orchestrator:
1. **Make Z' explicit, then recurse.**
   - Ways in: rank-drop points on lines (one rank mod p per point, so a line over F_p can be scanned); a rank or GB
     over F_p(gamma) on a line; a GB of the 17 polynomials over F_p(rho, gamma) or Q(rho, gamma) for an explicit
     denominator.
   - If Z' and h0 = 0 close at stage 15 or 16, the first target holds at finite stages for every real (h0, g0). Then
     Theorem 1, container form [30948700] needs no open input: this is the project's main open finite input.
2. **h0 = 0.** This is the experiment's last, unfinished step: `.pointzero.log` reports missing constant pivots
   (t3j1, r4, ...) at b = 0. Try another elimination order, or a rescaling adapted to b = 0.
3. **The points of pi(E_A(R)) cap D_ell,0.** Testing an algebraic point for membership is a rank over a number field;
   reduction modulo a prime ideal gives the lower bound. This would decide E_A's points without listing E_A.
4. **The same certificate for other finite statements**, (AX0)(i), (AX_p), (AXG'_L), (A*_L), where generic validity
   is open.
5. **X43** (paused; the one-prime route at stage 10 on the plane): Theorem 1 accepts any finite stage. Weigh whether
   idea 1 at stage 15 replaces that route.
6. **Unexplained:** why the 29-equation subsystem at stage 15 already decides both statements while full stage-10
   systems are hard. An expected-dimension count for the subsystem, like K9 and M64's, would show its excess.

## Open ends

- AXREPRO (`swarm/M112/cluster/README.md`, `cluster/axrepro.sh`): the experiment's four rank computations with its
  final code, plus the Singular second engine for (ii-a). It decides verdicts 4-7 (accepted in outline -> ACCEPTED).
  Registered with `swarm/sw ask`.
- The smallest next step after it: idea 1 on one line (h0 = 1, say), and idea 2.

Files: `review/forward.py`, `trunc_check.py`, `sym_check.py`, `pipeline.py`, `compare_rank_inputs.py`,
`compare_symII.py`, `membership.py`, `msolve_points.py`, `gb_check.py` and `run_symII.py`, with their logs (`*.txt`).
`review/symII.sing` is the experiment's Singular script (AXREPRO step 4). Every run went through `swarm/sw run M112`
on cores 12-15 under a 3 GB cap; none was stopped by it (the largest process seen was the Singular jet build of
`pipeline.py generic-i`, about 0.4 GB).

## Addendum 2026-11-28: the cluster result AXREPRO (referee, Claude Opus 5.5, cores 8-11)

Job 30779733 (`rounds/R12/JOBS.md`, OUT row 11-27 23:44; log `rounds/R12/cluster_out/M112_AXREPRO/AXREPRO_30779733.txt`):
COMPLETED, exit 0, node4005, 6.5 min, 2.0 GB peak, no restart. All four steps print exactly the expected lines of
`cluster/README.md`. My rerun and logs: `review/run_axrepro_clean.py`, `review/axrepro_clean_rerun.txt`.

**Input.**
- The job checked the eight copies against `astra/SHA256SUMS.txt`: all OK. That file is unchanged since dc4a5495, and
  the copies equal the originals in `~/Code/astra-AX` byte for byte (checked 28 Nov).
- Steps 1-3 build their matrices inside the run from these files.
- Step 4's input `review/symII.sing` is pinned by `run_symII.py`, which exits 3 on any other sha256. The script hash
  in the log, 7e951a759d70c081, is the hash `qslib.singular.run` gives for exactly that file after `run_symII.py`
  rewrites its last line (recomputed here).
- I regenerated the final code's (ii-a) A_O (`pipeline.py generic-ii-a`; sha256 5084e4f0..., as in `pipeline.txt`)
  and reran `compare_symII.py`: the same matrix, all 36705 entries, up to one global factor.

**Code.**
- Checkout dc4a5495 is the commit that added the request. Nothing under `swarm/M112/` or in `qslib/singular.py` has
  changed since.
- The checkout was marked `+dirty` (`git diff --quiet HEAD` failed). So is every logged cluster job since 25 Nov
  15:44 (commit fdfca11): a standing local change in the cluster checkout. Which file it is cannot be read from the
  logs.
- The job hash-checked the files that print the lines of steps 1-3 and step 4's input. It did not hash-check
  `axrepro.sh`, `run_symII.py` or `qslib/singular.py`.
- To close this gap, I reran `axrepro.sh` unchanged in a clean worktree of dc4a5495 on the workstation (system FLINT
  3.4.0, Singular 4.4.1, a 3 GB cap). It printed the same four results line for line, with failures 0 and rc 0.
  Step times were 65 s, 341 s, 23 s and 15 s; peak 1.9 GB.

**Reading.** Each line is printed only after its check passes, and every failure exits nonzero: `check=True` on each
compiled program, and `step` in `axrepro.sh` counts failures.
- `rank_check.c --kernel` exits 1 if a target column lies in O, the support of the kernel mod 32003 at the test
  point.
- `parameter_rank.c`:
  - Each step replaces every active row by (pivot_j/h) row - (row_j/h) pivot, where h is a gcd and pivot_j != 0 is
    checked. That is an invertible row operation over Q(params).
  - It divides rows only by nonzero common factors (exact, or abort), and it sets each pivot row aside.
  - Exit 0 requires every remaining row to be identically zero. Hence rank over Q(params) <= the number of steps,
    and so at every specialisation. `generic.py` checks that the number of steps equals |O| - nu.
- The lower bound rank A >= n - nu is one rank mod 32003 at one point with p-integral entries: a minor that is
  nonzero there is a nonzero polynomial. No step is probabilistic.
- `symII.sing` contains only:
  - the ring and the entries;
  - 813 statements, each testing that the pivot is nonzero and setting the row aside;
  - row operations;
  - a final test that every row is zero.
  `qslib.singular.run` fails closed on any `?` line or a missing end marker.
- The counts agree: 1394 - 581 = 813, 564 - 86 = 478, 1391 - 578 = 813. The point checks exit 0 only if the rational
  rank of A_O equals |O| - nu.
- So rank A = n - nu over the parameter field. Wherever it does not drop (and rho gamma != 0: the only divisions),
  every kernel vector of A is supported on O. Hence the target monomials are combinations of the rows: r2 and t2,1
  for (ii-a), 1 for (i). This is the argument of verdict 4, now checked against the code that ran.

**Grades** (they replace "accepted in outline" in verdicts 4-7):
- Verdict 4, (ii-a) at stage 15 on a nonempty Zariski-open set: **ACCEPTED**, exact, computer-assisted. The decisive
  bound was computed on two engines (FLINT fraction-free elimination; Singular over Q(p, g)) on the same matrix. It
  has three runs: the cluster, a clean workstation checkout, and the experiment's own.
- Verdict 5, (ii-a) at (h0, g0) = (-1, 2) and (1, -2): **ACCEPTED**, exact.
  - At (b, g, a) = (1, 1, 0), step 3 gives the rational rank 813.
  - Both points have (rho, gamma) = (1, 1), which M112's membership run puts in the set.
  - The other membership points (`review/membership_ii-a.txt`) are now exact as well.
- Verdict 6, (i) at stage 15, generic: **ACCEPTED**, exact, computer-assisted, on one engine: the experiment's
  `.rankpoly.c` uses the same method in FLINT, so it is not a second engine. Not new: [fc3ae9bc] is stronger.
- Verdict 7, (i) at (-1, 2, -1/2) and (1, -2, 1/2): **ACCEPTED**, exact. Step 3 covers the first point; both points
  have (alpha, gamma, rho) = (1, 1, 1), which is in `review/membership_i.txt`. Not new.

**Independence.** The two engines are independent only in the linear algebra. The stage-15 system has one exporter,
the experiment's Singular jet code (`astra/verify.py`, `equations`). What supports it is verdicts 1-2:
- the derivation, re-derived line by line;
- `forward.py`, written from STATEMENT.md's definitions, which confirms the recursion through stage 8;
- the truncation, checked against no truncation at M = 6;
- the symmetric family, which solves all 29 equations.

The result is therefore relative to that code, as [fc3ae9bc] is relative to qexp and CORE10.

**Proposed graph text** (it replaces M112's "Graph changes" first item; the other items stand):
- New fact, a part of (AX) at finite stages [71997388]: "(AX)(ii-a) at stage 15, generic (astra-AX)."
  - Statement: let rho = h0^2 and gamma = -g0/(2 h0). The (h0, g0)-plane has a proper Zariski-closed set Z'. It
    contains h0 g0 = 0, is given by a rank condition in (rho, gamma) and is not explicit. For every complex (h0, g0)
    off Z', every invariant stage-15 jet over (h0, g0, 0) has n2 = 0 (nr2 = ni2 = 0). Off Z' lie: (-1, 2), (1, -2),
    the points of `swarm/M112/review/membership_ii-a.txt`, and their images under (h0, g0) -> (-h0, -g0). Real
    points off Z' are dense.
  - Evidence: [exact | ACCEPTED], computer-assisted, relative to the experiment's jet code (verdicts 1-2).
    - Rank bound over Q(rho, gamma): FLINT `parameter_rank.c` and Singular `review/symII.sing`, cluster job 30779733
      and a clean workstation rerun.
    - Lower bound: mod 32003 at one point.
    - Files: `swarm/M112/astra/`, `swarm/M112/review/`, `rounds/R12/cluster_out/M112_AXREPRO/`.
    - Verdicts: swarm/M112/REVIEW.md#4, #5, and this addendum.
- On [f785685f]: an independent corroboration at stage 15 (verdicts 6-7, now ACCEPTED). No status change.

**What it means.** Nothing in the graph changes status:
- [f55883cb] is a stage-10 statement.
- [71997388] still needs h0 = 0, the points of Z', and the points that Theorem 1 [4fdfb117] needs.
- Testing one rational (rho, gamma) for membership is now exact, at the cost of one rank mod p in seconds
  (`review/membership.py`). The same holds for a point over a number field, with one rank modulo a prime ideal.

**Next steps.**
- The R13 candidate lane: make Z' explicit, then settle h0 = 0 (ideas 1-2 above).
- The certificate (2 GB, 7 min) runs on the workstation: no cluster is needed for reruns at other points or lines.
- Optional, to make the result independent from the equations on: a second exporter of the 29 coefficients. One way
  is qexp at stage 15 at one rational point, compared through the line-data dictionary.
