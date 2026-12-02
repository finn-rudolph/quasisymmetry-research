Last updated 2026-12-02 14:59 by the referee of M132 (Claude Opus 5.5)

# M132 review: the stellarator-symmetric (R4) at all constants and all W (the finished parts)

Scope. M132 is paused (1 h 53 min of 4 h) for its cluster jobs. This review covers what is finished: the candidate
P* (Theorem A), the helical classification, the census at p = 13, 17 and the cluster results C29, C29t, R1 that had
arrived by 15:00. C37, C41, C53, C61 (both charts), R2-R4 are checked in an addendum when they arrive.

Read: `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`, `INBOX.md`, `cluster/README.md`, the lane scripts
(`helical_flint.py`, `helical_flint_general.py`, `helical_check_candidate.py`, `exact_check.py`, `certify_helical.py`,
`twist_test.py`, `census_slice.py`, `gen_rung.py`, `u1_weights.py`); M126 `lane/result.md` Sections 1, 4, 5 and the
code `nearaxis.py`, `level4.py`, `dalg.py` (read-only, imported once); `swarm/M128/REVIEW_JOBS.md`;
`rounds/R14/critic.md`; the graph facts da2ce361, 7f4c1a9f, 7f470209, 2f15dd88 (`swarm/sw facts show`).

All runs on cores 12-15 through `swarm/sw run M132` (at most 3 GB). Scripts and outputs in `review/`:

| script | what it does | output | time |
|---|---|---|---|
| `nearaxis_helical.py` | **independent derivation** of the level-<=4 conditions on the helical-axis family from the definitions (Bishop coordinates, chi, F, G, H, W), not from M126's or X64's code | `hel_sys.json`, `nearaxis_helical.txt` | 0.1 s |
| `check_candidate_indep.py` | P* in the referee's system, exact over Q(sqrt D)(gam), both conjugates | `check_candidate_indep.txt` | 1 s |
| `solve_helical_indep.py`, `certify_indep.py` | the referee's helical system at all constants: msolve (char 0, 65521), Singular certificate | `solve_helical_indep_{0,65521}.txt`, `certify_indep.txt`, `runs/hel_indep_0_basis.txt` | < 1 s |
| `layers_indep.py` | dimensions of the layers level 3 / + W_11 / + H_3 (Singular, char 0) | `layers_indep.txt` | 5 s |
| `nearaxis_helical_gen.py` | the same engine for LEVEL = 4 (regression: identical output) or 5 | `hel_sys_L5.json`, `nearaxis_helical_L5.txt`, `regression_gen4.txt` | 1 s |
| `check_L5.py` | **does P* extend to level 5?** exact Gaussian elimination over Q(sqrt D)(gam) | `check_L5.txt` | 21 s |
| `killing_control.py` | positive control of the level-3/4/5 engine at Killing data (3 seeds) | `killing_control.txt` | 10 s |
| `m126_engine_L5.py` | **second engine** for level 5: M126's own `dalg`/`nearaxis` extended by the quintupole, evaluated along P* | `m126_engine_L5.txt` | 13 s |
| reruns | `lane/exact_check.py 30`; `lane/helical_check_candidate.py`; `lane/certify_helical.py` on 4 bases | `rerun/` | 51 s, 3 s |
| R1 regeneration | `git archive 71b9f26`, `census_slice.py --prepare`, `gen_rung.py --d 1`, sha256 check | `r1_regen.txt` | 7 min |
| `census/run_c13.sh` | rerun of the p = 13 census (lane's `census_slice.py`), twisted and k = 1 charts, 4 slices each | `census/merge_p13.txt`, slice logs and JSON | 2-3 min per slice |

## Important (also in the final message)

1. **P* is genuine: (R4) [da2ce361] as posed is false (ACCEPTED, exact).** An independent derivation of the
   level-<=4 conditions, written from the definitions and sharing no code with M126, X64 or the lane, is satisfied
   exactly by P* over Q(sqrt D)(gam) in both conjugates. The real conjugate is an elliptic (h_F = -0.2805),
   stellarator-symmetric, non-Killing solution of levels <= 4 with W != 0 and Q != 0. Its value h_FFF = -1.38970288619894
   equals the lane's exact Xi_4(P*), so M126's "Xi_4 = h_FFF" is confirmed there.
2. **New (referee, exact, two engines): P* does not extend to level 5.** At level 5 (H - h(F, G) to order 4,
   W - w(F, G) to order 3) the five new constants enter linearly. At P* the system has rank 5 and augmented rank 6
   (exact over Q(sqrt D)(gam), all four points). M126's own engine, extended to level 5, gives relative
   least-squares residual 0.99 (level-4 residual 2e-13). So **no non-Killing helical-axis solution of levels <= 5
   exists (W != 0)**, and P* is not the 4-jet of any quasisymmetric vacuum germ, not even formally to the next
   order. P* refutes (R4) as posed, but it is a truncation artefact. It says nothing about actual QS fields at
   level >= 5 and nothing about (N) or (N_sigma).
   For X67 and every other lane: a statement that uses levels <= 4 alone must allow P*; a statement that uses level 5
   or an actual field need not. The user held the candidate back from other lanes until it was checked. It is now
   checked, with this caveat; whether it goes on is the user's decision.
3. **The lane's restatement needs a sibling.** result.md says the route "needs the restated (R4_sigma^hel), not level 5".
   That overstates. The level-5 version (R5) ("every solution of levels <= 5 is Killing") is at least as natural,
   because the only known non-Killing level-4 object dies there. Both are open and both are sufficient for (N_sigma).
   Proposed texts are under "Relation to the graph".
4. **No accepted fact is shown wrong.** The R1 cluster result checks (hash, code, read-out). Evidence files that the
   lane cites are not in git: the char-0 bases `lane/runs/*.ms.out`, which `.gitignore` excludes as `*.out`. Errors,
   item 3.

## Verdicts

**1. Theorem A (result.md "Proof that the candidate lies in V").** Statement: at P* (k = 1; gam^2, gam bet, rho,
h_F, h_FF, omega_F, l_FF, l_GG in Q(sqrt D) as in `lane/exact_point.json`; omega_G = l_FG = 0), X^j Xi_4 = 0 for
every j >= 1, and P* is not Killing; in the embedding sigma+ all data are real, h_F < 0, W = 4 gam != 0, Q != 0.
**ACCEPTED (exact).**
- *The proof read line by line.* The Lemma's level-2 part was rederived by hand. With K = E = e^{iws}, Kb = 1/E,
  u = g/K, K' = g - 2 Kb Q forces Q = E^2 (u - iw)/2. Then g' = h_F K - 2 gb Q gives u' = h_F - u ub + iw(ub - u),
  and the same for ub', so u - ub = 2iy is constant and x' = C - x^2 with C = h_F - y^2 + 2wy. So the ansatz is the
  general level-2 solution on a helical axis, not a restriction. The Q', Q'' and J' steps follow from the form of
  the field and the U(1) weights (`u1_weights.py`, rerun in `review/rerun/u1_weights.txt`: weights 2, -2, 0, 0,
  monomial by monomial).
  - Uniqueness of integral curves needs X analytic along the curve. Q != 0 holds along the real orbit:
    |Q| = |x + 2 i bet|/2 >= |bet| > 0.
  - Non-Killing does not need the KC conditions: x is not constant (C < 0, x(0) = 0), so the curve z(s) is not
    constant and the strain on the axis is not zero (M126 Thm 3(c)).
- *Reproduced:*
  - `exact_check.py 30` gives output identical to `lane/exact_check_N30.txt` (51 s).
  - `helical_check_candidate.py`: all 23 identities zero, rho = q1(0), j(0) = 0, both conjugates (3 s).
- *Independent derivation (the decisive check)*, `review/nearaxis_helical.py`:
  - *Code.* Own code from M126 Section 1 (S1)-(S2) and the coordinate formulas of Section 4.1, which I rederived by
    hand: the metric h^2 ds^2 + |dzeta|^2 with h = 1 - Re(Kb zeta); grad, Laplacian, det, and the bracket
    {f, k} = 2i(f_zb k_z - f_z k_zb). It builds chi = s + chi_2 + chi_3 + chi_4 and solves Laplace for P_n. It solves
    the sextupole and octupole from the zb-coefficients of W - w (coefficients -12i, -24i, as Lemma 4.2), and imposes
    H - h(F, G) = O(4), W - w(F, G) = O(3). h's Taylor coefficients come from div B = 0; I rederived M126's relations
    by hand.
  - *Representation.* Every coefficient is E^m times a polynomial in x, with d/ds = (C - x^2) d/dx + imw. Everything
    is polynomial and exact; no J, no Xi_4, no 9-dimensional field.
  - *Cross-checks.* P_3 equals Lemma 4.1's (A z^2 zb + Ab z zb^2)/8. The sextupole equals M126's displayed formula for
    c. The level-3 coefficients equal M126's displayed C_3 (and C_3/2). W_0 = 4y.
  - *Result.* At P* all 72 conditions (real and imaginary parts of every x-coefficient) vanish exactly over
    Q(sqrt D)(gam), in both conjugates, once h_FFF is solved from one of them (`check_candidate_indep.txt`).
  - *Third check.* M126's engine (`m126_engine_L5.py`, generic jets) gives level-4 residuals of at most 2.2e-13 along
    P* at six arclengths. Its level-4 polynomials have exactly M126's sizes: 126, 363, 331 monomials.
- *What is missing:* nothing for the statement at levels <= 4. Scope: P* is a solution of levels <= 4 only (see 2b).

**2. Helical classification at all constants (result.md item 7).** Statement: every non-Killing integral curve of X
(all seven constants, W != 0, Q != 0) with a helical axis (K Kb constant, K'/K constant) along which Xi_4 is constant
is the orbit of one of the four points (P*, its Galois conjugate, their sign images); omega_G = l_FG = 0 there.
**ACCEPTED (exact).**
- *Evidence.* The referee's system (above; all 10 constants including h_FFF, complex form ii^2 + 1 = 0, guard
  y != 0) gives msolve vdim 8 = 4 x 2 at 65521 and in char 0. The char-0 basis is certified by Singular
  (`check_basis`, both inclusions; `certify_indep.txt`) and coincides element by element with the lane's
  `helical_gen_cx_0` basis: lFG, omG, 14w - 51y, the same quadratic in l_GG, the same linear forms. Mine adds
  h_FFF, linear in l_GG. The lane's four certificates rerun: holds True for each.
- *Scope widened by the referee.* My derivation never divides by Q, so the classification also holds without the
  guard Q != 0: no solution has y = w (Q = 0 at x = 0), and none has C = 0.
- *What is missing:* nothing.

**2b. New: no non-Killing helical-axis solution of levels <= 5 (referee).** Statement: P* and its three companions do
not satisfy the level-5 conditions for any values of the five new constants (h_FFFF and the third derivatives
m_FFF, m_FFG, m_FGG, m_GGG of log w). With 2 this gives: every solution of levels <= 5 with a helical axis and W != 0
is Killing. **Exact (referee's computation, two engines; not yet checked by another agent).**
- *Engine 1:* `nearaxis_helical_gen.py`, LEVEL = 5.
  - Inputs: chi to degree 5 (quintupole coefficient -40i, as Lemma 4.2); h to order 4 from div B = 0 (sympy,
    generic; it reproduces the hand relations at order 3); log w to order 3.
  - `check_L5.py`: 120 equations, rank 5, augmented rank 6, exact over Q(sqrt D)(gam), at all four points.
  - Positive control (`killing_control.py`, three random Killing points, x constant): levels 3, 4, 5 have ranks 1, 2,
    3 and are consistent. That is M126's count of "n - 2 new real conditions at level n", and at level 4 M126's
    "rank 2 at Killing data" (Prop. 5.1).
- *Engine 2:* M126's `dalg`/`nearaxis`, imported unchanged, with the quintupole added to its jet list. Level 4 at P*:
  residual 2e-13. Level 5: 84 real equations, singular values 3.3 to 0.041, relative least-squares residual 0.993.
- *Shared between the engines:* the level definition and the order-4 Taylor coefficients of h. In engine 2 I wrote
  these by hand and compared them with engine 1's sympy derivation; one hand slip (h_FGGG) was caught that way and
  corrected.
- *Missing for ACCEPTED:* a check by another agent, for instance a level-5 export in X64's form, or M126's engine
  run by someone else.
- *Counting* (`layers_indep.txt`): in the helical family level 3 leaves a 3-parameter set of (w, y, h_F, h_FF,
  omega_F). Level 4 then imposes 6 conditions on these 3 parameters and its 3 new constants (h_FFF, l_FF, l_GG), so
  the system is square and the result has dimension 0. At P* the level-5 equations have augmented rank 6 in 5 new
  constants. This answers the brief's question why a rigid point satisfies 40 conditions in 8 unknowns: on the
  helical family the infinitely many X^j Xi_4 conditions collapse to a square polynomial system (the lane's
  observation). The excess at level 5 is why P* dies there.

**3. The layers (result.md "Exact mod p (helical_layers.py)").** L3b gives a 5-dimensional family, adding L4 gives 2,
adding XI gives the points. **ACCEPTED (exact):** the referee's layers level 3 / + W_11 / + H_3 have dimensions 5, 2, 0
in (w, y, h_F, h_FF, omega_F, l_FF, l_GG), by Singular in char 0, saturated by y. (The lane's L3b is level 3, L4 is
M126's w_11, XI is the e-equations.)

**4. The real solution (result.md item 8).** In the embedding sigma+: helix with curvature 1 and torsion
(51/14) gam = 0.0317; x = -sqrt(-C) tan(sqrt(-C) s), C = -0.28007, first pole at s = 2.968. **ACCEPTED** (closed form;
the numbers are consistent with exact_point.json). The pole is a pole of g/K and of Q; |K| = 1 throughout.

**5. Closure exclusions (helix; loop identity C = <x^2> >= 0).** **ACCEPTED.** On a helical axis, M126's level-2 loop
identity is the mean of the Riccati equation. Together with 2 and 2b this is now moot for P*.

**6. 13-adic lift, LLL recognition, orbit ideal (items 2, 3, 5).** **Accepted in outline.** They were the route to
the exact point, and the exact checks of 1 supersede them. Isolation of P* in V: the Jacobian has rank 8 mod 13 at the
lift (13-adic), and P* is exactly isolated in the helical family (2).

**7. Census.** p = 13 (both charts), p = 17 (both), p = 29 (both, cluster): the non-Killing F_p-points of V(30) are
exactly the helical ones (none at 17 and 29). **CLAIM per prime** (each condition exact mod p; the code is the lane's,
internally checked).
- *Referee rerun, p = 13, both charts, 4 slices each* (`review/census/`, merged in `merge_p13.txt`; 8 x 2-3 min).
  Both charts reproduce the lane and the brief exactly.
  - *Killing control:* 24,336 Killing grid points, all surviving N_2..N_12, in each chart.
  - *k = 1 chart:* 130 non-Killing points after N_12; first failing order 14: 116, 16: 10, 18: 2; 2 survivors,
    (4, 4, 9) and (9, 9, 9), constants (2, 2, 6, 1, 8), helical.
  - *Twisted chart:* 128 non-Killing points; 102 fail at order 14 and 24 at 16; 2 survivors, (1, 1, 5) and
    (12, 12, 5), constants (8, 0, 10, 4, 10), helical.
- *C29 (k = 1) and C29t* (`rounds/R14/cluster_out/M132_C29*`). Both restarted once from checkouts baa680d and 4ca4bbe.
  The census code differs from the first start (4175828) only by the twist option (`git diff`), so the mixed
  provenance of slices is harmless. Controls True; 850 and 758 non-Killing after N_12; 0 survivors.
- *The predictions for C37, C41, C53, C61* check against the reduction of P* (referee, `sympy.legendre_symbol`).
  D is a residue mod 13, 37, 41 and 53 and a non-residue mod 17, 29 and 61. gam^2 is a square in both conjugates
  mod 41. Mod 37, gam bet = 0. Mod 53 it is a square in one conjugate only.
- *Missing:* the remaining cluster primes (addendum).
- *The Chebotarev estimates* of result.md ("The critic's test") are heuristic and correctly labelled.

**8. The chart pitfall (result.md "Pitfall").** The k = 1 chart misses the F_p-rational orbits without an F_p-point at
k = 1; with the twisted chart both together see every F_p-rational point with gam bet != 0. **ACCEPTED** (argument):
- In the quotient chart (X, B, Z, rho) all weights are even, so every F_p-point with X != 0 dilates over F_p to X = 1.
- At X = 1, (bet^2, gam bet) in F_p^2 means bet is in F_p or in sqrt(nu) F_p, and then gam lies in the same coset.
- The twisted polynomials are exact (parity of gam^a bet^b, the sign group).

**9. Ladder rung 1 (R1).** Statement: over a random integer line of symmetric constants (seed 7, k = 1 chart), every
point of V(12) with gam bet != 0 is Killing; hence no non-Killing component of V has an image of codimension <= 1 in
constant space (with the usual deg/10^6 random-line caveat). **CLAIM (two primes).** Cluster check:
- *Input.* Regenerated from the generator at 71b9f26 in a clean `git archive`: all 8 sha256 match
  `SHA256SUMS_rung1.txt` (`r1_regen.txt`). The jobs checked the same file.
- *Code.* Both logs record checkout 71b9f268, with no restart.
- *Read-out.* `rab` gives [1] under `-g 1 -l 44` at 65537 (83 s, 3.7 GB) and 65521 (120 s, 3.4 GB). `kill` and `ctl`
  both give 15-element bases whose heads in the logs agree at each prime. The full answers stay on the cluster; the
  lane reads their equality.
- *Meaning.* The statement above. The helical points (codimension 5 in constant space) are invisible below rung 5, so
  the result is consistent with 2.

**10. Positive control at the helical constants (item 11).** **Accepted** (exact mod 65537): the pipeline sees the
helical pair when it lies on the plane.

**11. Scope (brief item 3).**
- W = 0 is a first integral and excluded from QS germs by definition (M126 Sec. 1): **ACCEPTED**.
- Q = 0 at both symmetry points: **not closed**, correctly stated.

## Errors and overstatements

1. `result.md`, "The critic's test", item "A non-Killing candidate": "so the (R4) route to (N_sigma) needs the
   restated (R4_sigma^hel), not level 5". Correct: the route can be restated as (R4_sigma^hel) at level 4 (plus "a
   helix does not close"), or as (R5_sigma) at level 5. P* does not extend to level 5 (verdict 2b). The second needs
   no statement about axes.
2. `result.md`, "What this says about the structure", "Heuristic, strong: the obstruction to closure at level 4 is
   the axis, not the field". Correct: at level 4 the field does not obstruct P*. At level 5 it does (2b), so P* is
   not the 4-jet of a QS vacuum germ.
3. `result.md` item 7 cites `runs/helical_0_sym.ms.out` (and the other char-0 bases) as certified evidence. Those
   files are git-ignored (`.gitignore`: `*.out`) and not in git. Commit them as `.txt` (each is small), or cite the
   referee's `review/runs/hel_indep_0_basis.txt`, which is the same basis plus h_FFF. Also `twist_test.py` has no
   saved output; its result is reproduced by the twisted census.
4. `result.md` "The main finding": "The route (R4) -> (N_sigma) survives with 'Killing' replaced by 'Killing or
   helical axis'". Correct: it can be restated that way; (R4^hel) is open, with the evidence listed.
5. `NOTES.md` item 7 still calls the helical classification "CLAIM (char-0 msolve is evidence)". Item 11 and result.md
   upgrade it. Harmless: the graph should use result.md's grade (now ACCEPTED, verdict 2).

## Relation to the graph

- **(R4) [da2ce361, open]: answered (negatively).** Proposed text:
  > (R4) as posed is false (M132, refereed). There is a real non-Killing integral curve of X with h_F < 0 along which
  > Xi_4 is constant: P*, over Q(sqrt D), D = 42749544067441 = 71 * 593 * 1015356247, stellarator-symmetric, W != 0,
  > Q != 0, h_F = -0.2805, helical axis (curvature 1, torsion (51/14) gam = 0.0317 in the chart k = 1), with
  > Re(g/K) = -sqrt(-C) tan(sqrt(-C) s), C = -0.2801. [exact | ACCEPTED] (M132 result.md Thm A; M132 REVIEW verdict
  > 1: independent derivation of the level-<=4 conditions, exact over Q(sqrt D)(gam).) It does not extend to level 5
  > [exact | referee's computation, two engines] (REVIEW verdict 2b). The sufficient condition for (N) through
  > (R4) is therefore unavailable; open replacements: (R4^hel) and (R5) below.
- **New fact (proposed): "A real elliptic non-Killing stellarator-symmetric solution of levels <= 4 that dies at
  level 5 (M132)"**: the text of the first bullet, with files `swarm/M132/result.md`, `swarm/M132/REVIEW.md`,
  `swarm/M132/lane/exact_point.json`, `swarm/M132/review/{nearaxis_helical.py,check_candidate_indep.txt,
  check_L5.txt,m126_engine_L5.txt}`. Grade: levels <= 4 ACCEPTED (exact); level 5 exact, referee's computation.
- **New fact (proposed): "Helical-axis solutions of levels <= 4 and <= 5 (M132)"**: every non-Killing solution of
  levels <= 4 with a helical axis and W != 0 is one of four points (P*, its Galois conjugate, sign images), with
  omega_G = l_FG = 0; there is no condition on Q. None of them satisfies level 5. [exact | ACCEPTED for levels <= 4
  (lane and referee, two derivations, Singular-certified); level 5: referee's computation, two engines].
- **Level-4 helical layers**: 5, 2, 0 dimensions (exact; verdict 3). A note under the previous fact.
- **7f4c1a9f (Prop. 7.1)**: no change. A note: at P* the independently derived h_FFF equals Xi_4 exactly (verdict 1).
- **(N_sigma) [7f470209], (N) [2f15dd88]**: no change of status. Under "Sufficient conditions": replace the pointer
  to (R4) by "(R4) is false (P*); open replacements (R4^hel), (R5)".
- **Evidence under (R4)/(R4^hel) (CLAIM):**
  - census, p = 13, 17, 29, both charts: the only non-Killing F_p-points of V(30) are helical;
  - R1: no non-Killing component of V over constants of codimension <= 1 (k = 1 chart), two primes.
- **Pitfall** (k = 1 census chart; the user's decision for COMMON.md): sound (verdict 8).

## Open questions

1. **(R5_sigma), (R5)** (proposed, open). Is every solution of levels <= 5 (W != 0, Q != 0 at a symmetry point;
   resp. everywhere) Killing?
   - It is sufficient for (N_sigma), resp. (N), as (R4) was.
   - It is **weaker than (R4^hel)**: a level-5 solution is a level-4 solution with five more constants, so
     (R4^hel) together with verdict 2b implies (R5).
   - So all level-4 evidence for (R4^hel) (census, ladder) is evidence for (R5).
   - In particular, at p = 13, 17, 29 in both charts the census's only non-Killing survivors are reductions of the
     helical points, and these fail level 5 in characteristic 0.
   - At fixed level-4 data the level-5 constants enter linearly. A direct attack therefore needs only the level-5
     consistency conditions: eliminants of a linear system, computed along the orbit.
2. **(R4^hel), (R4_sigma^hel)** (the lane's). Is every solution of levels <= 4 Killing or one of the four helical
   points?
3. Are there non-helical non-Killing points of V (level 4)? The census sees only orbits defined over fields with a
   degree-1 prime at the tested primes. If such points exist, do they extend to level 5?
4. The stratum Q = 0 at both symmetry points (brief item 3; not closed).
5. Is the count on the helical family (square at level 4, one excess condition at level 5) an instance of a general
   count for one-parameter ansätze (|K| constant with tau not constant; u on a conic)? If so, sporadic level-4
   solutions are expected and level 5 is the first useful truncation.

## What it answers

- **The brief's question** was (R4_sigma) at all constants over C. **Answered: false**, over R and C, at special
  constants: the four helical points. This is the exceptional set Job S could not see, and the critic's warning was
  right. The top rung was not reached; rung 1 is done (CLAIM).
- **The premise.** (R4) was always a local germ statement, stronger than (N) needs. P* shows that the level-4
  truncation has spurious solutions. Verdict 2b shows that the first spurious one found does not survive one more
  order.
- **For the equilibrium problem:** nothing changes in the status of (N) or (N_sigma).
  - The (R4) route is dead as posed.
  - The level-4 programme (census, ladder) can now only test (R4^hel), a statement with an explicit exception list
    (and through it (R5); open question 1).
  - A census can never prove such a statement; it can only find more exceptions.
  - M126's near-circle theorems (Thms 9-13) are unaffected: they use closure.
- **The critic's test:** the informative outcome occurred, and the counterexample lives at explicit isolated
  constants. P* and its companions fail at level 5; their axis is a helix and their data blow up. The counterexample
  to (R4) is therefore excluded by three independent mechanisms.

## Tools and techniques

1. **Direct near-axis engine on explicit families** (`review/nearaxis_helical_gen.py`).
   - Computes the level-n conditions from the potential itself, exactly, on any family whose data are E^m times
     polynomials (or rationals) in one function x with x' polynomial.
   - Level 5 runs in 1 s. It needs no 9-dimensional field.
   - Reusable: test any candidate germ at level 5 or 6, or classify other one-parameter ansätze (open question 5).
     Pass the representation of the family, not a point.
2. **M126's engine at level 5** (`review/m126_engine_L5.py`). It is M126's generic differential ring with the
   quintupole added.
   - Builds the level-5 residuals generically in 12 s: W_12 has 990 terms, H_04 2,417.
   - So a level-5 analogue of X64's export (and of the census N_j) is computationally cheap. That is the input
     (R5_sigma) needs.
3. **The helical reduction** (the lane): an invariance plus a Riccati equation turn infinitely many X^j Xi_4
   conditions into a finite square system. The orbit-ideal probe (`lane/orbit_ideal.py`) finds such structure from
   one census survivor in minutes.
4. **Twisted census charts and per-prime visibility** (the lane): sound and cheap. Use for any census in a chart
   normalised by a group action.

## Next steps

1. **Cluster results** (C37, C41, C53, C61, both charts; R2): addendum here. Expected (verified against the
   reduction of P*):
   - C41: 4 helical survivors, C41t: 0;
   - C53, C53t: 2 helical survivors each;
   - C37, C61: 0 (also twisted).
   - Any other survivor: test it at level 5 with the referee's engine (minutes) before anything else.
2. **R2-R4** keep their value as measurements towards the top rung, and through open question 1 they bear on (R5)
   as well. The top rung with the helical guard decides (R4_sigma^hel) mod p off f(omega_F) = 0. The slice
   f(omega_F) = 0 still needs the README's second run: verdict 2b removes the four helical points there, not other
   points. Whether 760 GB for R4 is worth it is the orchestrator's call.
3. **Lane proposal: (R5_sigma) directly** (2-4 h, repository). At fixed level-4 data the level-5 constants are
   linear, so the level-5 conditions reduce to consistency conditions on the level-4 variables, computed along the
   orbit. M126's engine at level 5 (`review/m126_engine_L5.py`) builds them; X64's export path is the model.
   - Add these conditions to the ladder inputs: they cut V, perhaps enough to make the top rung feasible without the
     helical guard.
   - This targets the weakest statement that suffices for (N_sigma) and that no known object violates.
4. **A check of verdict 2b by another agent** (30 min): rerun `review/check_L5.py` and `review/m126_engine_L5.py`;
   better, derive the level-5 conditions once more in X64's export form.
5. M132's own remaining time (2 h 07 min): fold in the cluster results; correct items 1-4 of "Errors"; commit the
   char-0 bases as `.txt`.
