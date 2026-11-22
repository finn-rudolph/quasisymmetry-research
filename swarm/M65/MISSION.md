Last updated 2026-11-21 19:23 by the brief writer of M65 (Claude Opus 5.5)

# M65: (AX)(i) over the reals: does reality play a role?

You are lane M65 (Claude). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

Model: Fable (Claude) at maximum effort. Cores 12-15 (`swarm/.state/M65.cores`), 3 GB per run (`SW_MEM_GB` up to 6 for
one run at a time; about 8 GB are free for all lanes together). Kind: **exploration lane**: no required result;
`result.md` records what was tried, what was observed and what is suggested, with evidence words (`rules/COMMON.md`),
and has a section "What this says about the structure". Read `PRIOR_ART.md` (this directory) first: its first test
changed the question.

The aim, in the user's words: "not to forcefully prove some rigorous statement, but to understand the structure of
the problem". The user ranks exploring ideas above further mod-p or plane computations, which do not settle a
statement in full strength. This lane is chosen for its own structural ideas: the items below are questions and
leads, not a recipe.

## Question

Theorem 1 (vacuum, stellarator-symmetric, elliptic axis; fact 80cae07b) needs (AX)(i) only for REAL invariant
stage-10 jets (M27 Theorem A), but every attempt so far worked over C (where (i) is the emptiness of the common zeros
of five functions on the three-parameter stage-9 cover, K71) or mod p. **Does reality play any role in (i)?** Either
find a real mechanism (a property of real jets, or of the real parameter region Theorem 1 actually uses, that the
complex problem lacks and that bears on the five functionals), or give structural evidence that over R the statement
is no easier than over C, and say which.

## What is known (read the pointers, not this summary, before relying on it)

- **The complex structure.** At every invariant stage-9 jet with h g s != 0, stage 10 is l1..l5 (Phi_6) = 0, four
  functionals with jet-independent coefficients and one with the coefficient Omega/(2240 h s) (fact f306189d;
  `swarm/M63/result.md` Sec. 3-5). Where rank M(y) = 28, Theta_y maps the obstruction class to
  v(y) = (q + 4hs, -q + (g - 4h) s), whose components add up to g s != 0; so the common zeros lie on the non-rigid
  locus H = {det S = 0} and there on E_T = {v in Pi} (M40 Theorem 2 / Theorem 3, facts ae63ff29, 0e3b3ff8; M63 REVIEW
  verdict 3). Expected dimensions: H a surface, E_T a curve in parameter space, the full set empty with margin 2 (M40
  Sec. 5, M64 Sec. 6). The tower at every stage (X39: eaaacfba, 7ba570a5, 97381efd); the line-coordinate dictionary
  (M64: 892a2711). Over C: generic validity proved (fc3ae9bc), every slice decided is empty over C, no F_p-point of
  E_10 at 11 primes (M41, U5).
- **Real jets so far.** 55 real of 535 points at (1, 6, 1) (M32, M40), 66 of 536 at (1, 6, 3/5) (M40); det S takes both
  signs on real jets, two certified zeros on (h, g) = (1, 6), v not in Pi there (M56; facts 773c608c, 1c454826,
  b7c9bea6); (R_A) over R open, E_T(R) never searched (45dd7b17, U4). K66: no sign statement for det S gives (i).
- **First test of this brief** (`PRIOR_ART.md`, `prior/`; 12 rational points, 7 elliptic, 4 hyperbolic, 1 parabolic
  in the sense below): 55 to 106 of the 536 fibre points are real (10-20 %), with no visible difference between the
  regions; each informative stage-10 row of CORE10 (core[8] = c F1, core[5] = c F2, core[9], core[6], core[17]) takes
  both signs on the real points of every fibre, and no constant linear combination of any subset of them is positive
  on all real points of any fibre (LP). So a sign statement on the five functionals needs jet-dependent
  coefficients, i.e. it is a Positivstellensatz certificate, which the round-8 panel rejected (degree about 30 in
  about ten variables). **Do not rebuild this search.** (Real boxes: msolve over Q, CLAIM; signs exact given them.)
- **Reality in the project.** K8 and `reports/guide.tex` l. 1415-1460: every complex exception known for a finite
  statement lies on the zero set of a positive definite form (4h^2 + k^2 = 0 and a quadric of M18; isotropic vectors);
  "No complex exception to (AX) is known". M27 Sec. 7: the 4h^2 + k^2 locus means |c_1| constant for real data.
- **A real restriction of the scope (new in `PRIOR_ART.md`, unchecked).** At the invariant crossing the transverse
  flux Hessian is Q = diag(2(h - s) - g/2, -g/2), det Q = g v / 4 with v := g - 4h + 4s (X39 `plane_audit.md` (G1),
  from M32 Lemma 2 (d); X39 REVIEW verdict 14). An elliptic axis has det Q > 0 at every point (M32 Theorem G's proof,
  M26 Lemma 19; M37 used it for (A*_L, ell)). If Theorem 1 applies (AX) only at the crossing of the symmetry line with
  the axis (M27 Theorem A, "For M24's Theorem 1"), it needs (i) only on D_ell = {g s != 0, g (g - 4h + 4s) > 0} and
  (ii) only on {g (g - 4h) > 0}. The boundary v = 0 is X39's transfer plane (l5 is a d_x-lift iff (5h+4s) v = 0;
  v = 2 a'(0)); X39's mixed operator g d_xx + v d_yy = -2 cof(Q) : Hess_perp is elliptic exactly on D_ell. X39
  (`moving_audit.md` Sec. 7) and fact 73f54d5f state (i) on all real parameters, as M27's finite statement does.

## What is wanted

1. **The real scope (first; short).** Check the reduction to D_ell from the sources (M24 Theorem 1's hypotheses, M27
   Theorem A's proof, M32 Lemma 2 (d), the normal form of M40 Sec. 0), with a case table (K33): which parameter
   regions, guard loci (h0 = 0, the drop planes, v = 0 itself) and parts of (AX) are needed for Theorem 1, and which
   are not. If the reduction is wrong, say exactly why. State (i) on D_ell precisely (the "real statement Theorem 1
   needs").
2. **Does reality enter a mechanism?** Leads, to be judged and replaced by better ones:
   - ellipticity: on D_ell, Q is definite and X39's operator g d_xx + v d_yy is elliptic; the five functionals and the
     tower are built from constant-coefficient operators on harmonic data (M63 Sec. 4, X39 (CF)). Is there an energy
     identity, a maximum principle, a sign of a quadratic form in the jet, or a definiteness of the 2-dimensional
     quotient (Theta_y, v, Pi) that holds for real jets over D_ell and fails over C or on the hyperbolic side?
   - isotropy audit: list every mechanism and degeneracy locus of (i) (pivots and drop planes, h = s, 2h + s = 0,
     5h + 4s = 0, v = 0, 4h0 + 5g0 = 0, Omega_0, the K8 locus 4h^2 + 1 = 0 met at h = +-i/2, M37's hyperbolic structure
     with Im z = -g/2) and say whether any involves a positive definite form. If none does, explain what that implies
     for the role of reality (the guide's criterion), with its evidence level.
   - M37's Lemma H (second jet as a point of T H^2) is the one genuinely real geometry known at an axis point; see
     whether (i), E_T or the five functionals have a hyperbolic-geometric reading. At the crossing zeta = -i g/2,
     zeta' = g s, d = det Q = g v / 4, and the natural hyperbolic Killing field R_d is a rotation for d > 0 and a
     translation for d < 0 (X39 `plane_audit.md` Sec. 3): D_ell is exactly the region where R_d is elliptic, a
     distinction that has no complex analogue.
3. **U4: what (R_A) means over R.** E_T(R) = real non-rigid jets with v in Pi. A bounded probe (at most 2 h of
   computing) with M56's tools is allowed: continue a certified zero of det S (M56 `runs/cert_*`, (1, 6, s*)) in g at
   h = 1 with s unknown (det S = 0 as the 29th equation) and follow sigma = det[v, k] with a continuous orientation of
   k; a sign change certified by Krawczyk is a real point of E_T (then (R_A) fails over R on a real curve, and stage 10
   is needed there); note whether the points lie in D_ell. Interpret, do not map.
4. **The real picture, as far as it serves 1-3**: real counts across D_ell and its complement (`prior/realfib.py`,
   100-150 s per point off h = s; 34 min on h = s), whether single functions vanish on a real sheet (a certified real
   zero of F1 on the real cover over a line), how real points scale (K46). No grids for their own sake.
Side questions only if natural: U5 (is E_10 empty or without rational structure?), I24 (it is a mod-p census; leave it
to another lane unless a real version is natural).

## What we learn

- If a real mechanism exists (most likely on D_ell): (i) for Theorem 1 becomes a real statement with a reason that no
  complex elimination can see; this would also say why the K63 eliminations are harder than necessary.
- If not: structural evidence that over R the statement is no easier than over C, with the levels at which the real
  picture repeats the complex one (single functions, H, E_T, pairs). This closes a question that has come back four
  times (K8, the guide, M56 / K66, R10 I10). The scope reduction to D_ell, if it holds, is kept as a free gain for any
  later real or certified-numerical method.

## Standards

- Evidence words of `rules/COMMON.md`. Real points: certified only (msolve's real boxes with exact evaluation, as in
  `prior/realfib.py`, or Krawczyk at multiprecision as in M56; K21, K46). Never float64 at stage-9 jets (K46: wrong
  ranks, spurious sign changes). A tracker's sheet attributions are numerical (M56 REVIEW verdict 3).
- A scope reduction is a decisive claim about Theorem 1's hypotheses: write it as a statement with its implication
  directions and a case table, so that a referee can check it line by line (K33).
- A decisive computation needs a second engine or a referee re-derivation (`rules/COMMON.md`); for real points the
  JetSys transport of M56's referee (K46) is the established second leg.
- No Positivstellensatz / SOS search, no plane elimination (K63), no cluster request unless the lane finds a sharply
  motivated one (then follow `rules/LANE.md`, Cluster requests).

## Limits and stop criterion

Cores 12-15, 3 GB (6 GB for one run at a time). Stop when items 1-3 have an answer (positive, negative, or "walled,
because ..."), or the context is nearly used up. The E_T(R) probe stops after 2 h of computing. Write `NOTES.md` as you
go (restartable, K35) and `result.md` at the end, with the sections required for exploration lanes (`rules/LANE.md`,
End): what was tried and observed, suggestions and new ideas, unexplained observations, "What this says about the
structure".

## Required reading

- `knowledge/` K8, K66, K71, K28, K46, K21, K22, K24, K20, K33, K63, K7 and the tool pitfalls of `knowledge/INDEX.md`;
  `knowledge/attempts.md`, section (AX)(i).
- Facts (`swarm/sw facts show <id>`): 73f54d5f, f306189d, 584ee5f0, eaaacfba, 7ba570a5, 892a2711, 0e3b3ff8, ae63ff29,
  d23b8cb5, accd84a5, 773c608c, 1c454826, b7c9bea6, 45dd7b17, ca81d136, fc3ae9bc, 80cae07b.
- Files: `PRIOR_ART.md`; `swarm/M40/theorem.md` (all); `swarm/M56/result.md`, `REVIEW.md`; `swarm/M63/result.md`
  Sec. 3-5, 7 and `REVIEW.md` verdicts 3, 6, 9, 11; `swarm/X39/plane_audit.md` Sec. 2-3, `moving_audit.md` Sec. 7,
  `REVIEW.md` verdicts 10, 14; `swarm/M64/result.md` Sec. 6; `swarm/M27/theorem.md` Sec. 3 and 7; `swarm/M32/theorem.md`
  Lemma 2 and Theorem G; `swarm/M37/result.md` (Lemma H, Theorem G*, ellipticity); `reports/guide.tex` l. 1415-1460;
  `rounds/R8/panel/answer_opus.md` l. 105-125; `rounds/R9/IDEAS.md` U4, U5, I5, I24, U2, U12; `rounds/R10/IDEAS.md` I10.

## Tools

- `prior/realfib.py PREC h,g,s ...`: real points of CORE10's stage-9 fibre (msolve `-p PREC`) and certified signs of
  the 14 stage-10 rows; `prior/realfib_lp.py h,g,s BOXES`: exact values of the five informative rows and the LP;
  saved real boxes for (1, 6, 1) and (1, -2, 3/2) in `prior/fib_*_msolve_real_boxes.txt`. CORE10's guards are
  h0 g0 s0 != 0; on h = s the fibre has degree 535 and msolve is slow.
- M56: `m56_qmodel.py` (M40's model over Q, 2.5 min), `m56_track.py`, `m56_cert.py`, `m56_cert2.py`, `t8_vPi.py`
  (det S, v, Pi at certified real jets; `qmodel.pkl` is local, not in git: rebuild it); the second engine of M56's
  referee (transport of the jet into `qslib.engines.jetsys`, M56 REVIEW verdict 1; its scripts are not in the
  repository, the recipe is).
- M40: `m40_engine.py`, `t18_real_scan.py`, `m40_ext10.py`; M63: `e4_functions.py`, `review/ref_engine.py`; X39:
  `allstage_symbolic.py`, `review/ref_pooled.py`; M64: `strata.py`. CORE10 and M40's jets are matched through
  nr2 = q/2, ni2 = -r/2 (M63 `e5_core10_match.py`).
