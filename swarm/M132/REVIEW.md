Last updated 2026-12-05 09:45 by the referee of M132's twisted censuses (Claude Opus 5.5): addendum 4 on C53t and C61t; before that 2026-12-03 08:55 by the third referee (addendum on the cluster results and the final result.md); before that 2026-12-02 15:25 by the second referee (addendum on verdict 2b) and 14:59 by the referee of M132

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

## Addendum 2026-12-02 15:25: second referee, verdict 2b (P* at level 5) (Claude Opus 5.5, cores 12-15)

Scope: verdict 2b only (Important item 2). I checked it without the first referee's code: I did not read or run
`nearaxis_helical*.py`, `check_L5.py`, `m126_engine_L5.py` or `killing_control.py`. After my results were in, I
compared numbers with their outputs (`check_L5.txt`, `killing_control.txt`) and read their exported family system
`review/hel_sys_L5.json` as data. Scripts and outputs: `review/second/`. Every run took under 1 s on cores 12-15
(`SW_CORES=12-15 swarm/sw run M132 swarm/M132/review/second/<script>`), except the geometry test (15 s).

**Verdict 2b: ACCEPTED (exact).** At all four points (P*, its Galois conjugate, their sign images), the level-5
conditions are inconsistent for every value of the five new constants. So P* is not the level-4 truncation of any QS
vacuum germ, not even formally to the next order.

*Input I took from others.*
- The constants of P*: `lane/exact_point.json`.
- The form of its orbit (Theorem A, verdict 1): a helix with curvature 1 and torsion w = gam - 2 bet. In the Frenet
  frame its quadrupole is Q~ = (x + i(y - w))/2, with y = gam, x' = C - x^2 and C = h_F - y^2 + 2wy.
  - I rederived the level-2 part by hand. Put |K| = 1, K'/K = iw, u = g/K. Then (L2) gives Q = K^2(u - iw)/2 and
    u' = h_F - u ub + iw(ub - u). So Im u is constant and x' = C - x^2: this family is the general level-2 solution
    on a helical axis.
- The definition of level n (M126 Sec. 4.1).

Everything else is derived anew.

*Engine* (`frenet_engine.py`). Its formalism differs from M126's, X64's, the lane's and the first referee's:
- **Coordinates.** It uses real Frenet tube coordinates of the helix, where the metric does not depend on s.
  - Its grad, Laplacian and det were tested against the metric of an explicit helix, pulled back by sympy
    (`tube_geometry_check.txt`; all pass).
- **The potential.** chi = s + chi_2 + ... + chi_5 comes from Laplace's equation. The harmonic part of each chi_n comes
  from the top harmonic of [W - w(F,G)]_{n-2}.
- **The fields.** F, G, H and W come straight from their definitions.
- **The Taylor coefficients of h.** They come from div B = 0, solved as a power series (`divfree_relations.txt`). They
  agree with M126 Sec. 5 at orders <= 3.
- **Exact arithmetic over Q(t).** t = gam is a root of m(t) = 378254065877 t^4 + 7952080297 t^2 - 605052. This m is
  irreducible, and its four roots are the four points. sqrt D = (756508131754 t^2 + 7952080297)/1225.
- **No silent truncation.** Every series carries its exact range of validity, so no truncated component can enter the
  conditions. Adding an arbitrary chi_6 leaves the level-5 components unchanged.

*Results at P** (`check_L5_frenet.py`; `check_L5_frenet.txt`):
- *Data.* 14w = 51y and rho = Q'(0) hold exactly, and W_0 = 4 gam.
- *Lemma 4.2 reproduced.* The coefficients of c_3, c_4, c_5 are -12i, -24i, -40i in M126's normalisation.
- *Levels 2 and 3* hold identically in x.
- *Level 4* holds with h_FFF = -1.38970288619894 (sigma+) and 0.670408717147 (sigma-). These are the lane's Xi_4(P*)
  and the first referee's values.
- *Level 5.* There are 58 coefficient equations: 24 from [W - w]_3 and 34 from [H - h]_4. The unknowns are h_FFFF,
  m_FFF, m_FFG, m_FGG, m_GGG. The system has rank 5 and augmented rank 6, exactly. The first referee found the same
  (120 equations in their representation).
  - Numerically, the relative least-squares residual is 0.99996 in the real embeddings and 0.99999 in the complex ones.
- *Sharper: the W-equation alone is inconsistent.* Its 24 equations in the four m's have rank 4 and augmented rank 5.
  - It contains no Taylor coefficient of h. So the failure needs neither the H-equation nor div B = 0 at order 4.
  - With the five order-4 coefficients of h left free (9 unknowns), the full system has rank 9 and augmented rank 10
    (`check_L5_frenet_free4.txt`).
- *One coefficient is a certificate.* The m's enter [W - w]_3 only up to x-degree 3, but the equation has x-degree 7.
  Ten of its coefficients contain no unknown and are nonzero. The coefficient of x^7 y1^2 y2 is the rational number
  5760.

*Controls* (`controls.py`; `controls.txt`):
- *Vacuum identity B(W) = det(grad F, grad H, B)* (M126 Prop. 2.2), at random harmonic data, 3 seeds.
  - It holds in degrees 0-3, which are the degrees level 5 uses, so it tests the Laplace step and F, G, H and W
    together.
  - It fails when a non-harmonic term is added to chi_4.
- *Killing data*, 3 random rational points. Levels 3, 4 and 5 are consistent, with ranks 1, 2 and 3. That is M126's
  count of n - 2 new conditions at level n, and the first referee's numbers.
- *Negative controls.* Each datum of P* in turn was moved by 1/1000:
  - moving C breaks level 2;
  - moving h_FF or omega_F breaks level 3;
  - moving l_FF or l_GG breaks level 4;
  - the unmoved point passes all of them.

**New: no non-Killing germ with a helical axis satisfies level 5, at any constants.** Exact, from two engines; a
referee's own result, which nobody else has read yet.
- *Setup* (`helical_family_W3.py`, outputs `helical_family_W3.txt` and `helical_family_W3_sym.txt`). w, y, C and all
  constants are symbolic, with h_F = C + y^2 - 2wy.
- *Why x-coefficients.* On a non-Killing member x is not constant, so every x-coefficient of every condition must
  vanish.
- *The top x-coefficients* (Frenet basis, curvature 1):

  | level | condition | top x-coefficient | where the new constants enter |
  |---|---|---|---|
  | 3 | [H - h]_2 | x^2: -2(7C + omega_F + 2w^2 - 10wy + 3y^2 - 2) | up to x^2 |
  | 4 | [W - w]_2 | x^4: -8(51y - 14w); x^3: -48 omega_G y | up to x^2 |
  | 5 | [W - w]_3 | x^7: 5760 (y1^2 y2 + y2^3) | up to x^3 |
  | 5 | [H - h]_4 | x^8: 480, -8640, -7200 | up to x^4 |

- *Levels 3 and 4 reproduce the lane's layers from scratch.*
  - The level-3 entry is the lane's L3b relation omega_F = 2 - 7h_F - 2w^2 - 4wy + 4y^2.
  - The level-4 entries force 14w = 51y and omega_G = 0, the lane's classification relations.
- *Statement.* Consider a germ with a helical axis and W != 0 that satisfies W - w(F, G) = O(|zeta|^4); every solution
  of levels <= 5 does. Then it is Killing, at every value of the constants (omega_G and l_FG included), over C.
  - *Proof.* Use the general level-2 family above. Non-Killing means x is not constant. The x^7 coefficient is
    5760 != 0.
  - It uses neither levels 3-4, nor the helical classification (verdict 2), nor the symmetric class.
- *The second engine.* The first referee's `review/hel_sys_L5.json` is their own derivation (Bishop frame, complex form).
  It has the same leading coefficients:
  - W_12: x^7 coefficient 2880 i (the same number in their normalisation);
  - W_11: -8(51y - 14w);
  - H_02: the same omega_F relation;
  - H_04 and the other degree-4 H coefficients: pure numbers at x^8.
- *Meaning.* x -> infinity is the pole of the Riccati solution, and each top coefficient is the leading Laurent
  coefficient there. At level 4 that coefficient depends on the parameters, so a sporadic helical solution can exist
  (14w = 51y). At level 5 it is a number, so none can.
  - This answers open question 5 for the helical ansatz: the parameter count is not the mechanism; the leading balance
    at the pole is.

*Corrections to the review above.*
- Verdict 2b, "Missing for ACCEPTED": this addendum supplies it. Grade: ACCEPTED.
- Verdict 2b, "Counting": "The excess at level 5 is why P* dies there". More precisely: P* dies at the leading pole
  order of the W-equation. On the whole helical family, no constant can balance that order.
- Relation to the graph, first bullet and the fact "Helical-axis solutions of levels <= 4 and <= 5":
  - "[exact | referee's computation, two engines]" becomes ACCEPTED (exact; three engines, two of them independent of
    each other's code).
  - "None of them satisfies level 5" can be replaced by the family statement above, graded "exact, two engines". It
    does not need the four points.
- Open question 1. With the family statement, a solution of levels <= 5 is Killing if and only if its axis is helical:
  a Killing germ has a helical axis by M126 Cor. 3.1, including its non-elliptic remark.
  - So (R5) is equivalent to "every solution of levels <= 5 has a helical axis".
  - The helical exception list of (R4^hel) plays no role at level 5.

*Tools.*
- `frenet_engine.py`: a level-n engine for any helical axis with data polynomial in one function x, where x' is a
  polynomial in x. It works exactly over Q or a number field, keeps track of the precision of every series, and does
  levels <= 5 in under 1 s.
  - It does not handle non-helical axes, because it relies on the metric not depending on s.
- The leading-order test of an ansatz: compute the top x-coefficients of each level with every constant symbolic. A
  nonzero constant top coefficient excludes the ansatz at all constants at once.
  - It is cheap enough for the other one-parameter ansätze of open question 5, and for any new survivor family.

*Important.*
1. Verdict 2b is ACCEPTED.
2. New (exact, two engines): no non-Killing germ with a helical axis and W != 0 satisfies the level-5 W-equation, at
   any constants and over C. The level-4 helical points are therefore a level-4 phenomenon of the whole family, not an
   accident of P*.
3. No accepted fact changes.

*Next steps.*
- Apply the leading-order test to the other one-parameter ansätze: |K| constant with non-constant torsion, and u on a
  conic.
- Add the level-5 W-equation as a filter after the census (any new survivor); it removes the helical ones.
- The first referee's (R5_sigma) lane proposal stands. The level-5 W-equation alone may be the cheapest useful input
  for it.

## Addendum 2026-12-03 08:55: third referee, the cluster results and the final result.md (Claude Opus 5.5, cores 4-7)

Scope: the censuses C29t, C37, C37t, C41, C41t, C53, C61, the ladder rungs R1 and R2, and `result.md` as of 131c34a
(3 Dec 08:06). Not covered: the reruns of C53t and C61t (still on the cluster; a later addendum). Read: `result.md`,
`NOTES.md`, `INBOX.md`, `cluster/README.md`, `census.sh`, `rung2.sh`, `census_slice.py` (and its diffs between the
checkouts that ran), `census_merge.py`, `census_match.py`, `gen_rung.py`, the twelve cluster logs, the JOBS rows.
All runs through `swarm/sw run M132` on cores 4-7, under 3 GB. Scripts and outputs in `review/addendum3/`:

| script | what it checks | output | time |
|---|---|---|---|
| `survivors_indep.py` | reads every committed census log; predicts the census points of P* per prime and chart from the **first referee's** char-0 basis (`review/runs/hel_indep_0_basis.txt`), not from the lane's `exact_point.json` or `coords_mod`; compares exactly; recomputes the table | `survivors_indep.txt` | 3 s |
| `r2_regen.py` | the six R2 inputs regenerated in a clean `git archive 85c0d57`; sha256 against `cluster/SHA256SUMS_rung2.txt` | `r2_regen.txt` | 2 x 20 min, 1.6 GB |
| `rung_inputs_vs_r4mod.py` | the seven equations of each R2 `rab` input against X64's quotient model `r4_mod` (another prolongation code, other coordinates) at 48 random points of the plane per prime | `rung_inputs_vs_r4mod.txt` | 25 s per prime |
| `fast_p17.py` | the `--fast` phase 1 (used by C53, C61, C53t, C61t; smoke-tested by the lane at p = 13 only) at p = 17, both charts, against the committed brute-force p = 17 censuses | `fast_p17.txt` | 2 + 5 min |
| `guard_polys.py` | the omega_F guard of the top rung and the quartic of gam, as resultants of the first referee's basis | `guard_polys.txt` | 1 s |

### The cluster checks (input, code, read-out)

**Census jobs.**
- *Input.* No input file: each job builds N_2..N_12 mod p from X64's `r4_exact.json` (`census_slice.py --prepare`,
  one cache per output directory). The term counts in the logs agree between the two charts at each prime (p = 41:
  502, 1,881, 5,703, 14,969, 35,445, 76,925 in C41 and C41t; p = 61: 510, 1,893, ... in C61 and C61t).
- *Code.* The logs show the checkout of each job's last start only: 4175828, baa680d, 4ca4bbe and 85c0d57. Restarts
  keep the finished slices, so one merge can mix slices from several checkouts. Between these checkouts the census
  code has three versions: dc5317e, a643e39 (adds `--twist`) and f637b4e (adds `--fast`). I read both diffs.
  - They only add the twist and fast branches; `build()` and the default path are unchanged.
  - The twisted jobs were submitted from baa680d, where `--twist` is committed (JOBS row 12-02 13:24), so every start
    of a twisted job ran twisted code.
  - The mixed provenance is therefore harmless.
  - One gap: `census_merge.py` takes the twist flag from the last slice file and does not check that all slices of
    a directory agree. An assert would close it.
- *Read-out* (`survivors_indep.py`). Only complete merges are read (64 of 64, 128 of 128). The partial merges in
  C41_31360499, C41t_31361199 and C61_31364222 were written by the half that finished first, and are skipped.
  In each complete run:
  - the control is True with exactly (p-1)^2 p^2 Killing grid points;
  - the first-failure histogram sums to the N_12 count;
  - the table of `result.md` item 9 and `census_table.txt` reproduce, entry by entry, including the totals: 316 random
    passes of N_14 (model 362.4) and 6 of N_16 (model 10.4).
- *The fast phase 1* (N_2 solved for l_GG).
  - The code handles all root cases: two roots, a double root counted once, the linear case, and N_2 identically zero
    in l_GG (all p values).
  - In fast mode the Killing control counts only the Killing points among the roots of N_2. It found the full
    (p-1)^2 p^2 at p = 53 and 61, so no Killing point is lost.
  - Rerun at p = 17 (`fast_p17.txt`, one slice per chart). Both charts are identical to the brute-force censuses
    stage by stage:
    - k = 1: 363,537,724 / 21,450,748 / 1,331,846 after N_2 / N_4 / N_6; then 147,764 / 78,430 / 74,242;
    - twisted: 1,331,944 / 148,590 / 78,312 / 74,240;
    - the same failure histograms ({14: 246, 16: 12} and {14: 246, 16: 10}).
  - Observation: on the same machine the twisted chart took 302 s against 116 s, not in phase 1 (78 s and 84 s).
    This fits the twisted cluster jobs being 2-4 times slower; the cause was not diagnosed.

**R2.**
- *Input.* Regenerated by `rung2.sh`'s commands in a clean `git archive 85c0d57`, the 65537 job's checkout. 4ca4bbe,
  the 65521 job's checkout, differs from it only in the `--fast` branch of `census_slice.py`; `qslib/` is unchanged.
  - All six sha256 equal `cluster/SHA256SUMS_rung2.txt`, which each job also checked (`sha256sum -c`: OK).
  - Term counts and degrees equal the logs (N_14: 159,902 terms before restriction to the plane, 43,673 on it,
    degree 36).
- *The equations, by a second code.* At 6 x 8 random points of the plane per prime, each of the seven `rab`
  equations equals c_j bet^(j+2) X^j Xi_4, with X^j Xi_4 evaluated by X64's `r4_mod` in quotient coordinates: the same
  zero pattern and the same ratio. This also checks `gen_rung.py`'s restriction to the plane, its content removal
  and the msolve formatting.
  - Guard row: gam bet zg0^4 - 1. Target row: T zt^4 - 1, with T of 37 terms.
- *Code.* 65521 ran at 4ca4bbe (no restart), 65537 at 85c0d57 (restart 2). Each start regenerated and rechecked its
  inputs.
- *Read-out.*
  - `rab`: "Grobner basis has a single element / No solution", [1] under `-g 1 -l 44`, rc 0, not timed out, at both
    primes.
  - `kill` and `ctl`: BASIS with 27 elements each, and the printed heads agree at each prime. The full answers stay
    on the cluster, so "controls equal" rests on the count and the head (Errors, item 1).
  - Since `rab` is [1], T vanishes at every Killing point of the plane: these points lie in V(14) and have
    gam bet != 0. T is not identically zero (verdict 10's run at the helical constants is not unit).

**R1** was checked by the first referee (verdict 9). The logs (checkout 71b9f26, inputs OK, [1] at both primes) agree.

### Verdicts

**12. The censuses C29t, C37, C37t, C41, C41t, C53, C61** (`result.md` items 4 and 9).
- *Statement.* For p = 29, 37, 41 in both charts and p = 53, 61 in the k = 1 chart: the non-Killing F_p-points of
  V(30) with gam bet != 0 are exactly the reductions of P*.
  - There are 4 at p = 41 (k = 1 chart), 2 at p = 53 (k = 1 chart), and none at 29, 37 and 61.
  - At 37, P* reduces to bet = 0, outside the domain.
  - In the k = 1 chart alone, only the F_p-orbits with a point at k = 1 are seen: about half (verdict 8).
- *Grade:* **CLAIM per prime**, as before. Each condition is exact mod p. The code is the brief writer's and the
  lane's; referees have rerun p = 13 (first referee) and p = 17 in fast mode (here).
- *Evidence that is independent of the lane.*
  - The survivors match, coordinate for coordinate, the reductions of P* computed from the first referee's own
    derivation.
  - Every prediction is met, including those written in `cluster/README.md` before the runs: 4 and 0 at 41, 2 at 53
    (k = 1), none at 29, 37 and 61.
  - For C53t my prediction is the lane's: exactly (g, b, rho) = (9, 43, 1) and (44, 10, 1) at
    c = (33, 35, 2, 43, 4). For C61t: none.
- *Missing for more:* a census by an independent engine. The checks above test the read-out and the fast path, not
  the shared prolongation.

**13. Ladder rung 2** (`result.md` items 5 and 10).
- *Statement.* Over the random integer 2-plane of seed 7 (k = 1 chart), every point of V(14) with gam bet != 0 is
  Killing, up to non-Killing points where the one random target T vanishes. Hence no non-Killing component of V(14),
  and so of V, has an image of codimension <= 2 in the symmetric constant space (generic-plane caveat, about deg/10^6).
- *Grade:* **CLAIM (two primes).** Input hash, code and read-out check, and the equations agree with a second
  prolongation code.
- *Precision.* The result holds for V(14), that is for N_2..N_14 only. This is stronger than the statement for V.

**14. The cost extrapolation** (item 10): rung 3 at about 800-2,500 h and about 20 TB. The arithmetic is right
(18,567/120 = 155, 27,674/84 = 330, 270 GB x 78). It is **heuristic**, from two points and at K = 2d + 10, and
correctly labelled. As a reason to stop the plain-F4 ladder it is sound.

**15. The final `result.md`.** The census table, the survivor list, the predictions, the rung timings and memories,
the guard polynomial and the gam quartic all check (`guard_polys.txt`: each resultant from the first referee's
basis is a constant times the polynomial of `result.md`; both are irreducible; the discriminant of the guard is
D times a square). The corrections asked by the first review ("Errors" 1-5) are made. Every file that `result.md`
cites as evidence is in git.

### Errors and overstatements (`result.md` at 131c34a; all minor)

1. Items 5 and 10, "controls equal" / "`kill` and `ctl` both BASIS with 27 elements": the logs show equal element
   counts and equal leading elements, not a full comparison. Correct: "kill and ctl: 27 elements each, with the same
   leading elements in the logs".
2. Item 4 and the graph proposal: at p = 53 and 61, "the non-Killing F_p-points of V(30) ... are exactly the
   reductions of P*" holds in the k = 1 chart only. The parenthesis says so; the graph text must keep it ("2 at
   p = 53" becomes 4 if C53t confirms).
3. Item 10, the meaning of the rung: add "and up to non-Killing points where the one random target T vanishes" (the
   Job S design). The result also holds for V(14), not only for V.

### Relation to the graph

- **(R4^hel) [85a384b9], census bullet.** Extend it to the new primes. Proposed text:
  > p = 13, 17, 29, 37, 41 (both charts) and p = 53, 61 (k = 1 chart): the non-Killing F_p-points of V(30) with
  > gam bet != 0 are exactly the reductions of P* (2 + 2 at 13, 4 at 41 (k = 1), 2 at 53 (k = 1), none at 17, 29,
  > 37, 61; at 37 P* reduces to bet = 0). CLAIM per prime.
  - Every survivor equals, coordinate for coordinate, a reduction predicted from the referee's own char-0 basis.
  - Every prediction is met, including those written before the runs.
  - Controls: (p-1)^2 p^2 Killing points, all surviving, in every run.
  - Engines: M132's census; referees reran p = 13 (brute) and p = 17 (fast phase).
  - Requests: M132/C37, C37t, C41, C41t, C53, C61.
  - Files: `rounds/R14/cluster_out/M132_{C37,C37t,C41,C53}/`, `rounds/R15/cluster_out/M132_{C41t,C61}/`,
    `swarm/M132/lane/census_table.txt`, `swarm/M132/review/addendum3/survivors_indep.txt`.
  - Verdict: REVIEW.md, addendum 3, verdict 12.
- **(R4^hel) [85a384b9], new bullet replacing R1's.** Proposed text:
  > Ladder rung 2 (R2). Over a random integer 2-plane of symmetric constants (seed 7, k = 1 chart, N_2..N_14), every
  > point with gam bet != 0 is Killing; hence no non-Killing component of V(14), and so of V, has an image of
  > codimension <= 2 in symmetric constant space (generic-plane and random-target caveats). CLAIM (two primes).
  - `rab` [1] at 65521 (5.2 h, 268 GB) and 65537 (7.7 h, 290 GB), 32 cores.
  - The inputs were regenerated in a clean archive (6 of 6 sha256 equal), and their equations agree with X64's
    `r4_mod` at 96 points.
  - Rung 3 is out of reach by plain F4: about 20 TB by the measured growth (heuristic).
  - Requests: M132/R2. Files: `rounds/R14/cluster_out/M132_R2/`, `rounds/R15/cluster_out/M132_R2/`,
    `swarm/M132/review/addendum3/{r2_regen,rung_inputs_vs_r4mod}.txt`.
- **(R5) [4033d044].** No change of status. Both bullets bear on it through (R4^hel) => (R5), as the fact already
  notes.
- **No accepted fact changes.**

### What it answers

- The cluster results complete M132's level-4 programme. A non-Killing point of V other than the four helical points
  must satisfy both of the following:
  - it lies over a constant set of codimension >= 3 (R2);
  - it has no F_p-point with gam bet != 0 at the seven primes, in the charts run (census).
  That leaves mainly isolated orbits over number fields without degree-1 primes at the tested primes; the lane's
  Chebotarev estimates quantify this and are correctly labelled heuristic. Neither (R4_sigma^hel) nor (R5_sigma) is
  decided over C.
- This is the right outcome for the brief's question: a measurement towards the top rung, plus a census with no
  exceptional set in the data. The top rung is out of reach by plain F4.
- For round 15's aim, (R5): this is level-4 evidence. M136's brief writer derives a corollary
  (`swarm/M136/BRIEF.md`, "Known" 4): a level-5 solution is a level-4 solution, so the level-5 set lies inside V, and
  its F_p-points lie inside the census sets checked here.
  - The inclusion argument is sound.
  - With verdict 12 it shows that an (R5_sigma) census at these primes and charts would repeat M132's.
  - A level-5 census can only add primes, or the twisted charts at 53 and 61.
  - The level-5 conditions as elimination input (M136's choice) is where new information can come from.

### Tools and techniques

1. **Checking a rung input against a second evaluator** (`rung_inputs_vs_r4mod.py`).
   - At random points of the plane, it compares each equation of a generated msolve input with X^j Xi_4 from an
     independent prolongation code, and fits the ratio c gam^A bet^B. A wrong restriction, content removal or term
     would show.
   - It takes 4 s per model and is generic.
   - Use it for every future rung input, M136's level-5 inputs included (against X73's export or another engine).
2. **The fast phase** (N_2 solved for l_GG). Now checked at p = 13 and p = 17, both charts, so it is safe to reuse.
   The twisted chart is 2-3 times slower on the same machine, outside phase 1. Worth a look before more twisted runs.
3. **A suggestion for `qslib/cluster/gen_solve.sh`:** print the sha256 of each answer file, so that equal control
   answers can be read from the log (Errors, item 1).

### Important

1. All the cluster results reviewed here check: input hash, code provenance, read-out, and the meaning as stated
   (verdicts 12, 13). No accepted fact is shown wrong. The graph merge can extend 85a384b9 with the texts above.
2. M136's corollary (an (R5_sigma) census at M132's primes is already answered) rests on verdict 12, which holds.

### Next steps

- The C53t and C61t reruns: merge with `census_merge.py`, then run `survivors_indep.py` with their logs added to
  RUNS. Expected: C53t exactly the two points above, C61t none. Any other survivor goes to level 5 first, with M136's
  `brief/l5w.py` or the second referee's engine.
- Add an assert in `census_merge.py` that all slices of a directory carry the same twist flag.

## Addendum 2026-12-05 09:45: the twisted censuses C53t and C61t (referee of M132's cluster results, Claude Opus 5.5, cores 8-11)

Scope: C53t (p = 53, job 31463542, after the timed-out 31364221) and C61t (p = 61, jobs 31463544, 31467305, 31467306,
31680990, 31680988, after the timed-out 31364224 and 31364226), checked together. As addendum 3 planned: its
`survivors_indep.py` is rerun with these runs added, and M136's W filter is applied to every survivor. Read: the eleven
logs, the JOBS rows (R15 23-25, 31-32, 105; R16 13-15, 23, 67-68, 71, 78, 84), `census.sh`, `census_slice.py` (the
`--twist` branch), `census_merge.py`, M136 `brief/l5w.py`, `brief/test1_controls.py` and `result.md` ("Unfinished
runs"). Everything ran through `swarm/sw run M132` under 1 GB. Scripts and outputs are in `review/addendum4/`:

| script | what it checks | output | time |
|---|---|---|---|
| `survivors_indep.py` | addendum 3's script with C53t and C61t added; logs that have no merge block are skipped | `survivors_indep.txt` | 1 s |
| `census_match_c53t.py` | the lane's `census_match.py` (P* from `exact_point.json`) with the C53t survivors and p = 61 added: a second route to the same match | `census_match_c53t.txt` | 1 s |
| `w_filter_twisted.py` | M136's W filter in the twisted chart: a covariance test, Killing controls, and the survivors | `w_filter_twisted.txt` | 19 s |
| `--prepare` reruns | the census input N_2..N_12 mod 53 and mod 61 regenerated; term counts compared with the logs; code diffs between the checkouts | `inputs_and_code.txt` | 2 x 2 min, 0.7 GB |

### The cluster checks (input, code, read-out)

- *Input* (`inputs_and_code.txt`). The census has no input file: the first start in each output directory builds
  N_2..N_12 mod p from X64's `r4_exact.json` (jobs 31364221 and 31364224, both at 85c0d57). I regenerated it locally
  at HEAD with the same command. All six term counts equal the logs at both primes (p = 53: 509, 1,894, 5,690, 15,005,
  35,597, 77,262; p = 61: 510, 1,893, 5,722, 15,061, 35,694, 77,636, also the counts in the k = 1 run C61). The
  build does not depend on the chart.
- *Code.* The logged checkouts are 85c0d57, 81d854e, 31e4bd6, 39e89e4 and b4a417e. `census.sh`, `census_slice.py`,
  `census_merge.py`, `hz.py` and `r4_exact.json` are byte-identical across all five: their last change, f637b4e,
  comes before 85c0d57, and every checkout descends from 85c0d57. So the unlogged earlier starts of the restarted jobs
  ran the same code. `qslib/` is unchanged up to the checkouts.
  - Every logged start that wrote into `out/M132/C53t` or `out/M132/C61t` ran with TWIST=1.
  - r32b and r96b ran in the pinned worktree but wrote to the same directory: r96b's merge counts the slices 0-31
    and 64-95 that the jobs in `mhd` wrote.
  - The gap in `census_merge.py` that addendum 3 noted (it does not assert one twist flag per directory) is therefore
    harmless here.
- *Read-out* (`survivors_indep.txt`). Only the complete merges are read: C53t_31463542 (64 of 64) and C61t_31680988
  (128 of 128). Five logs end before a merge, and two hold partial merges (64 and 102 of 128). The partial merges grow
  monotonically into the complete one (non-Killing survivors after N_12: 1,786, then 2,922, then 3,624).
  - Controls are True with exactly (p-1)^2 p^2 Killing points: 7,595,536 at 53 and 13,395,600 at 61. Both merges print
    TWISTED (nu = 2), and 2 is the least non-square mod 53 and mod 61.
  - The first-failure histograms sum to the N_12 counts: C53t {14: 2,826, 16: 64, 18: 2, None: 2} = 2,894; C61t
    {14: 3,566, 16: 58} = 3,624.
  - **Survivors.** C53t: exactly (g, b, rho) = (9, 43, 1) and (44, 10, 1) at c = (33, 35, 2, 43, 4). These are the
    points predicted from the first referee's char-0 basis, and they also match the lane's prediction written
    before the run (NOTES 27, `result.md` item 9). C61t: none, as predicted (D is a non-residue mod 61).
  - The lane's `census_match.py`, with these points added, also matches them to P* (sqrt D -> 25). So both conjugates
    of P* are seen at 53: one in each chart.
  - The script now reads 14 of the 14 (prime, chart) pairs. Totals: 440 random passes of N_14 (model 476.4) and 8 of
    N_16 (model 12.6). The two new runs sit near the model (68 vs 54.6; 58 vs 59.4), so `result.md`'s "13% below the
    model" shrinks to 8% over all runs.

### Verdicts

**16. The twisted censuses C53t and C61t.**
- *Statement.* For p = 53 and 61 in the twisted chart (gam = sqrt(2) g, bet = sqrt(2) b): the non-Killing F_p-points
  of V(30) with gam bet != 0 are exactly the reductions of P*. There are 2 at 53, the conjugate with gam^2 = 3, a
  non-square, and none at 61.
- *What follows, with verdict 12.* The census is complete in both charts at all seven primes 13, 17, 29, 37, 41, 53
  and 61. The survivors are 2 + 2 at 13, 4 + 0 at 41 and 2 + 2 at 53, and none at 17, 29, 37 or 61. At 37, P*
  reduces to bet = 0.
- *Grade:* **CLAIM per prime**, as in verdict 12. Input, code and read-out check. Every survivor is a predicted
  reduction of P*, by two derivations (the first referee's basis and the lane's `exact_point.json`), and the
  predictions were written before the runs.
- *Missing for more:* as in verdict 12, a census by an independent engine.

**17. M136's W filter on the survivors** (`w_filter_twisted.txt`).
- *Statement.* Both C53t survivors fail the level-5 W equation, which is inconsistent in (m_FFF, m_FGG) from order
  n = 2 on: (rank, augmented rank) = (2, 3). This holds for L5_W12 alone (M136's prescription), for both mixed rows,
  and with all four m. Both survivors satisfy L4_W11 = 0 and X^j Xi_4 = 0 for j <= 30. The twisted survivors of the
  p = 13 census give the same profile.
- *Why the twisted state is valid input for the filter:*
  - (A) Covariance. At p = 1000033, 1000081, 17 and 41 (2 is a square there, 2 = s^2), the twisted state of
    (g, b, rho, c) and the k = 1 state of (s g, s b, rho, c) give identical rank profiles and identical zero patterns,
    and their Hurwitz values differ by a geometric factor. This was tested at 12 random points, 8 Killing points and
    P*'s two reductions mod 41, for both signs of s.
  - (B) Positive control. Killing points built in the twisted chart at p = 13, 53 and 61 (nu = 2) pass: (1, 1) at
    every order, 12 of 12.
- The brief writer's k = 1 test (`brief/test1_controls.py`) reran with identical output (timings aside).
- *Grade:* **ACCEPTED (exact mod p).** It rests on X73's rows [c0286807] and `hz.py`, which are tested here by
  controls, not re-derived. It is not decisive and adds nothing new about P*: P* already fails level 5 over C
  ([828a3af9], the second referee's two engines). The filter shows that the failure survives reduction mod 53 in the
  twisted chart as well.

### Errors and overstatements (all minor)

1. R15 JOBS row 105 (12-03 15:01) and the merged log label the C53t survivors "(gam, bet, rho)". In the twisted chart
   `census_slice.py` stores (g, b) under the keys 'gam' and 'bet', with gam = sqrt(2) g. Correct: "(g, b, rho) =
   (9, 43, 1), (44, 10, 1), with gam = sqrt(2) g, bet = sqrt(2) b". The graph text must say (g, b).
2. R16 JOBS row 23 (31463544): its counts (1,786 non-Killing after N_12; {14: 1,748, 16: 38}) come from a merge of 64
   of 128 slices: 0-31 from this job and 64-95 from 31364226. The row does not say that the merge is partial.
3. `result.md` "Census statistics", "316 vs 362; 13% below": over all 14 runs it is now 440 vs 476.4. The miss
   estimate in the census item, (1 - delta)^5 (1 - delta/2)^2, becomes (1 - delta)^7 with both charts at seven
   primes (heuristic): about 0.001 for S_d-type orbits, 0.008 for quadratic ones, 0.06 for cyclic cubic ones, 0.21 for
   cyclic quintic ones and 0.48 for cyclic ones of degree 10.

### Relation to the graph

- **(R4^hel) [85a384b9], census bullet.** Replace addendum 3's census text with the following proposed text:
  > p = 13, 17, 29, 37, 41, 53, 61, both charts: the non-Killing F_p-points of V(30) with gam bet != 0 are exactly
  > the reductions of P* (2 + 2 at 13, 4 + 0 at 41, 2 + 2 at 53 (k = 1 + twisted); none at 17, 29, 37, 61; at 37 P*
  > reduces to bet = 0). CLAIM per prime.
  - The C53t survivors are (g, b, rho) = (9, 43, 1), (44, 10, 1) at c = (33, 35, 2, 43, 4), with gam = sqrt(2) g:
    P*'s conjugate with gam^2 = 3. C61t has none.
  - Each matches a prediction from the first referee's char-0 basis and from the lane's `exact_point.json`, written
    before the run.
  - Controls: (p-1)^2 p^2 Killing points in every run.
  - Totals over the 14 runs: 440 random passes of N_14 (model 476.4), 8 of N_16 (model 12.6).
  - Requests: add M132/C53t, M132/C61t. Files: add `rounds/R15/cluster_out/M132_C53t/`,
    `rounds/R16/cluster_out/M132_C61t/` and `swarm/M132/review/addendum4/survivors_indep.txt`. Verdict: REVIEW.md,
    addendum 4, verdict 16.
- **(R5) [4033d044], census corollary bullet.** Proposed changes:
  - In "Covers", "p = 13, 17, 29, 37, 41 (both charts), 53, 61 (k = 1 chart)" becomes "p = 13, 17, 29, 37, 41, 53,
    61, both charts".
  - The parenthesis "the brief writer's test, unrefereed" becomes: "mod p the reductions at 13 and 53 (both charts)
    and at 41 fail the level-5 W filter: the brief writer's test, rerun by the referee with identical output, and the
    twisted ones in M132 REVIEW addendum 4, verdict 17, with a covariance check of the twisted state".
  - "A level-5 census can only add primes or the twisted charts at 53 and 61" becomes "A level-5 census can only add
    primes".
  - Files: add `swarm/M132/review/addendum4/w_filter_twisted.txt`.
- **No accepted fact changes.** Both results are as predicted.

### What it answers

- M132's census programme is complete. At seven primes and in both charts, the only non-Killing F_p-points of
  V(30) with gam bet != 0 are reductions of P*, which fails level 5. By M136's corollary, the same holds for V5:
  (R5_sigma) has no non-Killing F_p-point with gam bet != 0 at these primes, in either chart.
- What the census cannot reach is unchanged: isolated orbits over number fields without a degree-1 prime above the
  tested primes (now (1 - delta)^7 per orbit, heuristic), points with gam bet = 0 mod p, and the strata outside the
  domain (Q = 0, W = 0, k gam bet = 0).
- More primes cost p^7 per chart (C61t's logged starts alone took about 100 h on 32 cores). They would only shrink the
  heuristic miss rates. Evidence against isolated points must now come from elimination with the level-5 conditions
  (M136's strata, ST2 or the KC chart).

### Important

1. Both reruns check (input, code, read-out). The census is complete at all seven primes in both charts, and every
   survivor is a reduction of P*. No accepted fact is shown wrong. The graph merge can widen 85a384b9 and 4033d044
   with the texts above.
2. The C53t survivors fail M136's level-5 W filter, as P*'s other reductions do. No candidate goes to level 5 or to a
   lift.

### Next steps

- No further cluster work for M132. The cluster output directories `out/M132/C53t` and `out/M132/C61t` (slice JSONs)
  and the worktree `mhd_m132c61` can go: the committed logs hold the merges.
- Small fixes, if the census code is reused (M141's brief names `census_slice.py` and `census.sh` as its tools):
  - `census_merge.py`: assert one twist flag per directory;
  - name the twisted coordinates 'g' and 'b' in the survivor records.
- Slice cost depends strongly on the node. A twisted slice of this census took about 23 h on node1418 (slice 37,
  125 GB peak for the job). Each of the other 26 slices of 32-63 finished within 10 h on node2106, and each of 28
  slices of 96-127 within 5.3 h on node3613 (30 GB peak). A preempted start loses the slices in progress, so 24 h
  limits with preemption can lose a day per restart. For further censuses, 2-day limits or fewer slices per job are
  better.
