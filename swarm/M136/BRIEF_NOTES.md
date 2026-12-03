# M136 brief notes (brief writer, Opus, 3 Dec 08:00-08:45, cores 8-11)

## Closest earlier work

- **M132** (R4_sigma at all constants; `swarm/M132/result.md`). It ran the census of V(30) at all symmetric constants
  and all W, at p = 13, 17, 29, 37, 41 (both charts) and p = 53, 61 (k = 1 chart); the only non-Killing survivors are
  the reductions of P*. C53t and C61t are still running.
- **M132's level-4 ladder.** Rung 1 and rung 2 give [1] at two primes. Rung 2 took 5-8 h and about 290 GB, and rung 3
  is estimated at about 20 TB.
- **M132's referees.** Every non-Killing helical germ fails the level-5 W-equation, at all constants (graph 828a3af9,
  90f798f4).
- **X73.** Level 5 as rational first integrals (d5aef20e), and the export of the level-5 rows (c0286807).
- **M132's next steps.** In `result.md`, 1 is "(R5_sigma) with the level-5 conditions in the inputs" and 2 is "the
  census at more primes with level-5 as a filter ... sharpens only the isolated-orbit estimates". In `REVIEW.md`,
  Next steps 3 is the same elimination idea.

## What is new

- **In the census as given: nothing on the primes already run.** V5(F_p) lies inside V(F_p): a level-5 solution is
  a level-4 solution. The level-4 census survivors are reductions of P*, and these fail the filter at order 2. So
  the level-5 census answer at 13, 17, 29, 37, 41 (both charts) and 53, 61 (k = 1) is already known: no non-Killing
  point (CLAIM per prime). New primes cost p^7 per chart with M132's tooling, and add only a factor of about 0.4-0.5
  per prime to the miss estimate for isolated orbits. A counterexample could still hide in the same place as before.
- **In the brief:** the elimination with the level-5 W conditions. The first test shows these conditions are small,
  independent of the N_j, and one per order. With them rung 1 becomes trivial, and P*'s constants give [1] with no
  helical guard.

## First test (all exact mod p, internally checked; `brief/`)

1. **The filter** `l5w.py`: the mixed level-5 W rows of X73's export along M132's Hurwitz orbit, and the consistency
   of the linear system in m.
   - L4_W11 vanishes identically along orbits, a sanity check of the evaluator.
   - Three Killing points mod 1000037 are consistent at every order up to 8. The rank in m is 2 (4 unknowns) and 1
     (symmetric unknowns).
   - The six helical census survivors (mod 13, 41, 53, k = 1 chart) are inconsistent from order 2: augmented rank 5
     against rank 4.
   - Output: `test1_controls.txt`.
2. **Counting** (`test2_count.txt`; Jacobians mod 1000037 via evaluation mod p^2, at two random Fix points):
   - the W residuals add exactly one independent condition per order n >= 2, in both the 4-unknown and the
     symmetric form;
   - N_2..N_2k have rank k;
   - N_2, N_4, N_6 with W_2..W_6 have rank 8;
   - the degrees in the constants are given in BRIEF.md.
3. **Generator** `build_l5.py`: msolve inputs at any rung, cross-checked against the filter at three random points
   for each of W_2..W_7.
   - Rung 0, random constants: level 4 and level 5 both give [1] in under 3 s.
   - Rung 0 at P*'s constants mod 65537: level 4 gives a basis of 4 elements (the helical pair, as M132 found);
     level 5 gives [1].
   - Rung 1 (R1's plane), with sound linear algebra: `rab` = [1] at 65537 and 65521 (4.5 s, 0.75 GB, 4 threads);
     `kill` = `ctl` = 15 elements; `main` is not unit (37 elements). With -l 44 the result is the same.
   - Rung 1 with only N_2, N_4, W_2..W_4: `main` 20 s; `rab` killed at 3 GB. More equations made it cheaper.
   - Rung 2: `rab` and `main` killed at 2.6 GB after 70-105 s, with W_2..W_7 or W_2..W_9.

## Likely failure point

The growth from rung to rung. At level 4, memory grew about 75-fold from rung 1 to rung 2. If level 5 grows the same
way:
- rung 2 needs tens of GB, which is fine on the cluster;
- rung 3 needs terabytes, and the top (8 unknowns) is out of reach by plain F4.

The level-5 system is square at low order, and that may lower the degree of regularity: I could not measure this
beyond rung 1 in 3 GB. If the top stays out of reach, the lane ends with ladder rungs. The critic's test calls that
"a measurement towards the top", not an answer.

A smaller risk: W_n uses the pivot rows n = 0, 1. These are necessary conditions, so a [1] answer is decisive. A
non-unit answer needs the full consistency check before it means anything.

## Recommendation

**Do not run the census as given.** At the primes already run its answer is a corollary (above). This corollary can
go into the graph now:
- under (R5) [4033d044], CLAIM per prime;
- with M132's census files and `swarm/M136/brief/test1_controls.txt`;
- after a referee looks at the filter.

New primes cost days of cluster time each and only sharpen the miss estimates.

**Launch M136 with the changed problem in BRIEF.md**:
- (R5_sigma) at all constants by elimination, with the level-5 W conditions added to M132's ladder;
- same setup (repository, cluster, Opus xhigh, cores 8-11, 3 GB, 4 h);
- angle: M132's ladder tooling instead of its census tooling. The census filter stays as a cross-check and for C53t
  and C61t.

Why: it is the decision the census can only approximate. It is M132's next step 1 and its REVIEW's next step 3,
which the problem line cites. Its first rungs are now cheap, and P* needs no guard at level 5.

Risk: the top rung may stay out of reach (above). Ask the lane to submit rung 2 at both primes at once, so the growth
is known within the first hour.

If the user wants the census anyway, the useful version is new primes, with the W conditions moved into the
enumeration so the cost per point drops below p^7.

## Rules

Nothing wrong found. Possibly worth noting: `BRIEF_REPO.md` asks for no brief when the problem as given is solved.
Here the given census was answered by a corollary, and the problem behind it was not: I wrote the brief for the
latter and flagged the change.

## Commands (from the repository root; outputs in `brief/`, msolve inputs regenerable into `scratch/brief_runs/`)

- `swarm/sw run M136 swarm/M136/brief/test1_controls.py` -> `test1_controls.txt`
- `swarm/sw run M136 swarm/M136/brief/test2_count.py` -> `test2_count.txt`
- `swarm/sw run M136 swarm/M136/brief/build_l5.py --d 0 --seed 7 --p 65537 --nmax 4 --Kxi 4 --l4 12 --run 300` -> `build_l5_d0.txt`
- `... build_l5.py --d 0 --seed 7 --p 65537 --nmax 7 --Kxi 6 --l4 12 --gw 1 --consts 37649,36211,27251,6766,51908 --kinds main --run 300` -> `build_l5_pstar_p65537.txt` (P*'s constants mod 65537, the conjugate with gam^2 a square)
- `... build_l5.py --d 1 --seed 7 --p 65537 --nmax 4 --Kxi 4 --run 600` -> `build_l5_d1.txt`
- `... build_l5.py --d 1 --seed 7 --p <65537|65521> --nmax 7 --Kxi 6 --gw 4 --kinds main,ctl,kill,rab --run 400` -> `build_l5_d1_W7_sound_p<p>.txt` (the same with `--linalg 44`: `build_l5_d1_W7*.txt`)
- `... build_l5.py --d 2 --seed 7 --p 65537 --nmax 7 --Kxi 6 --gw 4 --kinds rab,ctl,kill,main --run 900` -> `build_l5_d2_W7.txt`; `--nmax 9 --Kxi 8 --linalg 44 --kinds rab` -> `build_l5_d2_W9.txt`
