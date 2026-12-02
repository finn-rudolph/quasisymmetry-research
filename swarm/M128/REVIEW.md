Last updated 2026-12-02 by the referee of M128 (Claude Opus 5.5)

# M128 review: Job S (stellarator-symmetric (R4) at a symmetric constant point, W free) as a cluster request

Refereed: `BRIEF.md`, `result.md`, `NOTES.md`, `cluster/README.md` (JOBS), `gen_jobS.py`, `readout.py`,
`cluster/jobS_prep.sh`, `cluster/SHA256SUMS.txt`, the workstation logs in `ws/`; the design source
`swarm/X64/REVIEW.md` ("Feasibility", "Job design", "Important", "Next steps") and `swarm/X64/review/sym_fix.py`;
`swarm/X64/lane/r4_mod.py` (read-only); M126 `lane/result.md` Section 7d (Lemma 7.1, 7.2, Theorem 7) and
`swarm/M126/REVIEW.md` verdict 11; `rules/CLUSTER.md` (Submitting), `qslib/README.md` ("Weighted inputs"),
the drivers `swarm/ORCH/cluster/shell_job.sbatch`, `swarm/M84/cluster/msolve_ckpt.sbatch`, `qslib/cluster/gen_solve.sh`;
the graph through `swarm/sw facts show` (7f470209, da2ce361, 7f4c1a9f) only; `rounds/R14/critic.md`.

All runs on cores 0-7 through `swarm/sw run M128` (at most 4 GB). My scripts and logs are in `review/`:

| script | what it checks | command (repository root) | time |
|---|---|---|---|
| `field_symmetries.py` | the involution sigma, the reversor R, the rotation D1 and the U(1) weights on the raw vector field X and on Xi_4 (exact identities of Laurent polynomials mod p, random symmetric constants) | `SW_CORES=0-7 SW_MEM_GB=1 swarm/sw run M128 swarm/M128/review/field_symmetries.py --p 65521` (and `--p 65537`) | 2 s; `field_symmetries.txt` |
| `chart_check.py` | the quotient chart on the 32 actual input FILES: pull-back identities, guard and target rows, file consistency | `... swarm/M128/review/chart_check.py swarm/M128/cluster/in` | 10 s; `chart_check.txt` |
| `series_fix_check.py` | a second derivation of N_2..N_12 and of the Killing conditions by Taylor series of x' = X(x) at random Fix points, against the chart-(1) `_ctl.ms` files | `... swarm/M128/review/series_fix_check.py swarm/M128/cluster/in/s7_p65537_K12_g4_ctl.ms 7 65537` (4 configurations) | 4 s each; `series_fix_check.txt` |
| `hyperplane_probe.py` | is V_sigma zero-dimensional? `_main.ms` cut by a random affine hyperplane, msolve `-g 1 -l 44` | `... SW_MEM_GB=3 swarm/sw run M128 swarm/M128/review/hyperplane_probe.py swarm/M128/cluster/in/TAG_main.ms swarm/M128/review/work --timeout 300 --threads 6` (8 inputs) | 0.8-3.2 s each; `hyperplane_probe.txt`, `work/*_hyp99.msolve.txt`; control on a known curve: `hyperplane_probe_control.txt` |
| (stage 1, fresh) | `jobS_prep.sh` from a clean `git archive HEAD` (committed files only) | `PYTHON=.venv/bin/python SW_CORES=0-7 SW_MEM_GB=2 swarm/sw run M128 -c "...jobS_prep.sh OUT"` in the extracted tree | 47 s: 32 of 32 sha256 OK, 8 of 8 controls OK, exit 0 |
| (main probe) | the 4-variable system without slice, chart (2), `-g 1 -l 44`, 6 threads | `swarm/sw run M128 -m qslib.msolve run swarm/M128/cluster/in/s7_p65537_K12_xbz_g4_main.ms --mode g1 --linalg 44 ...` | killed at 4 GB after 89 s of F4, degree 32; `work/main_xbz_g1_l44.*` |

## Recommendation (summary)

**Submit, with named changes.** The construction is correct: every link from the vector field to the input files was
re-derived independently (items 1-3 below), and the commands run from a clean checkout. Changes:

1. **Only the chart-(2) runs.** Drop the two chart-(1) cross-check runs (and the optional seed-13 chart-(1) runs). The
   reduction is now verified exactly on the very input files; a second msolve run of an equivalent input is not a
   second engine and buys no grade, at 2 x 256 GB x up to 48 h.
2. **Stage the four chart-(2) runs:** seed 7 at both primes now (2 jobs, 256 GB each: 0.5 TB of the 4 TB share);
   seed 13 at both primes once seed 7 has finished or shown its memory curve, with `--mem` sized from seed 7's peak
   (about 1.5x). If seed 7 is not `[1]`, hold seed 13 and go to stage 3 at seed 7 instead. (If one round trip
   matters more than the share: all four now, 1 TB.)
3. **Make the checkpoint plan part of the command:** `CKPT_ONE=1 sbatch ...` (sbatch exports the environment), submit
   from a pinned worktree (`rules/CLUSTER.md`: a resumable job whose code may change is submitted from
   `git worktree add --detach ../mhd_M128 <commit>`; the relative `../out/M128/JOBS` resolves to the same place),
   delete `ans/TAG_rab.ckpt/` after each run.
4. **State the meaning honestly** (section "What it answers"): a `[1]` excludes a non-Killing family that dominates
   the symmetric constants. By a dimension count it cannot see non-Killing solutions that exist only over a proper
   subset of constants, which is where a rigid counterexample would live. The orchestrator can carry this in
   `JOBS.md`; no input changes.

Optional, free: run one of the two seed-7 primes at guard weight 16 instead of 4 (same answer, `[1]` is weight-free;
M128's measurement hints g = 16 may be up to 2.5x faster). It needs one generator line and one sha256 line in stage 1.

## Verdicts

1. **The sign-group reduction (quotient chart X = k^2, B = bet^2, Z = k gam bet, rho).** ACCEPTED (exact).
   - *Parity claim, independently:* `field_symmetries.py` shows, as exact identities mod 65521 and 65537 at random
     symmetric constants, that the rotation by pi D1: (K, Kb, g, gb) -> -(K, Kb, g, gb) is a symmetry of X, the map
     R: (g, gb, Q, Qb) -> -(g, gb, Q, Qb) (J fixed) reverses X (X(Rx) = -R X(x)), and both fix Xi_4. Hence
     X^(2m) Xi_4 is invariant under both, for every m. On Fix, D1 and R act as (k, gam, bet) -> (-k, -gam, bet) and
     (k, -gam, -bet): together they make up G = {(e_k, e_g, e_b): e_k = e_g e_b}. The numerator is X^(2m) Xi_4 times a
     monomial in K, Kb, Q, Qb, so N_(2m) is G-semi-invariant. That means its monomials lie in one coset of
     {000, 111}, for every even order, not only up to 12. (G is the referee's (a, c, u) -> -(a, c, u) symmetry
     together with k -> -k.) The Killing conditions are semi-invariant too: KC1 is in {000, 111}, KC2 in
     {100, 011}, and KC3, KC4 by the same field symmetries (confirmed on the files by item (c) below).
   - *Equivalence (elementary):* L = {(e, a, b) in Z^3: e = a = b mod 2} has index 4 and basis (2,0,0), (0,0,2),
     (1,1,1) (determinant -4), so X, B, Z generate the invariant Laurent monomials. In particular
     gam^2 = Z^2/(X B) and k^e gam^a bet^b = X^((e-a)/2) B^((b-a)/2) Z^a. phi: (k, gam, bet) -> (X, B, Z) is the
     homomorphism of tori dual to L. Its kernel is {k^2 = bet^2 = 1, k gam bet = 1} = G (char != 2). It is onto the
     torus over the algebraic closure (take square roots), so its fibres are the G-orbits, and G acts freely (each
     non-trivial element flips two nonzero coordinates). The other four sign changes (e.g. k -> -k alone) change the
     sign of Z: no two orbits are merged, and no point is lost. The isogeny is étale in char != 2, so multiplicities
     are kept: the 20 Killing points (kill vdim 80 under weight 4) map to 5 orbits (vdim 20).
   - *On the files* (`chart_check.py`, all four configurations): every chart-(2) polynomial, pulled back by phi,
     equals the chart-(1) polynomial times a Laurent monomial with coefficient 1 (N_2..N_12, KC1..KC4). The guard
     rows are `k*gam*bet*zg0^4 - 1` and `X*B*Z*zg0^4 - 1`. `main` and `kill` are exactly the parts of `ctl`. `rab` is
     main + guard + (sum c_i KC_i) zt^4 - 1, with c recomputed from the seed. So for each polynomial, f1(x) = 0 iff
     f2(phi(x)) = 0 on the torus, and V_sigma ∩ torus = phi^(-1)(V_red ∩ torus).
   - *The target:* T2 = sum c_i KC2_i. Pulled back, it is sum c_i m_i(x) KC_i(x) with point-dependent unit weights
     m_i. That is a different random combination from chart (1), but the argument of item 3 applies verbatim to the
     four functions KC2_i on V_red, and KC2_i(phi(x)) = 0 iff KC_i(x) = 0. So both charts ask the same question.
   - `gen_jobS.to_xbz` was not used for this check; the pull-back identities test its output directly.

2. **Fix and the reduction.** ACCEPTED.
   - M126 Lemma 7.1 (ACCEPTED, `swarm/M126/REVIEW.md` verdict 11) gives j(s0 - s) = sigma(j(s0 + s)), so the state at
     a symmetry point is fixed by sigma. `field_symmetries.py` finds that sigma = (K, Kb, g, gb, Q, Qb, Q1, Qb1, J) ->
     (Kb, K, -gb, -g, -Qb, -Q, Qb1, Q1, **-J**) reverses X exactly and fixes Xi_4. With J -> +J the identity fails, in
     the components Q1, Qb1 and J. So J is sigma-odd and the fixed set is {K = Kb, g = -gb, Q = -Qb, Q1 = Qb1, J = 0}:
     exactly the 4-dimensional Fix of M128 and X64. (J = 0 had been taken from the lemma's description; it is now
     checked.)
   - X^k Xi_4 o sigma = (-1)^k X^k Xi_4 for every k, so the odd prolongations vanish identically on Fix for every k.
     X64's referee checked k <= 9 and M128 asserted k <= 11.
   - `series_fix_check.py` is a second derivation that uses neither `Model.prolong`, `compose` nor `strip`. At
     random torus points of Fix it integrates x' = X(x) as a power series mod p and reads X^j Xi_4 = j! [s^j]
     Xi_4(x(s)). At all four configurations it finds the odd j <= 11 equal to 0 and the file's
     N_j = k^(7+j) bet^(2+j) X^j Xi_4 exactly (coefficient 1, no rho or gam factor), j = 2..12, verified at fresh points.
   - Truncation: V_sigma(K = 12) contains V_sigma(infinity), so `[1]` at K = 12 is the full statement (a non-`[1]` may
     come from truncation).

3. **The read-out.** ACCEPTED, with one correction to the probability statement.
   - *`[1]` means Killing.* By `field_symmetries.py`, every monomial of X_j has U(1) weight w_j = (1, -1, 1, -1, 2, -2,
     2, -2, 0) and Xi_4 has weight 0. So x(s) = exp(i tau' W s) x0 solves x' = X(x) iff X(x0) = i tau' W x0: these
     relative equilibria are the Killing solutions (all variables e^(i w tau' s) times a constant; M126 Lemma 7.2(a)
     at delta = 0). On Fix with k bet != 0, `series_fix_check.py` verifies on the file polynomials, at the actual
     constants, the following for the residual r = X(x0) - i tau' W x0 with tau' = -rho/(2 bet):
     - r_Q = 0;
     - 2 bet r_K = i KC2;
     - 2 bet k r_g = 2 bet KC1 - gam KC2;
     - i bet r_Q1 = KC3/k;
     - r_J = KC4/(k^2 bet);
     - the conjugate components follow, because r is sigma-odd at a sigma-fixed point.

     So {KC1 = ... = KC4 = 0} ∩ Fix ∩ torus is exactly the set of symmetric Killing points. If every point of
     V_sigma satisfies the KC_i, the solution through it is Killing.
   - *The random target.* `[1]` means T vanishes at every point of V_sigma ∩ torus over the algebraic closure.
     V_sigma is finite (item 6). If n Galois orbits of non-Killing points exist, a false "ALL KILLING" at one
     configuration needs T to vanish at one of them at both primes. Because the SAME integers c in [1, 10^6]^4 are used
     at both primes, there are two ways that can happen:
     - c lies in the hyperplane {sum c_i KC_i(x) = 0} over Q-bar: probability at most n/10^6 over the box, correlated
       across primes;
     - independent accidents mod p and mod q: about (n/p)^2.

     The total is at most n/10^6 + (n/65521)^2 per configuration, below 10^-3 for n <= 1000. This is acceptable at
     CLAIM level. M128's "a miss at both primes needs that mod both" leaves out the first term. Independent c per
     prime would remove it, but that is not worth regenerating the inputs.
   - *Weights.* Guard and target at weight 4 (`zg0^4`, `zt^4`). `[1]` is unchanged by the Kummer substitution
     (`qslib/README.md`, table row 1, fact 7ec0b7a5), so the decisive runs are read correctly. The controls are
     `-g 2` bases of the weighted ideal; their vdim is 4x the point count, and `readout.py` divides by the weight
     parsed from the tag. The "equal vdim, so equal ideals" argument holds for the weighted ideals and contracts to
     the unweighted ones (flatness). Solve mode is never run weighted: stage 3 says so.
   - *Rule.* `rules/CLUSTER.md` asks for a g = 1/4/16 line check with `qslib.calibrate` before runs of 128 GB or
     more. There is no parameter here, hence no line. M128's substitute (g = 1 out of memory in 5 s; g = 4 vs 16
     undecided) is the best available, and g = 4 is the default (see the rule gap under "Important").
   - *Controls.* `ctl` contains `kill`. Both are zero-dimensional with equal vdim, so the ideals are equal: every
     Killing point lies on V_sigma with the right local structure. This tests the N_k at the Killing points, not the
     converse, which is the job's question. Reproduced in stage 1 from a clean tree: 8 of 8.
   - *Exit codes.* 0 verdict (either way), 1 control failed or answers inconsistent, 3 missing answer. This matches
     `rules/COMMON.md`. The read paths match the drivers' file names (`<tag>_rab.answer` from `msolve_ckpt.sbatch`,
     `<name>.ms.answer` from `gen_solve.sh`). Known-answer tests: M128 `ws/`; I did not rerun them.

4. **The request (commands, resources).** Commands ACCEPTED; plan accepted with the changes above.
   - *Runnable from a fresh checkout.* `jobS_prep.sh` ran on a clean `git archive HEAD` in 47 s: exit 0, 32 of 32
     sha256 OK, 8 of 8 controls OK. Everything it needs is in git (`swarm/X64/lane/r4_mod.py` with sha256 558797..
     as pinned, `r4_exact.json`, `qslib/msolve_passes.jsonl`). The cluster's python-flint version is not visible from
     here. The gate is fail-closed (generator failure exit 2, any byte difference exit 4), and `afterok` then holds
     stage 2, so a version problem costs minutes, not a wrong run.
   - *Drivers.* `shell_job.sbatch` propagates the exit status. `msolve_ckpt.sbatch` adds `-f -o -t -v 2`,
     `-g 1 -l 44` is right for an expected `[1]` at primes in (2^15, 2^16), and the 3 h interval is within the 2-4 h
     rule.
   - *Checkpoint and quota.* Images are as large as msolve's memory. Six runs with two images each could reach
     several TB against the 1 TB scratch quota, which other lanes share. With `CKPT_ONE=1` and two concurrent runs
     the worst case is 0.5 TB.
   - *CPU type.* The driver restores an image only on the same CPU type. A preempted run that lands on another
     type restarts from scratch. Worth watching; not a blocker.
   - *Resources.* 256 GB is a guess. The X64 referee estimated 64-256 GB. The workstation data (chart (2) rab at
     5 GB after 374 s, in the collapse phase at degrees 18-27 with thousands of pairs left) do not narrow it.
     Staging (change 2) turns the guess for seed 13 into a measurement.
   - *Are four chart-(2) jobs enough?* Yes. Two (one seed, both primes) answer the question at CLAIM level. The
     second seed is insurance against the first constant point lying in the exceptional locus of a dominant
     non-Killing component (probability about deg/p, with an unknown degree) and against an msolve accident.
   - *Do the chart-(1) cross-checks earn their cost?* No (change 1). If chart (2) does not finish, chart (1) is a
     fallback formulation, not a cross-check.

5. **Smoke measurements, guard-weight comparison** (result.md "Tests"). CLAIM, consistent with mine: chart (2) main
   without a slice is killed at 4 GB after 89 s of F4 at degree 32, as hard as `rab`. Stage 3 (the exact `main` run)
   is therefore no cheaper fallback.

6. **New here: V_sigma(12) is zero-dimensional.** CLAIM (mod 2 primes x 2 constant points x 2 charts, w.h.p.). Each
   `_main.ms` cut by a random affine hyperplane gives `[1]` under `-l 44`: 0.8 s in chart (2), 3.2 s in chart (1), at
   most 0.23 GB (`hyperplane_probe.txt`). Positive control of the probe: KC1-KC3 with the guard (a curve) under the
   same hyperplane is not `[1]` (`hyperplane_probe_control.txt`). So, except with probability #points/p, V_sigma has
   no curve. A non-`[1]` rab answer would then mean finitely many non-Killing points, not a positive-dimensional
   family through the Killing points (the M126 Theorem 7(e) phenomenon at lower order). The contrast with the
   unsliced system (out of memory at degree 32) says the cost lies in describing the finite set, not in its
   dimension.

## Errors and overstatements

- `result.md` l. 93-95 ("a miss at both primes needs that mod both") and `cluster/README.md` l. 107 (reading
  table, `[1]` row). With the same integers c at both primes, a correlated miss (c in a hyperplane over Q-bar) has probability at most
  n/10^6. Correct statement: at most n/10^6 + (n/p)^2 per configuration, n = number of Galois orbits of non-Killing
  points.
- `cluster/README.md` l. 107: "At two random points this is evidence that the exceptional symmetric
  constants lie in a proper algebraic subset (heuristic)". It is more precise than heuristic, and narrower than it
  sounds. `[1]` at a random point shows (w.h.p.) that no non-Killing component of {N_k = 0} in Fix x (symmetric
  constants) dominates the constants. Every non-dominant component is invisible (see "What it answers").
- `cluster/README.md`, "Scope": "K != 0 and Q != 0 at a symmetry point and W != 0". On Fix, W = 4 k gam, so K != 0 is
  implied by W != 0. Harmless.
- `cluster/README.md`, stage 2: `CKPT_ONE=1` is suggested in the text but is not in the command, and a pinned
  worktree is not mentioned (change 3).
- None of these affects the inputs or the read-out code.

## Relation to the graph

- (R4) [da2ce361, open] and (N_sigma) [7f470209, partial]: nothing changes now. No graph fact is shown wrong.
- New, can enter now as a note under (R4) (tool level):
  > **Stellarator-symmetric (R4) at a symmetry point (X64 referee, M128).** At a symmetry point of a stellarator-symmetric
  > level-<=4 germ the state lies in Fix = {K = Kb = k, g = i gam, Q = i bet, Q' = Qb' = rho, J = 0} (M126 Lemma 7.1;
  > J = 0 because the involution sigma reverses X with J -> -J). X^k Xi_4 o sigma = (-1)^k X^k Xi_4 for all k, so the
  > odd prolongations vanish on Fix. The rotation by pi and the reversor (g, Q) -> -(g, Q) act on Fix as a group G of
  > order 4, freely on k gam bet != 0. Every even X^k Xi_4 and every Killing condition is G-semi-invariant, and the
  > question descends to (X, B, Z, rho) = (k^2, bet^2, k gam bet, rho) with the same points. Symmetric Killing points
  > of Fix = the solutions of KC1..KC4 (relative equilibria of the U(1) rotation). Exact identities mod 65521 and
  > 65537 at random constants (sigma, R, D1, weights), and exact pull-back identities on the Job S inputs; the
  > N_k checked against Taylor series. ACCEPTED (M128 referee). Evidence: `swarm/M128/review/field_symmetries.py`,
  > `chart_check.py`, `series_fix_check.py` (+ `.txt`).
- New evidence (CLAIM), can enter now under (R4):
  > At two random integer symmetric constant points (M128 seeds 7, 13; h_F < 0), mod 65537 and 65521, the set V_sigma of
  > symmetry points of symmetric level-<=4 germs with W != 0, Q != 0 (truncation N_2..N_12) is zero-dimensional (a
  > random hyperplane misses it; msolve `-l 44` unit, seconds). Evidence: `swarm/M128/review/hyperplane_probe.py`,
  > `hyperplane_probe.txt`.
- After Job S, if all controls are OK and `rab` = `[1]` at both primes of a seed (proposed text, to be checked by the
  result referee):
  > **(R4_sigma) at random symmetric constants (Job S).** At the symmetric constant point(s) (list), every symmetry point
  > of a stellarator-symmetric solution of levels <= 4 with W != 0 and Q != 0 there is a symmetric Killing point, over
  > C, mod 65537 and 65521. CLAIM (unit ideal mod two primes; random target, false-answer probability at most
  > n/10^6 + (n/p)^2). Consequence: no non-Killing symmetric family dominates the symmetric constants. Says nothing
  > about non-Killing solutions over a proper subset of constants, about Q = 0 at both symmetry points, about W = 0,
  > or about non-symmetric germs.

## Open questions

1. **The exceptional set E_sigma.** For which symmetric constants does V_sigma have non-Killing points? Job S can show
   at most that E_sigma is not dense. Does E_sigma contain a hypersurface? Is it empty?
2. Any genuine non-Killing symmetric solution lies on an *excess* component of {N_2 = N_4 = ... = 0} (the dimension
   count below). Is there a structural reason (an algebraic relation forced along every orbit) that excludes excess
   components other than the Killing family?
3. Why is the unsliced 4-variable V_sigma expensive while every hyperplane slice takes a second? Is there a
   decomposition (pencil of slices, triangular sets, rho-resultants) that decides "V_sigma = Killing points" without
   the F4 collapse phase?
4. The case Q = 0 at both symmetry points needs another chart: the field has 1/Q (Prop. 7.1 assumes Q != 0).

## What it answers

- **Premise.** The brief asked for exactly what X64's referee proposed, and M128 delivered it: inputs, read-out, a
  stage-1 gate and a request. It also added a correct reduction that cuts the degrees (14-39 instead of 17-47) and
  the points by 4. Nothing about (R4) is decided yet, and the lane says so.
- **What an answer means.**
  - `[1]` at both primes of a seed: at that constant point, (R4) has no non-Killing stellarator-symmetric solution
    with W != 0 and Q != 0 at a symmetry point (over C, CLAIM). With probability about 1 - deg/p over the choice of
    point, no non-Killing component dominates the 5-dimensional space of symmetric constants. For (N_sigma) this is
    "generic symmetric constants, these germs, levels <= 4": it is not (N_sigma) for any real field, because a field's
    constants are one point that need not be generic.
  - Non-`[1]`: only finitely many candidate points (item 6). Stage 3 then decides whether they are genuine. If they
    survive higher N_k, a non-Killing symmetric family exists over generic constants, and the (R4) route to
    (N_sigma) is dead at level 4 (it would need level 5 or closedness).
- **The user's test (`rounds/R14/critic.md`): if Job S answers `[1]` everywhere, where could a counterexample still
  live?**
  - *Dimension count.* In Fix x (symmetric constants), 4 + 5 = 9 dimensions, the six equations N_2..N_12 leave every
    component of dimension >= 3. A component visible at a random constant point must dominate the 5-dimensional
    constant space, so it has dimension >= 5: two dimensions of excess, like the Killing family. A non-Killing
    solution set of the ordinary (non-excess) kind lies over a subset of constants of codimension >= 2 at K = 12. For
    the full system (all even N_k) it exists only through some structure. A rigid non-Killing solution at special
    constants is exactly what a single counterexample field could be, and **Job S is blind to it by design**. A `[1]`
    is, in fact, the expected answer unless the level-4 system carries a second structural family like the Killing
    one.
  - So a counterexample could still live:
    - (i) at symmetric constants in E_sigma, a proper algebraic subset of unknown dimension and location;
    - (ii) at germs with Q = 0 at both symmetry points;
    - (iii) at W = 0;
    - (iv) in non-symmetric fields, i.e. the general (N).
  - *What we would learn about (i):* only that it is not everything. This is the pattern the critic describes:
    the generic case is excluded, and the exceptional set stays where it was.
  - *Why still run it:* the informative outcome is the failure. It costs 0.5 TB for at most two days, it is the only
    form of (R4) in reach, and a non-Killing generic family would redirect the jet route at once. Hence the reduced
    submission, and the orchestrator should not plan further rounds on (R4) by sampling constant points.

## Tools and techniques

- **Field-level symmetry identities give all-order statements.** Checking X(Lx) = +-L X(x) and Xi_4 o L = Xi_4 on the
  9-dimensional field (seconds) proves the parity and vanishing patterns of every X^k Xi_4 at once. Checking the
  prolonged polynomials only covers the orders computed. `field_symmetries.py` is reusable for any (R4)-type system.
- **The hyperplane probe** (`hyperplane_probe.py`) tests zero-dimensionality of a guarded system in seconds, even when
  the system itself is out of reach. Use it before any cluster run whose read-out assumes finiteness.
- **Series check of exported equations at points** (`series_fix_check.py`): a second derivation from the vector field
  that shares nothing with the polynomial prolongation code except the field. It fits the monomial factor by
  multiplying one coordinate by a primitive root; a factor 2 fails at 65537, where 2 has order 32.
- **M128's quotient by a free sign group** (`gen_jobS.py --chart xbz`): it generalises to any system with diagonal sign
  symmetries, and should be tried on the general (R4) (X64 Next steps 2 suggested a Z/2 there).

## Important

- **The request is sound; submit it with the four named changes** (top of this file). No graph fact is shown wrong.
- **Scope of a success** must be stated as "no non-Killing family dominating the symmetric constants", not as progress
  on (N_sigma) for real fields (critic's test above).
- **Rule gap** (`rules/CLUSTER.md`, Submitting): the calibration rule for runs of 128 GB or more presupposes a symbolic
  parameter ("on a line"). For a parameter-free system it prescribes nothing; M128 improvised a capped comparison.
  The rule could say: for parameter-free systems, compare g on a sliced or truncated version, or accept g = 4.

## Next steps

1. Submit Job S as recommended; the result referee checks the hashes, the commit logged by the driver, and the
   read-out.
2. Do not spend more on sampling constant points for (R4). To reach E_sigma, put one symmetric constant on a random
   line (one extra variable): `[1]` there would show E_sigma has codimension >= 2, and a non-`[1]` answer would give
   explicit exceptional constants. Feasibility first, on the workstation: the hyperplane probe shows that slices are
   cheap. Try "one constant free, one Fix coordinate sliced" to see whether F4 stays in the second regime.
3. A theory lane on open question 2 (excess components), in the spirit of X59's referee ("does the system force an
   algebraic relation along every orbit?"). Every hypothetical counterexample must sit on such a component, so it
   is the only route here that touches the exceptional set.
4. Open question 3 is cheap to probe (1-2 h): decide "V_sigma = Killing points" from slices or from a triangular
   decomposition, which could replace Job S-type cluster runs altogether.

## Addendum 2 Dec 2026: the cluster result of Job S (M128/JOBS)

Referee of the cluster result (Claude Opus 5.5): `swarm/M128/REVIEW_JOBS.md` (written there at the orchestrator's
request; script and log in `review/jobs/`). Verdict: the result holds as reported. At seed 7, in the quotient chart,
rab = [1] mod 65537 and mod 65521, so ALL KILLING (CLAIM). Input, code, reading and meaning checks all pass. It is a
detector result, not evidence for (N_sigma).
