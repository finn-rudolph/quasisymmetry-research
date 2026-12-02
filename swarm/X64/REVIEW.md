Last updated 2026-12-02 by the referee of X64 (Claude Opus 5.5)

# X64 review: (R4) at W != 0 by computer algebra; stopped at the gate

Refereed: `BRIEF.md` (the orchestrator's brief, = `lane/BRIEF.md` without the start-time lines), `lane/result.md`
(160 lines), `lane/NOTES.md` (status line), `lane/INBOX.md` (empty), all 15 scripts of `lane/` and `lane/check.sh`,
the attachments (`M126_sections_4-7b.md` Sections 7 and 7b, `M126_code/r4_test.py` and `reduce4.py`, `polys/`,
`X59_referee_elimination.py`), and the lane's transcripts in `lane/measurements/`. Compared with
`swarm/M126/REVIEW.md` (verdict 9: Proposition 7.1 ACCEPTED; open question 1: (R4)) and the graph fact (R4)
[da2ce361] (through `swarm/sw facts show`; I did not read or touch `knowledge/graph/`, which the round-13 record
referee is checking).

All runs through `SW_CORES=0-7 swarm/sw run X64 ...` (at most 5 GB) on a scratch copy of `lane/`
(`sha256sum -c SHA256SUMS.txt`: all OK). My files are in `review/` (logs as `.txt`; `*.log` is gitignored):
- `rerun_proof.txt`: `check.sh`'s `proof` part, step by step: all 13 steps exit 0 with the printed results of
  `result.md`; `r4_exact.json` regenerates byte-identically; about 60 s in total.
- `rerun_slices_census.txt`: `check.sh`'s `slices` and `census` parts: all assertions pass (four slices 4 s, the
  five-free torus fibre 116 s, census p = 13 in 44 s, p = 17 in 205 s); the totals of `result.md` reproduce exactly.
- `series_check.py` (11 s; `series_check.txt`): an independent construction of X^k Xi_4 (verdict 1).
- `curv_general.py`, `curv_cd_branch.py`, `cd_points.py`, `run_curv_records.sh` (`curv_*.txt`): the
  constant-curvature branch with the curvature level and W free (verdict 9).
- `feas_slice.py`, `dreg.py`, `killing_tvalues.py` (`feas_runs.txt`; msolve progress logs `work/feas_*.txt`, final
  outputs `work/*.out`): feasibility measurements for the decisive test (section "Feasibility"). The progress log of
  the finished five-free run was overwritten by the later control run with the same variables; its verdict, time and
  memory are in `feas_runs.txt`, its matrix profile is quoted below from my notes.
- `sym_fix.py` (`sym_*.txt`, `work/feas_sym*.txt`): the stellarator-symmetric form of the test (my proposal, section
  "Feasibility").
The lane's `measure` and `stress` parts were not rerun; `feas_slice.py` measures the same kind of computation.

## Summary

- **(R4) is still open, and the lane says so.** Nothing in X64 decides it at any parameter point. What is new and
  sound: exact, reproducible infrastructure (the prolonged numerators X^k Xi_4 to k = 14, checked against an
  independent construction), the Killing locus at fixed constants, a codimension-3 statement for the first three
  prolongations, an exhaustive finite-field census at two small primes, and a characteristic-zero theorem on the
  constant-curvature branch at one data point.
- **The decisive cross-checks hold.** (1) My own series construction of X^k Xi_4 from `polys/` (different code, the
  prime 1000033, my own constants and state) agrees with the lane's raw and quotient prolongations through k = 12.
  This ties the lane's input to M126's Proposition 7.1 (Xi_4 = 6 e03|_{h_FFF=0}/K^3, and K e12 = 3 Kb e03 along the
  series). (2) The bound 2 <= dim V <= 6 is correct, over the algebraic closure, at the sample and for generic
  constants in characteristic 0. The upper bound comes from the first three of the X^k Xi_4 alone (they are
  independent on the whole chart); it says nothing about (R4). (3) The census is exact; as evidence for (R4) it is
  weak (quantified in "What it answers"). (4) The constant-curvature theorem is correct (char-0 certificate read line
  by line, rerun, and re-implemented independently mod p). I extended it, mod 65537 at two constant points, to the
  c = d sub-branch for every curvature level and W, and to the open branch off finitely many (curvature, W) pairs.
- **A scope point the lane missed.** The lane's six-coordinate test fixes W (delta) at a random value.
  W is conserved along solutions. At fixed constants a non-Killing component of V needs only dimension 2 (orbit and
  phase), so it can sit over finitely many W values. A random W misses such a component. Even finished, the
  six-coordinate test would decide only components that dominate the (constants, W) space. The test that decides
  (R4) at one constant point has W free: **seven** free coordinates in the t = t0 slice, with the Killing points of
  the slice as built-in positive control, plus the constant-curvature branch at all (t, W). The census (all delta)
  and the dimension bound (all delta) are not affected.
- **Feasibility (asked).** Measured here with msolve (table in "Feasibility"): four free coordinates finish in
  0.1 s, five free in 5 min and 1.8 GB (another five-free slice did not finish in 13 min), the lane's six-free
  fixed-W slice is killed at 5 GB at F4 degree 20 with nonzeros doubling per degree. Extrapolated: the six-free
  fixed-W test needs 0.1-1+ TB and days; the decisive seven-free W-free test is beyond a 1 TB node in this
  formulation. And even a full decision at random constants gives only generic (R4): (N) off an unknown exceptional
  set of constants, which includes in spirit the stellarator-symmetric constants where (N_sigma) lives. **No cluster
  campaign on the general (R4).**
- **A better target (my proposal): the stellarator-symmetric form of (R4).** Every symmetric solution passes through
  a symmetry point, where the state lies in a 4-dimensional set Fix (M126 Lemma 7.1) and the odd X^k Xi_4 vanish
  identically (checked). So the symmetric problem at one symmetric constant point, with W free and without slicing,
  is: are all points of Fix /\ {X^2 Xi_4 = X^4 Xi_4 = ... = 0} Killing? Four unknowns, five equations of degree 16-40.
  On the workstation (four runs, up to 18 min) F4 climbs to degree 34-35, then falls back to degrees 20-25 producing
  hundreds of new low-degree basis elements, and is killed at 5 GB in that phase: undecided. It is a modest cluster
  job (Job S below: 64-256 GB, at most a day) and decides (N_sigma) at generic symmetric constants (CLAIM), or
  produces a non-Killing symmetric germ through level 4.
- **Rules.** The transcripts that `result.md` cites as evidence (`lane/measurements/*.log`, e.g. l. 73) are not in
  git: `.gitignore` ignores `*.log`. They should be committed renamed to `.txt` (128 KB in all).

## Verdicts

1. **Export, coordinates, prolongation recurrence; the two constructions of X^k Xi_4** (`result.md` l. 9-34).
   The exported polynomials (Q'', conj Q'', Im(conj Q Q'''), Xi_4: 34, 34, 184 and 801 terms) are M126's
   `r4_test.prepare`, i.e. Proposition 7.1 (ACCEPTED, M126 review verdict 9); `r4_exact.json` regenerates
   byte-identically. I re-derived by hand the quotient field (Xt = -t(A+B), Xa = h_F - 2bc - aA, Xc = c(u+B-A),
   Xd = d(v+A-B), Xu = Q''/Q - u^2, Xv likewise, Xj), b - a = delta t, the inverse section (K = 1, Kb = 1/t,
   g = a, gb = b/t, Q = ct, Qb = d/t) and the recurrence N_{k+1} = Y N_k - N_k sum e_l Y_l/x_l (X(N/x^e) multiplied
   through by the monomial M). The lane's own cross-check (`verify_r4.py`, a coefficient lift from `polys/`)
   reproduces: k <= 14 at a random state and at M126's Killing datum mod 65537 (value 32937 = 1424911/21875, then 14
   zeros), k <= 8 mod 13, k <= 10 mod 17.
   **Independent check** (`review/series_check.py`): I parse `polys/` with sympy and integrate (L2). I then solve
   C3 = 0 (order s^n) and w11 = 0 (order s^(n-1); at n = 0 the input J = Im(conj Q Q'')) for the new Taylor
   coefficients, measuring the affine 2x2 map by evaluation (no use of the leading-term structure that `verify_r4.py`
   uses). Then Xi_4(s) = 6 e03/K^3, and K e12 = 3 Kb e03 along the series. At p = 1000033, with random constants,
   delta and state of my own (lifted with a random phase), X^k Xi_4 for k = 0..12 agrees exactly with the lane's raw
   and quotient numerators. **ACCEPTED** (formulas by hand; values by two independent constructions at random points
   modulo three primes; sample-point identity checks are what is needed for an input of this kind).
2. **X^k Xi_4 to k = 14 fits in memory** (l. 36-48: 4.2 M terms raw, 1.7 M in the quotient; 0.55 / 0.24 GB).
   CLAIM (measurement; not rerun, but `verify_r4.py --k 14` builds both to k = 14 in 22 s here). Correct and useful:
   the prolongations are cheap; the elimination is the bottleneck.
3. **The Killing control** (l. 50-63). The equilibrium formula and its converse are correct (re-derived). At the
   sampled constants the Killing locus is the curve cut by two coprime polynomials of degrees 7 and 10 in (a, b, t):
   dimension 1 in the phase quotient with W free, 2 in the nine states (`killing_family.py`, rerun). At
   delta = 19325 it is 12 distinct points, each a simple isolated point of the first seven conditions
   (`killing_r4.py`: d(Y^k Xi) = dXi (dY)^k at an equilibrium; the determinant adjoined gives the unit ideal; rerun).
   **ACCEPTED** (exact mod 65537, one constant point).
4. **Codimension 3 of the first three prolongations at fixed delta** (l. 65-75, `height_r4.py`). Checked step by
   step: finite j-fibres project into V(R12, R13, R23); gcd(R12_prim, R13, R23) = 1 on a random line, with
   deg R12_prim (40) kept there, excludes a common factor; infinite j-fibres need A = T = D0 = 0, where A is affine
   in u with unit coefficient, T depends on (t, c, d) only, and the (a, v)-coefficients of D0|_{A=0} have no common
   factor with T on the torus. Krull gives the lower bound. **ACCEPTED** (exact mod 65537 at one constant point and
   delta; rerun).
5. **The same for generic constants in characteristic 0, and with W free** (l. 77-95, `universal_r4.py`,
   `all_w_r4.py`). The transfer is correct: Gauss's lemma plus preservation of the state degree under
   specialisation (R12_prim has state degree <= 40 universally and 40 on the modular line; the same for T). For all
   W: R12 at two state points, as polynomials of degree 13 in delta (kept mod p), has gcd 1, so R12 never vanishes
   identically; T is nonzero for every delta. Nonemptiness by openness of the etale locus around a modular Killing
   point is correct. Hence {X Xi_4 = X^2 Xi_4 = X^3 Xi_4 = 0} has pure dimension 6 in the nine states (5 in the phase
   quotient with W free), and **2 <= dim V <= 6 over the algebraic closure**, at the sample and for generic constants
   in characteristic 0, as claimed. **Accepted in outline** (logic read line by line, scripts rerun; the universal
   computation not re-implemented). **Meaning:** only that the first three conditions are independent everywhere on
   the chart. A non-Killing component needs only dimension 2 at fixed constants, so the bound is no evidence for
   (R4) in either direction.
6. **Sliced ideals** (l. 97-109). Reproduced: (u, j) unit at k = 3 (length 11 at k = 2), (u, v, j) unit at k = 4
   (69), (a, u, v, j) unit at k = 5 (654), Killing control 69 -> 1; the five-free fibre (delta, t, cd fixed) unit at
   k = 8 (msolve, 116 s). **CLAIM** (exact over the algebraic closure of F_65537 for the named fibres; one prime, one
   point each). As evidence for (R4) they are weak: a slice of codimension >= 2 in the fixed-delta quotient misses
   a curve. The five-free result says: at this delta, V has no component of dimension >= 2 on which t and cd are
   algebraically independent. The lane states the limitation correctly.
7. **All rational points over F_13 and F_17, all delta** (l. 111-120, `rational_r4.py`). Reproduced exactly
   (592,240,896 -> 20,636 (k = 4) -> 132 -> 22 -> 12 at p = 13; 5,473,632,256 -> 65,886 -> 210 -> 26 -> 18 (k = 8, 9,
   10) at p = 17). The code enumerates exactly the stated domain (x^(p-1) = 1 on c, d; x^p = x on a, u, v, j; Horner
   in j), and the survivors are exactly the Killing equilibria. **ACCEPTED** as stated: V(F_p) = Killing(F_p) at these
   two constant points. Its weight as evidence: "What it answers" (3).
8. **Constant curvature at the control data** (l. 122-140, `curvature_exact.py`). Read line by line. With t
   constant, b - a = delta t is constant and everything is a function of r = (a+b)/2 and its jets; C3 = lam r''' + R
   with lam a nonzero constant times i(c - d). On c = d, C3 becomes a nonzero quadratic in r. On the open branch r'''
   and r'''' are eliminated, f_0 = w11| and f_{k+1} = Y f_k (units x, lam, cd removed). Res_y(f_0, f_1) and the
   pairwise y-resultants are coprime in Q(r)[x] (degree-preserving specialisation r = 2 mod 65537), so a nonzero
   polynomial in r vanishes along the solution, r is constant, and the solution is Killing. The section formulas
   (Q^(m) = t (d/ds + 2A)^m c, conj Q^(m) = t^-1 (d/ds - 2A)^m d) are right because C3 and w11 have rotation
   weight 0. Only C3 and w11 enter, not Xi_4, which makes the statement stronger. Rerun (1 s); my re-implementation
   (`review/curv_general.py`, own derivation code, mod 65537) gives the unit ideal on the open branch at the same
   point (`curv_control_point.txt`). **ACCEPTED** (exact, characteristic 0). Scope: one point (the seven constants
   (-4/5, -616/125, 3/10, -1/5, -11241/700, 2/5, 1/2), delta = K conj(g) - conj(K) g = -14i/5, |K| = 1), complex
   analytic solutions on the chart K conj(K) Q conj(Q) != 0. The modular companion `curvature_r4.py` (random
   constants, delta = 19325, t = 65233, unit): CLAIM, rerun.
9. **Referee extension of 8 (CLAIM, mod 65537; `review/curv_general.py`).** With t and e = 2 delta t free (all f_k
   turn out to be even in e; E = e^2 is used), at the lane's random constants and at the control constants:
   (i) the c = d sub-branch is Killing for **every** (t, delta): C3|_{c=d} = c2 r^2 + c1 r + c0 with c1 = c1(e^2), and
   at the only common zero of c1 and c2 the coefficient c0 is nonzero (`curv_cd_branch.txt`); (ii) on the open
   branch, f_0..f_4 generate the unit ideal on the random parameter lines t = 40961 and e^2 = 12345 (17-29 s each,
   `curv_slices.txt`). So the projection of the open-branch solution set to the (t, delta) plane contains no curve
   (for these two random lines): non-Killing constant-curvature solutions could exist at most at finitely many
   (|K|, W) pairs. The full five-variable test (t and e both free, f_0..f_5) exceeded 5 GB twice.
10. **The six-coordinate attempts** (l. 142-156). CLAIM (measurements; `stress` not rerun). Correction: the direct
    Singular t-slice was stopped by a 360 s wall-clock limit at 165 MB. That measures nothing about affordability;
    only the two F4 formulations ran into the 5 GB cutoff. My own measurements are in "Feasibility".

## Errors and overstatements

1. `result.md` l. 144 and l. 156 ("the required slice dimension", "the algebraic-closure test at the required
   dimension was unaffordable"): the six-free test fixes delta, which is conserved, so it cannot see non-Killing
   components over finitely many W values (dimension 2 at fixed constants, like the Killing family itself). The
   required test at fixed constants has seven free coordinates (W free). Correct statement: "the six-free fixed-W
   test, which would decide components dominating the W-line, did not finish within 5 GB in two F4 formulations".
   (l. 144 itself says "At a fixed delta, proving the whole quotient zero-dimensional would exclude a moving orbit
   there", which is correct.)
2. l. 150 and l. 156: the Singular row stopped at a 360 s wall-clock limit with 165 MB resident, so it does not show
   unaffordability.
3. l. 3 "2 <= dim V <= 6" is correct but should say that the upper bound uses only k <= 3 and does not bear on (R4).
4. l. 7 and l. 73: transcripts cited as evidence are not in git (`*.log` ignored).

No mathematical error found.

## Relation to the graph

(R4) [da2ce361] stays open. Through the dictionary (the brief is in M126's notation, which is the graph's): V, X,
Xi_4 are Proposition 7.1's [7f4c1a9f]; delta = W|_Gamma/(2i); t = |K|^-2 = kappa^-2.

Proposed new fact (for the next round's merge):

> **Constant-curvature solutions of levels <= 4 at M126's control data are Killing (X64)** [new]. At M126's rational
> helical Killing constants (h_F, h_FF, omega_F, omega_G, l_FF, l_FG, l_GG) = (-4/5, -616/125, 3/10, -1/5,
> -11241/700, 2/5, 1/2), with K conj(g) - conj(K) g = -14i/5 (W|_Gamma = 28/5) and |K| = 1 along the axis, every
> complex analytic solution of (L2), C3 = 0, w11 = 0 with K conj(K) Q conj(Q) != 0 is Killing (z(s) constant).
> Xi_4 is not used. Proved: exact characteristic-0 elimination (`swarm/X64/lane/curvature_exact.py`), read and rerun
> by the referee, re-implemented independently mod p (`swarm/X64/review/curv_general.py`). ACCEPTED. Scope: one
> point of (constants, W, |K|). Referee extension, CLAIM (mod 65537, at these constants and at one random constant
> point): with |K| and W free, the sub-branch c = d is Killing for every (|K|, W), and non-Killing constant-|K|
> solutions can exist at most at finitely many (|K|, W) (unit ideals on two random lines of the (|K|, W) plane).

Proposed notes for (R4) [da2ce361] (new evidence, all at W != 0 on the chart K conj(K) Q conj(Q) != 0):

> - X64 (computer algebra, stopped at its 1-h gate): X^k Xi_4 to k = 14 is cheap (1.7 M terms in phase-quotient
>   coordinates), checked against an independent series construction (referee). The first three conditions
>   X^k Xi_4 = 0, k = 1, 2, 3, are independent on the whole chart: pure codimension 3, for generic constants
>   (characteristic 0) and at one sampled constant point mod 65537 (accepted in outline). Hence
>   2 <= dim V <= 6 at fixed constants; the Killing family has dimension 2 there. No bearing on (R4) by itself.
> - Census (exact, X64): at one random constant point over F_13 and one over F_17, every F_p-rational point of V
>   on the chart (all W) is a Killing point. Weak evidence: it detects only non-Killing components defined and
>   geometrically irreducible over F_p, of moderate degree, at those constants.
> - Fixed-W slices (CLAIM, mod 65537, one point each): no non-Killing points in the 2-, 3-, 4- and two 5-free-coordinate
>   fibres tested; they exclude only components of dimension >= 2 at that W.
> - Missing for a decision at one constant point: the t = t0 slice with W free (seven free coordinates; expected
>   answer: the Killing points of the slice) and the constant-curvature branch at all (|K|, W). The six-free
>   fixed-W slice decides only components dominating the W-line. Cost (X64 referee's
>   measurements): the six-free fixed-W slice is killed at 5 GB at F4 degree 20 (estimate 0.1-1+ TB); the seven-free
>   slice is beyond 1 TB in this formulation.
> - The stellarator-symmetric form (X64 referee): every symmetric solution passes through a symmetry point in the
>   4-dimensional set Fix = {K = Kb, g = -gb, Q = -Qb, Q' = Qb', J = 0} (M126 Lemma 7.1), where the odd X^k Xi_4
>   vanish identically (checked to k = 9). So (R4) for symmetric solutions at one symmetric constant point, all W,
>   is the question whether Fix /\ {X^(2m) Xi_4 = 0} consists of symmetric Killing points: four unknowns, five
>   equations of degree 16-40 (`swarm/X64/review/sym_fix.py`). Not finished in 5 GB; a modest cluster job.
> - A decision at random constants gives at most generic (R4) (CLAIM): (N) off an unknown exceptional set of
>   constants. The stellarator-symmetric constants (omega_G = l_FG = 0), where Killing jets are degenerate (M126 T4),
>   need their own test for (N_sigma).

## Open questions

1. At generic constants, can V have a non-Killing component lying over finitely many W values (isolated non-Killing
   orbits at fixed constants)? Every fixed-W test misses it; the census at two small primes is the only X64 evidence
   against it, and it is weak there (a Galois orbit of such W values has an F_p-rational member only with
   probability between 1/m and about 0.63 per prime).
2. The constant-curvature branch at one constant point: are there non-Killing solutions at any of the finitely many
   (|K|, W) left open by verdict 9? A five-variable Groebner basis (r, x, y, |K|, W) with six equations of degree
   14-31; beyond 5 GB, a small cluster job.
3. Is there a structural reduction of the slice systems? The constant-curvature equations are even in e = 2 delta t
   (verdict 9) and the census counts are symmetric under delta -> -delta; the fixed-W slice systems might admit a
   similar parity, halving degrees.

## What it answers

1. **The brief's question** ("are levels <= 4 at W != 0 of finite type, does V have a component other than the
   Killing family?") is not answered. The lane stopped at the gate as instructed and says so plainly.
2. **The premise.** The brief asked what the project needs: (R4) is the global form of M126's reduction, and its
   answer would give (N) and (N_sigma) through Corollary 3.1 if V is only the Killing family. But the brief's step 2
   ("at several random parameter points ... is the dimension of V at fixed constants that of the Killing family?")
   needed a correction: a dimension match does not exclude a second 2-dimensional component (the lane noticed). The
   brief kept W free ("at fixed constants"); the lane's test design fixed it, which loses components over special W
   (the lane did not notice). Further, the brief did not consider the stellarator-symmetric reduction (Feasibility),
   which is the form of the question that is in reach. Even a complete decision at random constants
   gives only generic (R4), i.e. (N) off an unknown proper algebraic set of constants; the stellarator-symmetric set
   is a known candidate and must be tested separately for (N_sigma).
3. **How weak the census is.** The counts follow the random-condition model exactly: at p = 13 the non-Killing
   survivors after k conditions are 20,624, 120, 10, 0 for k = 4, 6, 7, 8 against 592,240,896/13^k = 20,736, 123,
   9.4, 0.7. So the census sees no structure beyond the Killing points. A non-Killing component Z of V at those
   constants would show up only through its F_p-points:
   - If Z is defined over F_p and geometrically irreducible of dimension d (d = 1 in the phase quotient for isolated
     orbits at one W, d = 2 for a family over the W-line), heuristically it has about p^d points (13-17 or
     170-290). Lang-Weil gives nothing rigorous at these p: the error term is of order deg(Z)^2 p^(d - 1/2), and the
     degrees here are in the tens to hundreds (for a curve of genus g, #Z(F_p) >= p + 1 - 2g sqrt(p) is empty for
     g >= 2 at p = 13).
   - If the non-Killing components come in Galois orbits of size m > 1 (as the Killing points do: 12 geometric points
     at fixed W, but 0 to 3 rational ones per W at p = 13, 17, and none at several W), a prime and a constant point
     give an F_p-rational member with the probability that a Frobenius element has a fixed point (Chebotarev):
     about 1 - 1/e for a full symmetric Galois group, as little as 1/m for a cyclic one. Isolated non-Killing orbits
     at special W are of this kind (the W values are roots of a polynomial over the constants).
   - Random constants in F_13^7 miss any special constant set (the symmetric set omega_G = l_FG = 0 has density
     1/169).
   So: fairly strong against a geometrically irreducible family over the W-line at generic constants; weak (roughly
   a coin flip per prime) against isolated orbits at special W; silent on special constants and on characteristic
   0 beyond these heuristics.
4. **What follows for the equilibrium problem.** Nothing new for (N) or (N_sigma). The constant-curvature theorem is a
   small piece of (R4): QS germs whose axis has constant curvature and the control constants and W are Killing.

## Tools and techniques

- The **phase-quotient coordinates** (t, a, c, d, u, v, j) with the exact section and the monomial-clearing
  recurrence make X^k Xi_4 cheap to k >= 14, and `r4_mod.Model` is a clean, checked generator of these inputs for
  any later attempt (any prime, any constants, raw or quotient).
- The **equilibrium-Jacobian trick** d(Y^k Xi) = dXi (dY)^k certifies that the Killing points are simple, isolated
  points of the first seven conditions at once: a positive control that costs seconds.
- The **resultant height certificate** (codimension from a gcd on one random line with degree preservation, then
  transfer to characteristic 0 by Gauss's lemma) is a cheap, rigorous way to bound dimensions from a few equations;
  it scales badly beyond three equations.
- The **constant-curvature reduction** (everything a function of r = (a+b)/2 and its jets, then elimination in
  (r, x, y)) is the right way to treat the branch a t-slice cannot see, and is cheap; with (t, W) free it is a
  five-variable problem.

## Feasibility

**What has to be computed to decide (R4) at one constant point** (mod p, twice):
(a) the t = t0 slice of V with W free: <N_1, ..., N_K, z c d (b - a) - 1> in (a, b, c, d, u, v, j, z), seven free
coordinates, K about 9-10. Expected answer: zero-dimensional and equal to the Killing points of the slice (simple,
verdict 3), which is also the positive control. (b) The constant-curvature branch at all (|K|, W) (verdict 9): about
six equations in (r, x, y, t, E). (a) and (b) together decide whether V has a non-Killing component at these constants
(with high probability over the random choices; CLAIM by the project's rules). The fixed-W version of (a) has six free
coordinates and decides only components that dominate the W-line.

**Measurements** (msolve 0.11 F4, grevlex, 7 threads, the lane's constants (seed 64), p = 65537, W fixed at
delta = 19325 unless stated, t0 = 50748; `review/feas_slice.py`, `feas_runs.txt`, progress logs
`work/modeA_*`/`modeB_*`):

| slice | free | equations (k) | input degrees | result | F4 degree reached | largest matrix | wall | RSS |
|---|---|---|---|---|---|---|---|---|
| t, c, d fixed | a, u, v, j | 1-6 | 5-10 | unit | 10 | 730 x 658 | 0.1 s | small |
| t, d fixed | a, c, u, v, j | 1-7 | 8-20 | unit | 18 | 114,642 x 125,643 (1.8%) | 314 s | 1.8 GB |
| t, a fixed | c, d, u, v, j | 1-7 | 11-29 | stopped at 800 s | 21 | 217,144 x 263,775 (1.7%) | 800 s | 5.1 GB |
| t fixed (lane's test) | a, c, d, u, v, j | 1-8 | 11-32 | killed at 5 GB | 20 | 276,562 x 473,268 (0.65%) | 364 s | 5 GB |
| t, a fixed, **W free** | b, c, d, u, v, j | 1-8 | 11-32 | killed at 5 GB | 19 | 167,839 x 423,178 (1.43%) | 276 s | 5 GB |

The lane's two tcd-formulations of the six-free test also stopped at degrees 16-17 at 5 GB. A positive control of the
construction at an F_p-rational Killing point (t, a, c, d) = (10197, 36002, 8606, 21029), delta = 19325, found with
`review/killing_tvalues.py`: with c and d also fixed at the Killing values (free a, u, v, j; k <= 6) msolve
returns the leading ideal <a, u, v, j, z>: exactly one simple point, the Killing point (`feas_runs.txt`, last
lines). The five-free version of the same control (d fixed only) did not finish in 850 s while competing with
another run for the cores.

**Extrapolation.** From four to five free coordinates the final F4 degree went from 10 to 18 (and to more than 21 for
the other five-free slice), and the largest matrix grew by about 10^4 in area. In the six-free fixed-W slice the
number of nonzeros grows by a factor 1.8-2.0 per degree (1.2e8, 2.4e8, 4.3e8, 8.5e8 at degrees 17-20, about 6 bytes
each). Its inputs reach degree 32; the five-free slice that finished ended just below its largest input degree. If
the six-free slice ends at degree 26-30, its largest matrix has 1e10-1e11 nonzeros: 0.1-1 TB and days on 64 cores;
beyond degree 30 it exceeds 1 TB. The W-free systems are about twice as dense at equal degree (row 5), and the
decisive slice (a) has one more free coordinate than the six-free one. On the 4 -> 5 -> 6 evidence that is another
jump in the final degree and one to two orders of magnitude in memory: **(a) is not feasible on a 1 TB node in this
formulation.** The semi-regular heuristic (`review/dreg.py`) gives degree 62-68 (six free) and 75-84 (seven free):
the actual systems are far better than generic, but by an unknown margin, so these numbers only warn. (b) is cheap
(it ran out of 5 GB after a few minutes; 32-64 GB and hours should do).

**Is it worth it?** Even if (a) and (b) were affordable, the payoff would be generic (R4) at CLAIM level: (N) for
constants off an unknown proper algebraic subset. That subset is not empty in spirit: at the stellarator-symmetric
constants (omega_G = l_FG = 0) the Killing jets are degenerate (M126 T4), and (N_sigma) lives exactly there. So a
generic decision gives neither (N) nor (N_sigma). **My recommendation: no cluster campaign for the general (R4) by
elimination in this formulation.**

**But the stellarator-symmetric form is much smaller, and decides (N_sigma) at one symmetric constant point with W
free.** Every stellarator-symmetric solution passes through a symmetry point, where (M126 Lemma 7.1, `r4_sym.py`)
K = Kb = k, g = i gamma, Q = i beta, Q' = Qb' = rho, J = 0 and omega_G = l_FG = 0: a 4-dimensional set Fix on which
W = 4 k gamma is free. Along a symmetric solution Xi_4 is even in s, so the odd X^k Xi_4 vanish identically on Fix
(checked exactly: k = 1, 3, 5, 7, 9) and the conditions are the even ones. So
V_sigma = Fix /\ {X^(2m) Xi_4 = 0} is the set of symmetry points of all symmetric level-<=4 solutions at these
constants, for every W, with **no slicing**: a non-Killing symmetric solution, rigid (special W) or not, shows up as
a point of V_sigma that is not Killing. The symmetric Killing points of Fix are finite (at fixed constants the Killing
curve meets b = -a in finitely many points). The system (`review/sym_fix.py`, random symmetric constants seed 7,
p = 65537): four unknowns (k, gamma, beta, rho), or (t, a, c, u) = (1/k^2, g/K, Kb Q/K, Q'/Q) with `--tac`, plus the
guard; five equations N_2, ..., N_10 with 195-3,530 terms and degrees 17-41 (16-40 with `--tac`). In (t, a, c, u)
every equation is invariant under (a, c, u) -> -(a, c, u). The symmetric Killing points exist at these
constants: Fix /\ {Killing conditions} is zero-dimensional of length 20 in (k, gamma, beta, rho)
(`sym_killing_points.txt`). **Workstation runs, undecided:** exact linear algebra, 13-15 min, killed at 5 GB at F4
degree 34-35 (matrices up to 502,226 x 513,207 at 0.37%); probabilistic linear algebra (`-l 44`), 15 and 18 min: F4
reaches degree 35, then falls back to degrees 20-25 with hundreds of new basis elements per step (the collapse
phase of a zero-dimensional computation), and is killed at 5 GB there (`work/feas_sym*.txt`). The matrices in that
phase are small (below 10^5 x 10^5); the memory goes into the basis and the pair set. So it should finish with
tens of GB.

**Job design (recommended, cluster).**
- **Job S (stellarator-symmetric (R4) at one constant point; the main recommendation).** Input:
  `review/sym_fix.py LANE --K 12 --seed <s> --p <p> --write in.ms` writes the msolve input (variables k, gamma,
  beta, rho, z; equations N_2, ..., N_12 on Fix and z k gamma beta - 1; `--tac` gives the same system in
  (t, a, c, u), not smaller). Run `msolve -f in -o out -g 2 -t 32` at two primes (65537, 65521) and two random
  symmetric constant points. Then, from the Groebner basis, check that the four symmetric
  Killing conditions (`--killing-eq`; K1 = h_F k^2 + gamma^2 - 4 k beta gamma, K2 = k m, Q Q'' = Q'^2, J' = 0) lie in
  the radical of the ideal (Rabinowitsch, or msolve's parametrisation of the solutions with the four conditions
  evaluated on it). Expected: zero-dimensional, all points symmetric Killing points (they may be double: M126 T4).
  Positive control built in: at these constants Fix /\ {Killing conditions} is nonempty (zero-dimensional, length 20
  in (k, gamma, beta, rho); `sym_killing_points.txt`), so the answer must contain these points. Use the exact linear
  algebra (`-l 2`) on the cluster; `-l 44` (probabilistic) only to save memory in trials. Resources: 1 node, 64-256 GB,
  32 threads, 24 h (estimate from the workstation runs: degree 35 reached in 13 min at 2.4 GB, then the fall-back to
  degrees 20-25 with many new low-degree elements, killed at 5 GB after 18 min; 64 GB is probably enough, 256 GB is a
  safe margin).
  Scope of a positive outcome: symmetric solutions with K, Q != 0 at a symmetry point and W != 0 (Proposition 7.1's
  chart); a symmetric closed axis has two symmetry points, and the case Q = 0 at both stays outside. Outcome:
  (N_sigma) at generic symmetric constants (CLAIM) if only Killing points appear; a non-Killing symmetric solution
  through level 4, with its symmetry point, otherwise.
- **Job C (constant-curvature branch, general constants).** `review/curv_general.py LANE --even --K 6 --run
  --threads 32` at the lane's constants and at a second prime: five variables, 64 GB, 24 h. Expected unit ideal.
  Useful only together with a decision of (a); low priority.
- **Not recommended:** the six-free fixed-W slice (decides only W-dominant components, 0.1-1+ TB) and the seven-free
  slice (a) (beyond 1 TB) in the present formulation.

## Important

- **No graph fact is shown wrong.** (R4) [da2ce361] stays open.
- **Scope correction for any further (R4) computation:** a decision at one constant point needs W free (the t-slice
  has seven free coordinates), not the lane's fixed-W six-coordinate test.
- **Rules:** the lane's evidence transcripts `lane/measurements/*.log` are not in git (`*.log` ignored); commit them as
  `.txt` with the lane.
- **Recommended next computation: Job S** (the stellarator-symmetric (R4) at one random symmetric constant point,
  W free; four unknowns; 64-256 GB, at most a day). It is the only form of (R4) in reach, and it bears directly on
  (N_sigma). No cluster campaign on the general (R4) by plain F4.

## Next steps

1. **Job S** (above): the stellarator-symmetric (R4) at random symmetric constants, W free, two primes. It is the one
   computation in reach that decides something the project needs: (N_sigma) at generic symmetric constants (CLAIM),
   or an explicit non-Killing symmetric germ through level 4. If it succeeds, the exceptional symmetric constants
   (a proper algebraic subset of a 5-dimensional space) are the remaining gap; M126's Theorem 7 covers the
   neighbourhood of symmetric helical Killing jets.
2. **No campaign on the general (R4) by plain F4.** If the project wants it, a lane should first look for a
   reduction: the sign symmetry (a, c, u) -> -(a, c, u) found on Fix and the evenness in e of the constant-curvature
   equations suggest a Z/2 symmetry of the whole quotient system (delta -> -delta with conjugation) that could be
   divided out; the elimination of j (degree 2 in N_1) by subresultants, as the lane proposed; or a triangular-set
   (differential elimination) engine on the curve formulation z''' = Phi(z, z', z'') with one constraint, which
   computes the same object without F4 matrices.
3. **Job C** (constant-curvature branch with |K| and W free) only together with item 2.
4. Weigh (R4) against X65's positivity route: even a full generic decision of (R4) leaves an exceptional set of
   constants, while (N) is a statement for all of them.
