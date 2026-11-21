Last updated 2026-11-21 13:59 by the brief writer of M64 (Claude Opus 5.5)

# M64: where the monomial pivots come from (U3), and why stage 10 decides (U2)

You are lane M64 (Claude). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

Model: Fable (Claude) at maximum effort. Cores 12-15 (`swarm/.state/M64.cores`), 3 GB per run (`SW_MEM_GB` up to 6 for
one run at a time). Kind: **exploration lane**: no required result; `result.md` records what was tried, what was
observed and what is suggested, with evidence words (`rules/COMMON.md`), and has a section "What this says about the
structure". Read `PRIOR_ART.md` (this directory) first: its first test changed the question.

The aim, in the user's words: "not to forcefully prove some rigorous statement, but to understand the structure of
the problem". The user ranks exploring the ideas of `rounds/R9/IDEAS.md` above further mod-p or plane computations,
which do not settle a statement in full strength. This lane is chosen for its own structural ideas: the items below are
the questions and the leads, not a recipe.

## Question

Two unexplained regularities of the ledger (`rounds/R9/IDEAS.md` U3, U2; `rounds/R10/IDEAS.md` I9, I8), with
Theorem 1 in view (its open input: (AX)(i) for all (h0, g0, s0), fact 73f54d5f; generic validity is proved, fc3ae9bc).
1. **U3.** In every top-down elimination of the (AX) family the pivots are constants times parameter monomials
   (CORE10: 18 pivots in h0, g0, s0; M48's (AX0)(i) core: s, h, s g1, h s g1), or, at s0 = 0, products of a few linear
   forms (M52's (ii-a) core: h0, g0, 8h0 + g0). Where does this come from, and what does it predict?
2. **U2.** Why is stage 10 the deciding stage? Stage-9 statements fail on exceptional points or curves and stage 10
   holds everywhere tested, in (i), (ii-a), (ii-b), (AX0), (AX_p) (K7).
Part 1 first; part 2 as far as it goes.

## What is known (read the pointers, not this summary, before relying on it)

**Part 1: the parameter-reduction hope is walled for the natural symmetry classes.** If a one-parameter group
t -> (t^a h0, t^b g0, t^c s0), c != 0, lifted to the unknowns and mapped the stage-10 fibre ideal over p onto the one
over t.p, every orbit with s0 != 0 would meet the plane s0 = 1 (over C), so (AX)(i) would be equivalent to the
two-parameter statement "no invariant stage-10 jet over (h0, g0, 1) for any complex (h0, g0) with g0 != 0" (h0 = 0
staying a separate guard line; s0 = -1 is equivalent by K55). That is the format of K67 (bivariate certificates
plus local bounds: M57, M59), once the plane is decided mod p, which no formulation has done yet in 3 GB (K63; X38's
stage-11 plane h0 = 3 is a cluster campaign). The evidence against such a group:
- diagonal weightings: none on CORE10 (M46 `gradings.py`, M51's checker, M60), on M48's core (`whom.py`), on M52's core
  (rank 9 of 10, the free direction a6v sits in one row), and on the raw 55-condition export with the parameters
  weighted (rank 27 of 27; `prior/rawblocks.txt`);
- linear actions on the parameters: M31's four degree-drop planes (h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0) are
  in general position, so only uniform scalings could preserve the stage-9 cover; uniform scaling by 2, 3, mu^2, mu^60
  changes the Frobenius pattern of the stage-9 fibre at two points mod 32003 while lambda = -1 (K55) keeps it
  (`prior/scaling.txt`; CLAIM, one prime);
- geometry: both continuous scalings of the vacuum system (x -> lambda x; B -> mu B with u -> u / mu) and the rotations
  are used up by the normal form (B0 = u0 = e_z, curvature 1); K55 is plausibly the discrete remnant (heuristic).
Not excluded: nonlinear actions on the parameter space, symmetries of the stage-10 ideal that ignore the stage
filtration, lifts defined only over extensions. None has a candidate. Do not search for a symmetry by computation; if
your own analysis produces a concrete candidate, test it (the Frobenius-pattern test of `prior/scaling.py` takes a
minute) and say what reduced statement it gives.

**Part 1: the source of U3 is a filtration of the per-stage linear problem** (`PRIOR_ART.md`, "What the first test
measured", items 3-4; `prior/stageblocks.txt`, `prior/minors.txt`; exact over Q, M31's raw export, qexp):
- at stage w the unknowns first appearing are a_(w-3), ni_(w-3), nr_(w-3), s_(w-4); CORE10 pivots a_(w-3),
  ni_(w-3), nr_(w-3) and s_(w-5) there;
- sorted by the axis exponent j of the row labels T[i,j,k], D[i,j,k] (axis e_y in M31's frame), the stage-w block is
  triangular: j = 0 D-rows carry a (const s0 g0^k) and ni (const g0^k (8m h0 + g0 + 8m s0), m = 1, 2, 3) with monomial
  2x2 minors const s0 g0^k; nr has const h0 g0^k on its own rows; s_(w-5) has const h0 g0^k on the j = 1 T-rows; the
  remaining rows hold no top unknown (the obstruction rows);
- one dependent column per stage, at w = 5..10: (w - 3) s0 [s_(w-4)] = 2 h0 [a_(w-3)] + s0 [ni_(w-3)] (the analogue of
  M63's invisible F8 = (2h+s) G - s SH, of M43's free s6v, of M48's k8v1 with coefficient 2h + s); s_(w-4) is pivoted
  one stage later, as s_(w-5), which matches M63's X0 = (2h+s) g(Im zeta^(n-1)) - s s(Re zeta^(n-1)), the F8 of the
  level below (third generation); its line-model pivot h0 g0^k against M63's h s suggests a normalisation by s (a lead,
  not checked);
- on the jet side (M40's model) the same structure is proved for stages 9-11 (facts 584ee5f0, f306189d): pivots
  8 s f_xxy (G), 8 (2h+s) psi_xxx (SH), -g n(n-1)(n-2) x^(n-3) (SB), -8 h k_xxy (K), (8/3) h s f_xxxy (X0);
- at s0 = 0 the a-columns vanish (the a-unknowns must then be pivoted in later rows with jet-dependent coefficients,
  where M52's non-units L and N17 sit) and the ni coefficients become g0^k (8h0 + g0), g0^k (16h0 + g0),
  g0^k (24h0 + g0): the first two are the guard line of (ii-a) (M52, K43) and the exceptional line of (ii-b) (K7,
  M54); 24h0 + g0 appears nowhere in the repository yet. At stage 5 the only condition D[0,0,1] has
  s1v-coefficient 16h0 + g0 + 8s0 (X37's "(16h + g) b1 = -g y2").
- I19 as first posed ("are CORE10's monomials products of s, g, h, hs?") is vacuous: every monomial in three variables
  is. The content is the exponent and the row of each pivot.

**Part 2.** K7 lists the cases (mod p). M40 `result.md` Sec. 5 counted its own sets (E_det a surface for (i), E_T a
curve for (i) and isolated points for (ii-a), E_q a curve) and found them as counted; the one (R_A) failure is
(1, 3, 39) mod 53 on the plane h = 1. M32: stage 9 of (i) is "5 equations in 5 unknowns" (the cover has degree 536).
M63: invariant cokernels 5, 5, 12 at stages 9, 10, 11 for h g s != 0, 6 on Omega_0 = 0 at s = 0, >= 6 at h = 0
(exact); I16 predicts 14 at general (non-invariant) axis jets (untested). K9: counts of conditions against unknowns
were wrong at least 8 times; rank on the stratum is what counts.

## What is wanted

Part 1 (U3), in this order of priority:
1. **The dictionary.** Identify M31's top unknowns (a_(w-3), ni_(w-3), nr_(w-3), s_(w-4), s_(w-5)) and rows (T/D[i,j,k])
   with M63's fibre directions (G, SH, SB, K, X0, F8) and rows (x^a y^b z^c) at each stage, including the
   parameter-dependent change of basis that makes the ni column monomial modulo the a column. Prove the per-stage block
   structure for all w (a hand argument from the symbol at an axis-type point, or exact identities at w = 5..11, with
   M63's referee engine `swarm/M63/review/ref_engine.py`, `ref_stages.py` as the independent jet-side engine).
2. **CORE10's 18 pivots predicted**: exponents (and constants if cheap) from the intrinsic block monomials and the
   fraction-free elimination order of M43 (`core10.log`), including the accumulated factor at stage 10 (e.g.
   a7v: 7927234560 h0^6 g0^3 s0^6). Then U3 is explained for CORE10 exactly, not by analogy.
3. **Predictions and tests.** Read M48's (AX0)(i) core and M52's (ii-a) core the same way. Predict from the block
   structure which non-monomial factors appear when a pivot column vanishes (s0 = 0: 8h0 + g0, 16h0 + g0, 24h0 + g0;
   M52's L and N17, where M63 already has nr2 N17 = const Omega_0; the (AX0) factor 2h + s), and test each prediction
   against the existing cores and exceptional sets. Is 24h0 + g0 = 0 special anywhere ((ii-a) or (ii-b) at stages
   9-10)?
4. **U6** (fact 383be15b: D[1,1,0] = h0 D[0,0,1], D[0,3,0] = (8h0 - g0) D[0,0,1]) from the same structure, e.g. by
   M63's translation-covariance identity (d along the axis of Psi = D Psi[xi], fact d23b8cb5) at stages 5-7: is every
   row without a top unknown at low stages forced to be a multiple of the stage-5 condition? **U7** (the factors
   2(h+2s), 12(h+2s), the constant 8/3, the meaning of F8) if the dictionary reaches it. A meaning for the dependent
   direction (is it the top-level part of an infinitesimal symmetry of the linearised problem?) would be worth more
   than another identity.
5. A short written statement of the symmetry question (above): what was excluded, by which argument, what remains.

Part 2 (U2), as far as it goes:
1. **A count model**: for every case of K7 and U2, the parameter dimension d, the stage-9 fibre structure, the number
   of extra conditions k at stage 9 on that stratum (from a chart, a target, or a rank drop of the block, e.g. h = 0,
   s = 0, 16h0 + g0 = 0), the predicted dimension of the stage-9 failure set and the predicted emptiness at stage 10 (or
   11 for pressure); a table with the observed sets next to the predictions. Derive k from the structure of Part 1
   where you can, instead of counting labels (K9).
2. Where an observed set is larger than predicted, that is hidden structure: say where. Where all agree, say exactly
   what U2 then is (an expected-dimension statement) and what it is not (the emptiness itself, which is the K63 / K71
   wall).
3. **I5** from the count: what failure-set dimension must a stage-9 criterion that uses only part of the stage-10
   obstruction have (M40's E_T is the instance); can one with a finite or empty failure set exist?
4. Optional out-of-sample test: I16's general-jet count (cokernel 14 at stage 10; drop the parity restriction in the
   referee engine) against K5 ((AXG_10): no pointwise statement at stage <= 9 at axis points without symmetry).

Coordination: X39's first test found that the obstruction tower at the crossing is generated by six functionals
through stage 15 (5 at stage 9, 1 new at stage 10; `swarm/X39/PRIOR_ART.md`), a candidate answer to U2 from the
other side. Read `swarm/X39/NOTES.md` now and then and build part 2 on it instead of duplicating it.
Not in this lane: I1 and I15 (axis-derivative tower; lane X39, briefed in parallel), the (ii-a) chart AN campaign
(M61), the (AX)(i) plane campaign (X38).

## What we learn

- If part 1 works: U3 and probably U6 are explained, CORE10's pivots follow from the jet structure, and the guard and
  split loci of (ii-a), (ii-b), (AX0) are predicted from it (useful for any plane closure: the special lines must be
  handled separately). It does not reduce a parameter: the monomials come from the linear top-level problem, and the
  three parameters interact in the nonlinear stage-9 core.
- If part 1 fails (a pivot exponent or a guard line does not follow from the block structure): the export has a second
  source of structure, which is then the object of interest; say exactly which pivot or line.
- If part 2 works: K7's "plan stage L+1" gets a reason and a rule for choosing the stage of new statements (Theorem B,
  (AXG), pressure); the remaining content of (i) is stated as a transversality (no excess intersection of five
  functions on the 3-dimensional cover).
- If part 2 fails (a set larger than counted): a concrete place where the problem has more structure than the count
  sees.

## Standards

- Evidence words of `rules/COMMON.md`. Exact identities over Q are preferred and cheap here (the raw export takes 30 s;
  the referee engine 2-5 s per stage). Statements on slices or at points are CLAIM and say so.
- A claim that would change a fact (e.g. "CORE10's pivots follow from ...") needs a second engine: qexp (M31) and the
  referee engine (`swarm/M63/review/`) share no code; e50 (M50) is a third exporter. K57: compare after harmonising
  labels.
- Each heuristic reading is labelled heuristic. Report failures as plainly as successes.
- Tool pitfalls: `knowledge/INDEX.md` (msolve inputs only through `qslib.msolve`; Singular stdin traps; `cleardenom`
  removes non-monomial content silently, K58).

## Required reading

- `PRIOR_ART.md` and `prior/*.txt` (this directory).
- `knowledge/INDEX.md`; entries K42, K55, K58, K59, K7, K9, K28, K63, K67, K71; `knowledge/attempts.md`, sections
  (AX)(i) and (AX)(ii-a).
- Facts (`swarm/sw facts show <id>`): 584ee5f0, f306189d, d23b8cb5, 73a41666 (CORE10), fc3ae9bc, 383be15b, a4731932,
  c6e4bc52, 73f54d5f.
- `rounds/R9/IDEAS.md`: U2, U3, U6, U7, I5, I16, I18, I19; `rounds/R10/IDEAS.md`: I8, I9.
- `swarm/M63/result.md` (Sec. 2-6, 9), `swarm/M63/REVIEW.md`, `swarm/M63/NOTES.md` (H0-H4); the engines
  `swarm/M63/review/ref_engine.py`, `ref_stages.py`.
- `swarm/M31/qexp.py` (header: the line model, its unknowns and rows); `rounds/R8/cluster_out/M43_CORE10/core10.log`
  (the 18 pivots in order); `swarm/M43/theorem.md` Sec. 2 and `REVIEW.md` Errors 1-2; `swarm/M48/REVIEW.md` verdict 1;
  `swarm/M52/result.md` Sec. 2 and O1-O3; `swarm/M40/result.md` Sec. 4.3, 5, 7; `swarm/M62/result.md` Sec. 10.

## Limits and stop

- Local only, 3 GB per run, one heavy process at a time. No F4 runs on planes, no new censuses beyond a few points
  needed to test a prediction (minutes), no cluster request unless a structural prediction can only be tested there
  (justify it against the user's ranking).
- Stop when both parts are explored as far as the structure carries, or when context runs low (rules/LANE.md, End).
  `result.md`: the dictionary and the pivot prediction (with evidence), the predictions and their tests, the count
  table, what failed, "What this says about the structure", new ideas and unexplained observations.
