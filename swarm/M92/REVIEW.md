Last updated 2026-11-25 10:57 by the short referee of M92's prior-art check (Claude Opus 5.5)

# Review of M92's prior-art check (the (ii-a) container E_A, R11 I70; lane not launched)

Input: `swarm/M92/PRIOR_ART.md`, `swarm/M92/prior/` (scripts and outputs), the unlaunched brief `swarm/M92/MISSION.md`;
4fdfb117, bcdabf6c, 176699ef, 45dd7b17, K45, K54, K63, K79; `swarm/M40/runs/census_planeIIa_p53.jsonl`,
`swarm/M40/result.md` Sec. 7. A short review (`rules/ORCH.md`, "A lane's life", step 2), about an hour. Everything
ran through `swarm/sw run M92` on cores 8-11; my scripts and outputs are in `swarm/M92/review/`.

## Verdicts

1. **E_A(R) cap D_ell,0 is not empty.** ACCEPTED (exact, computer-assisted, on M56's Q-model of M40's engine) for
   the point; heuristic for the 24 further half-arcs.
   - Rerun: `review/ea_cert.py track 16779:minus` (ea_real.py's code path, 36 s) reproduces `prior/ea_real.txt`'s
     line digit for digit (residual 2.7e-16, scaled condition 1.6e6, (h, g), q, singular values of C):
     `review/ea_cert_track.txt`; the float64 zero is stored in `review/ea_real_point.json`.
   - Certificate: `review/ea_cert.py cert 512 120` (2 s; `review/ea_cert.txt`). E_A's 56 x 56 system at s = 0 in the
     free set of s = 0 (e7_0 = 0.33056767246119617 held exactly, e8_* = 0), evaluated in python-flint balls by my
     class AcbS0 (a 40-line override of the system of M79's referee's `Acb56`; its Newton and Krawczyk reused).
     The ball Jacobian agrees with central differences to 2e-24 against |J d| ~ 1e5 (K24); Newton converges
     quadratically (relative steps 2.8e-73 at 256 bits, 1.3e-144 at 512); Krawczyk passes on a box of relative
     radius 2^-120 around a real midpoint (conjugation-symmetric: the unique zero is real), margin 4.1e-29. On the
     box: h = 0.53923353998100440129..., g = -0.38080194651378758724..., q = 0.10462246365251336217... (g and q
     exclude 0), g (g - 4h) = 0.96637484906983... > 0, and a 26 x 26 minor of C excludes 0 (rank C = 26 with
     bcdabf6c). The float64 zero of the check and the ball zero agree to 1.2e-12 (two codes for the system, one
     shared term-list loader and model).
   - Adaptation: M79's referee's `ref_et56.Acb56` adapts to the s = 0 chart in about 40 lines (unknowns (y0 on the s = 0
     free set, w, h, g), e7_0 an exact parameter, (w; 1, -1) in place of (w; v), no q in the equations). M65's
     `s9_et_cert.py` would need its model's system rewritten (h fixed, unknowns g, s); not used.
   - The arc (my addition, by the implicit function theorem). Let Phi be E_T's system in the same chart with s free:
     (F, M_I w' + v_P c_P + v_u c_u), v = (q + 4hs, -q + (g - 4h) s), unknowns (y0, w', h, g; s). At s = 0 and
     w' = q w its Jacobian in (y0, h, g, w') is [[A, 0], [q G - M_I w dq, M_I]] (A, [G | M_I] the blocks of E_A's
     Jacobian J); adding the w'-columns times w dq to the x-columns and scaling gives determinant q^2 det J != 0.
     So the zeros of Phi near the point form a real-analytic curve s -> y(s); for small s != 0 its points are real
     invariant jets with g s != 0 and v in Pi: points of E_T(R), in D_ell near the point (g (g - 4h + 4s) about
     0.97). The certified point is the s -> 0 end of two real half-arcs of E_T(R). That M81's arc 16779 (minus) is
     one of them is numerical (Newton from its last point at s = 3.7e-3 converges to it).
   - "24 more real half-arcs end the same way inside D_ell,0": the counts reproduce (78 of the 387 small-|s| ends have
     |q/s| >= 30, 25 of them in D_ell,0; my parse of `prior/m81_s0_ends.txt`), but they are candidates only (Errors 1).
   - Missing for more: a second jet engine at the point (JetSys of M65; CORE10 and M70's cores are invalid at s = 0),
     certificates at further arc ends, and the stage-10 test there (M63's five functionals, f306189d).

2. **E_A is the s = 0 trace of E_T's closure (PRIOR_ART Sec. 2).** Accepted in outline, with these hypotheses.
   - Statement: let y0 be a jet of E_A (s = 0, g q != 0, (1, -1) in Pi(y0)). Assume (H1) the 28 even conditions have
     independent differentials at y0 (N_9 a smooth 8-fold: (h, g, s) and five free directions); (H2) rank C(y0) = 26;
     (H3) dim at y0 of E_A <= 5 (E_A finite modulo the free directions). Then y0 lies in the closure of E_T (over C).
   - Argument (read): near y0 rank C = 26 (semicontinuity and bcdabf6c), so Pi = ker S for the 2 x 2 Schur complement
     S of an invertible 26 x 26 minor (analytic). Z = {S v = 0} is two equations on the 8-fold: each component through
     y0 has dimension >= 6. On s = 0, S v = q S (1, -1) with q != 0, so Z cap {s = 0} = E_A there (dimension <= 5): no
     component of Z lies in s = 0, and its points with s != 0 near y0 lie in E_T. Conversely a limit with s = 0,
     g q != 0, rank C = 26 of E_T points lies in E_A (S v = 0 is closed where S is defined). So E_A equals the closure
     of E_T on {s = 0, g q != 0} wherever (H1)-(H3) and rank C = 26 hold.
   - The check's wording ("free families divided out") assumes that Pi is constant along the free families at s = 0,
     which is only a CLAIM (verdict 4); the version above keeps the free coordinates and needs (H3) instead.
   - At a regular zero of E_A's square system with q != 0, (H1)-(H3) hold, and verdict 1's implicit-function argument
     gives more: a smooth branch of E_T, real if the zero is real, ends there. This explains the regularity "real arcs
     of E_T end at s = 0 in E_A" (no ledger entry).
   - "Its degree is bounded by, and plausibly comparable with, E_T's plane section": the bound is the intersection of
     a curve with a plane (outline); "comparable" is heuristic (verdict 3).
   - Missing for ACCEPTED: the analytic-germ dimension count written out, and (H1)/(H3) on all of E_A (known at the
     certified point only).

3. **E_A is large.** Heuristic, as stated. Counts reproduce: `prior/ea_summary.txt` (41 E_A-like ends, 44 with q/s
   bounded, 2 with g -> 0, 33 failed or unclassified, of 120); 35 of the 41 converge at s = 0 (12 + 9 + 14 in
   `prior/ea_newton0_s1{1,2,3}.txt`; the six failures 63965, 146595, 114384, 170720, 76684, 170614). The extrapolation
   183889 x 35/120 = 5.4e4 (6.3e4 with 41) uses a lower bound of E_T's section (edc3b52d; K79: a few 1e5), a binomial
   fraction of +-0.04, and 33 ends not classified (the E_A share lies between 0.29 and 0.62). Several Newton runs moved
   far from their start (relative distance up to 60), so a converged E_A point need not be its branch's own end. "Of
   the order of 1e4-1e5 complex points of E_A on M65's component" is the fair reading.

4. **The formulation trap at s = 0.** CLAIM (exact mod p at random points, two engines) for the Jacobian; CLAIM (one
   prime for the direction of Pi) for the free-coordinate test.
   - Jacobian: `review/s0_evenrank.py` (a second engine to the check's float SVD): the 28 x 28 even Jacobian in M56's
     non-free coordinates has rank 27 mod 2^31 - 1 at three random points of s = 0 and rank 28 off it; in the s = 0
     coordinates rank 28 on both (`review/s0_evenrank.txt`). It is not a zero column: e7_0 enters three conditions
     at s = 0 (`review/s0_e70.py`, `.txt`). Consequence: any engine that holds e7_4 = 0 (M56's Q-model as M65's 'ET',
     M79's evaluators and M56's tracker use it; M70's cores, already stated on h g s != 0 only) is singular on
     s = 0 and ill-conditioned near it (the kernel form's condition grew like s^-4, T2). It does not touch results
     at s != 0, nor M40's census at s = 0 (M40's engine reduces at s = 0 itself and found the right free set).
   - Free coordinates: I reran (13, 8, 0) mod 53 (`review/s0_free_p53_13_8_rerun.txt`, about 1 min, msolve 0.11.0):
     identical. Over the five slices rank C and rank M agree for every choice at every orbit, but the direction of
     Pi was compared only where dim Pi = 1, at three F_53-rational jets; at 65521 every orbit had Pi = 0 and three
     choices were tried, not four (Errors 3). Pi's independence of the free values at s = 0 stays open.
   - A tool pitfall: K45 rewritten (below).

5. **M40's census of the plane s = 0 mod 53.** Confirmed: `swarm/M40/runs/census_planeIIa_p53.jsonl` has 913 records,
   h = 0..16 with all 52 g != 0 and h = 17 with g = 1..29, of the 2756 points with g != 0. M40's own `result.md` (Sec.
   7 table) says so; the later summaries say "F_53^2". 16 rank drops in chart A (dim Pi = 1), none with (1, -1) in
   Pi; the 13 failing slices are chart B (q = 0: Gamma, not E_A). "A census mod p of a finite Q-set counts roughly its
   Q-components, not its points": accepted in outline (Chebotarev and Burnside: over primes, a finite Q-scheme has on
   average as many F_p-points as Q-irreducible components). Applied to E_A: a third of one plane at one prime expects
   about a third of an F_53-point per component of pi(E_A), whatever its degree, so the census measured neither size
   nor emptiness.

The check's recommendation (no lane for "compute E_A") stands: the premise "pi(E_A(R)) cap D_ell,0 empty or small"
is refuted (empty: exact; small: heuristic), and completeness is E_T's plane-section wall (K63, K79).

## Errors and overstatements

1. `PRIOR_ART.md` Answer 1 and T1: "24 more real half-arcs end the same way" and "78 have q clearly non-zero". The
   ends lie at |s| up to 0.049; 10 of the 25 in D_ell,0 end by |X| ~ 1e8 (7) or MAXSTEPS (3), at h up to 108; the
   threshold |q/s| >= 30 lies inside the range of the Gamma crossings (|q/s| up to 61 at the 'gsh_zero' ends); Newton at s = 0
   was tried at 4 and converged at 1 (19236 plus, 19652 minus, 14421 minus diverged). Correct: "25 half-arcs in
   D_ell,0 stop near s = 0 with |q/s| >= 30: candidates (heuristic)".
2. `PRIOR_ART.md` Sec. 2: "where the stage-9 cover over (h, g, s) is a smooth 3-fold (free families divided out)"
   presupposes Pi constant along the free families at s = 0 (open); the hypotheses of verdict 2 avoid it.
3. `PRIOR_ART.md` T5: "for four random choices of the five free values": four at 53 (one of them all zero), three at
   65521; the direction of Pi was compared at three jets, all at p = 53.
4. `PRIOR_ART.md` T2: "the full stage-9 jet stays bounded: |y| = 8, 26, 36, 40": growing more slowly, not shown
   bounded (the certified end has |y0| = 6.5, consistent).
5. "M40's census of F_53^2" in 4fdfb117 (`missing`), `rounds/R11/IDEAS.md` I70 and `rounds/R10/container_theorem.md`
   line 51: it covered 913 of the 2756 points. Corrected in the first two; the archived round-10 file is left as is.

## Graph changes

- New: 5b284e96 "E_A(R) meets D_ell,0: a certified real E_A jet, end of a real arc of E_T(R) (M92)" (side result,
  group (AX)(ii-a), proved; exact | ACCEPTED, verdict 1; depends on 388e24d8 M40's engine, e6534b44 python-flint).
  Placed in `layout.toml` after b99154b5.
- 4fdfb117 (Theorem 1, restricted container form): `missing` rewritten (pi(E_A(R)) cap D_ell,0 not empty, 0bc8b197;
  E_A large, heuristic; completeness is the wall; the census corrected to 913 of 2756 points); one note added (the
  s = 0 trace reading, verdict 2). Status and evidence unchanged.
- `swarm/sw facts check`: 0 errors, 1 warning (0e3b3ff8 assumes the refuted accd84a5; there before this review).

## Knowledge changes

- K45 (methods.md, "In a reduced jet model a solution 'point' can be a family"): rewritten (Lesson, Scope, Evidence)
  to include the guard plane s = 0, where e7_0 replaces e7_4 in the free set and the models that hold e7_4 = 0 are
  singular; its index line rewritten, and the pitfall bullet "Reading jets" of `knowledge/INDEX.md` extended.
- K54 (methods.md, census): the sentence "A census cannot size a plane section" rewritten with the Q-component reading
  and M40's 913-of-2756 census of s = 0; index line unchanged in substance (one clause added).
- K88 (mathematics.md, new): the (ii-a) restricted container E_A is E_T's trace on s = 0, not small; index line.
- `attempts.md`, (AX)(ii-a) first target: header sentence rewritten (E_A not computed -> not small, K88) and a line
  for M92's check.
- `review_log.md`: a section with one row per entry touched.

## Ideas and unexplained observations

- I70 (`rounds/R11/IDEAS.md`): state set to "did not work" with pointers (the premise refuted; no lane, the user's
  decision of 25 Nov); its "census of F_53^2" corrected.
- No ledger entry: the regularity "real arcs of E_T end at s = 0 in E_A" is explained by verdicts 1-2 (an implicit-
  function argument at regular zeros). The split of E_T's s = 0 section between E_A (41 of 120) and Gamma (44) is
  recorded in K88, unexplained but no decision rests on it.

## Open ends

- Smallest next steps if anyone wants more (none is needed for Theorem 1): M63's five functionals and Omega at the
  certified jet (stage 10 there, about an hour with the jet in hand); JetSys at the point as a second jet engine;
  Krawczyk at further arc ends from starts closer to s = 0 (the brief `swarm/M92/MISSION.md`, unlaunched, has the
  recipe).
- No cluster requests.
