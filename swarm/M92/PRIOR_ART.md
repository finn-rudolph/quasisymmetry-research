Last updated 2026-11-25 09:20 by the prior-art checker of M92 (Claude Opus 5.5)

# M92 prior-art check: the (ii-a) container E_A (R11 I70)

Question (orchestrator, 25 Nov): compute E_A = {invariant stage-9 jets y over (h, g, 0), g != 0, q(y) != 0,
(1, -1) in Pi(y)} (fact 4fdfb117; M40 `theorem.md` Sec. 0, 2), its real points over D_ell,0 = {g (g - 4h) > 0} and
pi(E_A(R)); if non-empty, decide the (ii-a) first target (f55883cb) at its points. The hope: pi(E_A(R)) cap D_ell,0
empty (Theorem 1 then needs no first target) or small (finitely many stage-10 tests), making the integral-model
programme (M83/M85/M86, about 15-20 %, M85 REVIEW) unnecessary for Theorem 1.

Evidence words: `rules/COMMON.md`. Everything below that was computed is numerical (float64) or CLAIM mod p, one
engine, internally checked only, unrefereed. Scripts and outputs: `swarm/M92/prior/`. About 1.5 core-hours in all.
The runs before 08:55 were started from the shell (before the rule of commit d38977e); those after it through
`swarm/sw run M92`.

## Answer in brief

1. **E_A(R) cap D_ell,0 is not empty (numerical).** A real arc of E_T(R) from M81's cluster run (start 16779, minus)
   runs into s = 0 with q != 0; from its last point Newton converges to a regular real zero of E_A's square system at
   s = 0: (h, g) = (0.53923354, -0.38080195), q = 0.1046, g (g - 4h) = +0.966 (in D_ell,0), relative residual 2.7e-16,
   scaled condition 1.6e6, rank C = 26 (`prior/ea_real.txt`). 24 more real half-arcs end the same way inside D_ell,0,
   some pairs at the same place (`prior/m81_s0_ends.txt`). The "empty" branch of the hope is gone; the first target is needed at real points.
2. **E_A is large.** Its isolated points are the s -> 0 ends (with q != 0) of branches of E_T (Sec. 2, an argument),
   and about a third of E_T's witness points over h = 1 end there: of 120 random points of M79's union tracked from
   the plane h = 1 to the plane s = 0, 41 run into s = 0 with q != 0, and 35 of these converge to regular zeros of
   E_A's system at s = 0 (all non-real). With >= 183889 points of E_T over h = 1 on M65's component (edc3b52d),
   E_A has of the order of 5e4 complex points on that component alone (heuristic extrapolation).
3. **Formulation trap at s = 0.** The free even coordinates of M40's model change at s = 0 (e7_0 replaces e7_4):
   M56's Q-model with e7_4 = 0, M70's cores, M65's system 'ET' and M79's evaluators are singular there. In the s = 0
   chart (e7_0 held) the system is regular. Pi did not change with the free coordinates on five slices at two primes
   (CLAIM), so E_A finite (a union of free families over finitely many (h, g)) stays the expectation.
4. **Consequence.** Theorem 1 needs the first target at every point of pi(E_A(R)) cap D_ell,0: a finite set
   (expected) of unknown size, plausibly 1e2-1e3 points (E_T's real fraction over h = 1 is about 1 %; heuristic).
   Proving it complete is the wall of E_T's plane sections (K63; M79's Route 1 priced out at 2e4-9e4 core-h, no
   completeness argument). The restricted container does not make the integral-model programme unnecessary.

**Recommendation: do not launch the lane as asked.** Optional instead: a short certification lane (MISSION.md; Opus,
hours) that makes items 1 and 3 exact, tests stage 10 at the certified real E_A jet, and closes I70 in the graph.

## 1. Closest earlier attempts

- **M40** (round 8; `swarm/M40/theorem.md`, `result.md`): Pi, Theorem 2 and Cor. 2.1 (b) (ae63ff29); the case table
  (s = 0, q != 0: "jets with (1, -1) in Pi" = E_A); Sec. 5 counted "isolated points for (ii-a)". Census of the plane
  s = 0 mod 53 (`runs/census_planeIIa_p53.jsonl`): **913 of 2756 points (h = 0..17), not the whole plane** as the
  summaries since then say; 16 rank drops, none with (1, -1) in Pi. A census counts F_p-rational points of a finite
  Q-set: on average about as many as the set has Q-irreducible components, whatever its degree. So it measured
  neither the size nor (on a third of one plane at one small prime) emptiness.
- **M70** (`swarm/M70/`): the cores EC9 and N, valid on h g s != 0 (176699ef, e5f61417); a separate chart at h = 0
  (841e645a). Nothing at s = 0.
- **M65, M79, M81**: E_T(R) not empty (45dd7b17); E_T over h = 1 has > 1e4 certified points (902f1626) and >= 183889
  points on M65's component (edc3b52d, numerical); M70/ET_LINES and ET_PLANES died, Route 1 priced out (K63, M79
  REVIEW verdict 4); stage 10 excludes 1464 certified real E_T jets (b439afee); M81's real arcs, locally and on the
  cluster (ARCS, job 30244094; outputs in `swarm/M81/scratch/`, not in git).
- **M52, M61, M84, M64, M63, X37**: the first target in the line coordinates at s0 = 0, decided mod p at two primes in
  every piece (f55883cb); M63's five functionals at s0 = 0 (f306189d), the jet-side stage-10 test at s = 0.
- **Container theorem** (`rounds/R10/container_theorem.md` C2, SR2) and **M89** (4fdfb117, e78f3c05): E_A defined;
  "expected finite (two conditions on a 2-fold)"; never computed. `rounds/R10/STRATEGY_i.md` Sec. 7 (same count).
- **M83, M85, M86**: the first target over Q by the integral model (about 15-20 %).
No earlier attempt computed a point of E_A or followed E_T to s = 0.

## 2. What is new

- **E_A lies on the closure of E_T (argument; heuristic grade until written with hypotheses).** At s = 0,
  v(y) = q (1, -1); in general v = q (1, -1) + s (4h, g - 4h). Near a jet y0 of E_A where the stage-9 cover over
  (h, g, s) is a smooth 3-fold (free families divided out) and rank C = 26 (bcdabf6c), Pi(y) = ker S(y) with S the
  2 x 2 Schur complement (analytic), and {v in Pi} = {S v = 0} is two equations: each of its components through y0
  has dimension >= 1. A component not inside s = 0 is a branch of E_T's closure (g, s != 0 near y0); one inside s = 0
  is a curve in E_A. So **if E_A is finite, it equals the closure of E_T meeting {s = 0, q != 0}**, and its degree is
  bounded by, and plausibly comparable with, the number of points of E_T on a plane. E_T's closure also meets s = 0 on
  Gamma = {s = 0, q = 0} (there v = 0), at the points of Gamma where det [S (1, -1) | S (4h, g - 4h)] = 0; along such a
  branch q / s tends to a finite limit. A real point of E_A at which the closure of E_T is smooth is the end of a real
  arc of E_T(R).
- **Measurements** (Sec. 4): E_A not empty, also over R in D_ell,0; about a third of E_T's plane section; the change
  of free coordinates at s = 0.
- **I70's first test would not have decided anything.** "E_A on a line h = const mod a large prime with M40's engine"
  is a census of p slices: a finite E_A meets a general line nowhere, and a line sees about 1/p of E_A's F_p-points.
  "The plane mod p on the cluster" as a census counts F_p-points (Sec. 1), as an F4 system it is of the class of E_T on
  a plane, which died (K63; M88/T2, ET0 on h = 0, is the running test of that class with msolve master).

## 3. Expected failure mode

For the question as posed: completeness. Every real point of E_A in D_ell,0 needs its own stage-10 test, and nothing
known bounds or enumerates them: a mod-p degree of E_A needs F4 on the s = 0 plane (E_T-plane class, died), a
numerical witness set needs E_T's complete plane section (no upper bound after 183889 points), and a certified count
needs both plus an integrality argument of M83/M85's kind. The pointwise tests themselves will pass (every E_T jet
tested so far is excluded by stage 10), and the result would be another "stage 10 excludes the N jets found", which
does not change what Theorem 1 assumes.

## 4. Cheapest decisive first test: what was run

Tools reused unchanged: M79's `etfast.PlaneSys` and `trk.Tracker` (M70's kernel form of E_T, plane family), M79's
referee's `Model56` (M56's raw Q-model, M65's system 'ET'), M81's `arcs.track`, M40's engine and slice reduction.

- **T1. Real arcs at s = 0** (`prior/m81_s0_ends.py`, output `m81_s0_ends.txt`). M81's arcs stop at |s| < 1e-7
  ('gsh_zero') or by step failure. Cluster run ARCS: 2004 half-arcs; 28 end at s -> 0 by 'gsh_zero', all with q -> 0
  linearly (|q/s| <= 61): crossings of Gamma, not E_A. But 387 more end (step failure, |X| large, MAXSTEPS) at
  |s| < 0.05 with |g| > 0.01; most have q / s bounded (Gamma again), and 78 have q clearly non-zero
  (|q/s| from 30 to 1e4), 25 of them in D_ell,0 (some pairs of half-arcs end at the same place). The kernel form's condition grows like s^-4 near s = 0 where
  q != 0 (T2), so these are arcs running into E_A.
- **T2. Complex witness points to s = 0** (`prior/ea_limits.py`, `ea_limits_s1{1,2,3}.jsonl/.txt`,
  `ea_summary.py/.txt`). 120 random points of M79's union over h = 1 (seeds 11-13), tracked along planes
  (1 - t)(h - 1) + t gamma s = 0 to t = 1 - 10^-8 (random complex gamma). Ends: 41 with s -> 0 and q -> q* != 0
  (tracker stops near s = 1e-3, condition about 1e11), 44 with q / s bounded (Gamma), 2 with g -> 0, 33 failed earlier
  or unclassified. Along two such branches the full stage-9 jet (lifted and polished in M65's 'ET') stays bounded:
  |y| = 8, 26, 36, 40 at s = 0.12, 0.037, 0.011, 0.0035 (`ea_jetsize.txt`).
- **T3. Confirmation at s = 0 in a second formulation** (`prior/ea_newton0.py`, `ea_newton0_s1{1,2,3}.txt`). E_A's
  square system at s = 0 in M56's raw Q-model, in the free set of s = 0: z = (y0[28] incl. e7_4, w[26], h, g), e7_0
  held, e8_* = 0, equations F(y0; h, g, 0) = 0 and M[:, I + (30, 31)] (w; 1, -1) = 0 (56 x 56; no cores, no division
  by s). From the 41 ends: 35 converge (relative residual <= 6e-16, scaled condition 4.6e5-1.8e8, rank C = 26 with
  sv27/sv1 about 1e-17 and sv26/sv1 >= 1e-6, q != 0, g != 0); 6 do not converge from their start. All 35 are
  non-real, pairwise distinct.
- **T4. Real E_A points** (`prior/ea_real.py`, `ea_real.txt`). Four arcs of T1 inside D_ell,0 re-tracked with M81's
  tracker, lifted, polished in 'ET', then T3's Newton from the real start: one converges, to the real point of item 1
  of the brief; three diverge from starts at s = 1.3e-3 to 6.8e-3 (a better start, e.g. a homotopy in s in a chart
  transversal to both free sets, is for the lane).
- **T5. Free coordinates at s = 0** (`prior/s0_free.py`, `s0_free_p53.txt`, `s0_free_p65521.txt`; `s0_evenjac.py`,
  `s0_evenjac.txt`). M40's reduction leaves {e7_0, e8_0, e8_2, e8_5, e8_6} free at s = 0 (at s != 0 {e7_4, ...}).
  With M56's choice the 28 x 28 even Jacobian has a singular value of 1e-20 at every random point of s = 0 (1e-11 to
  1e-9 at s = 1e-3); with the s = 0 choice it is regular. The odd matrix changes with the free coordinates, but on
  (1, 22, 0), (2, 34, 0), (13, 8, 0) mod 53 (each with one non-rigid jet) and (3, 7, 0), (-5, 11, 0) mod 65521, rank C,
  rank M and the direction of Pi are the same for four random choices of the five free values (CLAIM; msolve 0.11.0
  named explicitly, since the workstation's master build has no suite pass yet).

What would change the reading: a referee finding that the real point of T4 is not a regular zero (Krawczyk), or
that the s = 0 chart misdescribes N_9 at s = 0 (M40's model is validated only at random points).

## 5. Required reading (for any lane on E_A)

Facts (`swarm/sw facts show <id>`): 4fdfb117, ae63ff29, dd5bb762, 176699ef, e5f61417, bcdabf6c, 841e645a, 45dd7b17,
902f1626, edc3b52d, b439afee, 13aaadad, e78f3c05, f306189d, f55883cb. Files: `swarm/M40/theorem.md` Sec. 0-2, 5;
`swarm/M65/m65_et.py`, `swarm/M65/s9_et_cert.py` (the Krawczyk certificate of an E_T jet);
`swarm/M79/review/ref_et56.py`, `ref_sample.py` (the referee's certificate chain); `swarm/M81/result.md` Sec. 1
(stage 10 at certified jets); `swarm/M63/result.md` Sec. 5 (Omega and the five functionals at s = 0);
`rounds/R10/container_theorem.md` (C2, SR2); this file and `prior/`. Knowledge: K63, K45 (free directions), the
numerics paragraph of `knowledge/INDEX.md` (K46, K24).

## 6. Recommendation

**Do not launch the lane as asked.** Its premise is refuted at the numerical level: E_A(R) cap D_ell,0 is not empty,
E_A is about a third of E_T's plane section, and enumerating its real points completely is the wall that stopped E_T
on planes (K63) and M79's Route 1. Testing stage 10 at the real points found would repeat M81 at s = 0 without
changing Theorem 1's dependence on the first target. The integral-model programme (M86) and the mod-p status of
f55883cb are not made unnecessary.

**Optional, small (the user chooses): a certification lane** (`MISSION.md`): Krawczyk certificates of real E_A jets
in D_ell,0 (at least T4's), the stage-10 test at each (M63's five functionals at s = 0), the s = 0 chart and the
free-coordinate independence of Pi at s = 0 made exact, and the E_A-on-E_T statement written as a lemma. Value: it
turns this check into graph facts (4fdfb117's note "pi(E_A(R)) may be empty" becomes "not empty, certified"), closes
I70, and leaves a tool pitfall on record. Opus (computation and certification pipeline; the formulation work is
small). Hours, not days. If the user prefers no lane, a referee should grade this check (`rules/REFEREE.md`, last
paragraph of "Prior-art check") so that its findings enter the graph at their numerical level.

What the brief had to give up against the question: "compute E_A and pi(E_A(R))" (all of it) is dropped as walled;
"decide the first target at its points" is kept only for the certified points (a statement about those points, not
about pi(E_A(R))).

Candidate knowledge entries for the referee: (a) the restricted container is the s = 0 trace of E_T, as large as
E_T's plane sections, with real points in D_ell,0 (scope: numerical, this check); (b) tool pitfall: at s = 0 the free
even coordinates of M40's model change (e7_4 -> e7_0), so M56's Q-model, M70's cores, M65's 'ET' and M79's
evaluators are singular at s = 0; (c) a census of a finite set mod p counts its Q-components, not its points.
