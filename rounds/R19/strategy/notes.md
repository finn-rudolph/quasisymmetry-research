# S4 working notes (strategy between rounds 18 and 19)

Started 08:52 (date). Limit 11:52. Cores 0-3, 2 GB. Write only here.

## Read (in this order)

rules/COMMON.md; PROBLEM_STATEMENT.md (head); rounds/R18/aim.md; statements/N_closed_axis.md,
N_proof_nodes.md, T_level5.md, KNOWN_THEOREMS.md (Secs. 1-3, 6); swarm/M163/lane/result.md (all, 1071 l.);
swarm/M163/REVIEW.md (all); BRIEF_NOTES.md, BRIEF.md (head); rounds/R18/RESULTS.md, RESULTS_REVIEW.md;
rounds/R18/strategy/strategy.tex (all), notes.md; swarm/M153/result.md, scoping.tex (Secs. 0, 2, 3.4, 4, 5),
REVIEW.md (summary, open questions, next steps); rounds/R18/LANES.md (Next lanes); graph facts 4033d044, c398917b,
a6f912ca, 90f798f4, 30ee138c, bb93df15, 79b92cce, d5aef20e, 145cd31a, b3997828, 0e11e0c0, b400eeac, 0d12eb98,
5d4db2d5, 866bc8b6, cce31876, 58f63063.

## The three (T*) (checked myself from the graph)

1. N_proof_nodes l. 180-184: (T*) with the eight rows, stated at delta h_F != 0. Line 184 "At h_F = 0, (T*) is open"
   is stale: (T) at h_F = 0 [30ee138c] is proved (ACCEPTED, composition, M154 v3, X89 v6); [c398917b] covers complex
   data with k = K Kb not identically 0 at all constants, h_F = 0 included (X75 h_F = 0 classification, M137 verdict 2
   (B), ACCEPTED); [90f798f4] is at all constants over C. On U, k = 1/t != 0. So the eight-row (T*) holds on U at every
   delta != 0. Not a gap; a stale sentence.
2. [bb93df15] 9-row (T*) (rows 0-8 = R0, R1, R2 with D, D^2; no R3 = H04, no h_FFFF): open. Threefold half proved
   [cce31876]; surfaces in outline; curve leaves open (alt1_R1 over Q, alt2/alt3 in 9-row form; alt3 first exponent
   pivots m_FGG from an H row: "a real gap" in the 9-row version, M160 v8).
3. M163 referee's (T*): eight-row (T*) on U, all delta != 0, "proved". Correct, as a composition: (T) [a6f912ca]
   (parts a282cf5c, 30ee138c) + [c398917b] + [90f798f4]. It is not a proof independent of (T). It says nothing on
   K Kb Q Qb = 0 (k = 0 off the chart; one-sided Q = 0): open over C [4033d044 Left]. For (N) these strata do not
   arise (real data: K Kb = kappa^2 > 0, Q = 0 iff Qb = 0, Q = 0 on an arc -> [8af2d63b] at level 4).
   By M163 Thm A.2 the eight-row (T*) = four-row (T*) (R0..R3). So: 4-row (T*) proved; 3-row (T*) = 9-row (T*) open.

## Row sizes (my count; heuristic split on signs, matches README for the chart form)

jet form: R0 331, R1 840, R2 818, R3 2235, R4 2151, R5 2044, R6 2019, R7 2097 terms (12535 in all; R0-R3: 4224).
chart form: 768, 2902, 2895, 9424, 9382, 8720, 9409, 9443 (52943; R0-R3: 15989 = 30 %; R0-R2: 6565 = 12 %).
Theorem A removes R4-R7 from the trust base: 70 % of the chart-form rows, 1.0 MB of 1.3 MB.
Certificate dirs: M152/cert 396K, M164/cert 92K, M155 cert 1.6M (checker check.py 100 KB), M158 2.1M, X89 9.5M
(incl. outputs), M165 7.8M (incl. scratch).

## Main reading of M163 for (N)

- The proof of (T*) works only at ends (places over t = 0, velocity infinity, the radial point q, x = infinity for
  constant curvature). It never visits a zero of D except in the 3-line endgame (h_F = |a|^2 at a circle).
  M163's local theory (F, G) lives at zeros of D. So F, G do not touch the proof; a local-to-global proof would need
  F/G on every stratum of the Killing family (G: second-order numbers) PLUS the ends (an invariant variety need not
  meet Stat). Strictly more work.
- Theorem B is the generic-constants case by counting. The content of (T) for (N) is uniformity in the 14 constants;
  B leaves exactly that (E_0 uncomputed). (T0) would remove all of (T) but is a derivation-free statement STRONGER
  than (T) (a 2-dim component of Z need not be invariant), and a proof would again need a boundary analysis, now
  without D-regularity. Low prior.
- Count explains "why level 5" and "why dim >= 2": level 5 is where #constants = dim U - 1. Curves cannot be counted
  away at level 5; the curve half is one order more (tangency) and is done at t = 0.
- Theorem A, E: trust base. Only C3, W11 (in D), R0, R1, R2, R3 from the PDE; the H rows of level 5 except one scalar
  follow by (DI). Known in substance (M149 Thm 1, M145 (4), (16), H''), but A+E give the cleanest statement.
- Theorem C: "(T) = isolation/rigidity of nonconstant solutions"; with the curve half "(T*) = no solutions". Gives
  the narrative: rigidity (T) + rigid => algebraic => has a curvature pole => excluded (curves).
- Theorem G: guardrail. Any argument bounding Zariski tangent spaces of V(D^k R_i), including stationary points,
  fails (certified, h_F > 0; M149's helices A, B, C and [bf6c8cd9] show the same kind of data at h_F < 0, numerically
  and at Q = 0 exactly). Valuation arguments (radical) unaffected.

## Verdict (draft)

No major simplification in sight; one reformulation is ready (4-row (T*) as a rigidity statement for the profile
map's fibres, proved at ends). Next: a blueprint (one consolidated text, leanblueprint dependencies) + Lean pilots +
M1 with (T*) as axiom. Long shots with kill criteria: (T0) probe; level-5 first-power filter; 9-row (T*).

## Own tests (unrefereed; mine)

1. `symfibre.py` (sha256 5a52bdfc...661b), output `symfibre.txt` (sha256 31f90df1...874e), run
   `swarm/sw run S4 rounds/R19/strategy/symfibre.py 10 2` (7.8 s; seed 1 with 3 points: same).
   Question: on the parity-forced families (symmetric Killing points; non-stationary theta-fixed points of Z(kappa)),
   rank J <= 5; is Z(kappa) still a curve there? Method: tangent cone in ker J cap {Hess(l.N) = 0}, l the left
   kernel. Result: at all 20 points rank J = 5, quadratic form on the 2-dim kernel nonzero with det != 0, so local
   dimension 1 (tangent cone in two distinct lines). Zariski-open on irreducible families, so generic on both.
   Exact over Q. Consistent with (T0); weak evidence (degenerate strata and the polar locus untested).
   M163 Sec. 4 already notes the parity rank drop at symmetric Killing points and the second-order nondegeneracy at
   its resonant p* (3.7 Remark (b)); new here: generic on both families, including non-stationary theta-fixed points.
2. Hyperplane slice of Z(kappa) (started 09:18:41): Z(kappa) has a component of dim >= 2 iff Z cap H1 cap H2 is
   nonempty for generic hyperplanes H1, H2. M163's `work/zdim.py` (run read-only, TMPDIR in my scratchpad) with two
   fixed hyperplanes as extra equations, Singular mod 32003, saturated by tcd:
   (a) delta = 1, all other constants 0 (where M163's full dimension run did not finish in 2.5 min) -> slice_radial.txt;
   (b) control at random constants rand:1 -> slice_rand1.txt.
   NOT RESULTS: (a) killed for memory at about 09:39 (exit 143, over 1 GB; I had set SW_MEM_GB=1 per run);
   (b) Singular TIMEOUT after 1400 s. My two wait loops were broken (one waited for a "time" line that a killed run
   never writes; one used pgrep -f, which matches itself); the orchestrator stopped them. Lesson: wait on the
   command itself (run_in_background), not on pgrep -f.
3. Same slice with msolve (F4, -g 2, 4 threads, mod 65521), `slice_msolve.py`, at delta = 1, others 0, SW_MEM_GB=2,
   09:49:05-09:56:54 -> slice_msolve_radial.txt. NOT A RESULT: killed for memory above 2 GB (my share) after
   about 7.5 min. At delta = 1, others 0 the six numerators have 300-1895 terms, degrees 10-18.
   Conclusion for the plan: a generic Groebner basis of the slice does not fit in 2 GB; F3 needs the adapted
   elimination M163 suggests (R0 monic of degree 2 in eta; R3, DR1, DR2 monic of degree 3) and more memory.
   I stop here (about 30 min of my test budget used on the slice).

## Time log

08:52 start; 09:06 symfibre done; 09:10 strategy.tex first draft; 09:14-09:18 verification of every cited id and
number against the graph, M153, M159, M160, M163, S3 (fixes: af4f3f91 and 9075784b are open and off the route;
threefold+surface share is 34 of S3's 64 pp; X89's minors; calibration pilot is F1 = M147 Prop. 3; person-years 3-16;
E is proved for raw conditions, chart checked at n = 5, so no E.2 test needed; F3(i) was tried by M163 generically).

09:57 strategy.tex final (9 pp, builds with latexmk; 4 overfull boxes under 1 pt); follow-ups renamed FU1-FU6 to avoid the clash with the field steps (F1)-(F3). Handback.
