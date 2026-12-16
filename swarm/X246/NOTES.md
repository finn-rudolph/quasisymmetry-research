STATUS 13:59 | now: PAUSED for X246/roots 33295924 | since last: all local checks complete, register current | next: inspect unconditional roots and finalize

Assigned complex_elimination and real_elimination in lean-pressure/QS/Proofs/ClockCurveExclusionElimination.lean. See BRIEF. Worktree X246. The branch is X246 per worktree setup. No frozen changes.

The direct check of the combined window bounds (ClockRationalProjectionWindowChecks, 67s local elapsed) exceeded my cgroup, exit 137, one OOM kill. No math gap. Please wait for a pinned request with the actual coefficients, the same computation and a final polynomial comparison. I plan new generated data modules ClockRationalProjection* and will supply register rows in this directory for ORCH. Other algebra continues independently.

Use polynomial windows y=1/X at one pole and y=X/H at the other. The quadratic orbit is the equal-root chart with S=g(1-2v), H=4m+1 and D shifted by 3g. Only Q coefficients 2,3 (plus 4 for real), C 2,3 and real M 2,3,4 in the scaled polynomials are needed. For complex after the divided difference of Q2 gives D, the Q1 mean combination factors as (2Rgt-g-t)(45RHgt-6Rgt+6R+g+t+8). Each branch only needs four more equations, promising small unit certificates. Git index is read-only inside sandbox so committing named files via approved Git before sync.

## Cluster request X246/windows

Please run at 48790e56afa00fb81272091209bc59f5d2949057 with cached pressure dependencies, 2 cores (one Lean thread), 128 GiB, 90 minutes. From lean-pressure/ use

    LEAN_NUM_THREADS=1 lake build QS.Lib.ClockRationalProjectionWindowChecks

Check `#print axioms QS.ClockCurve.Rational.Projection.windowQ`, likewise windowC and windowM. No other modules needed. Preserve cache if successful for both projection roots. This includes the same direct calculation as c728256 (memory cap exceeded on bounds check), with actual final comparisons to polynomial hints. I am continuing the applications locally in separate modules. No mathematical issue identified.

Register row for ORCH in REGISTER.md.

13:34. New Complex data register row ready. Local Nonreal target built. Theorems Projection.nonreal (conditional FirstChecks), Projection.Nonreal.excludes, Projection.End.project all show only the standard axioms. Both sides of the factorization above admit degree-ten certificates in R,H,gt, using C5 difference, corrected Q1 difference, Q2 mean and corrected C4 difference. Multipliers inferred by modular pivot choice, solved exactly over Q and verified in Lean. No division by R, no c12 or I4 pivot. Window cluster job submitted per INBOX. Will attach window checks to both roots after testing both conditional applications.

## Cluster request X246/roots

Please use b83f103926f85a10c10283251111225c26ecf6eb, cache from 33291942, 2 cores (one Lean thread), 80 GiB and 90 minutes. From lean-pressure/ use

    LEAN_NUM_THREADS=1 lake build QS.Proofs.ClockCurveExclusionElimination

Check #print axioms on both QS.ClockCurve.Rational.complex_elimination and QS.ClockCurve.Rational.real_elimination. This includes the new QS.Data.ClockRationalProjectionWindowChecks, identical source code to the old Lib module. The old run 33291942 at 48790e5 took 15m16 with 35440596K MaxRSS, and all three windows passed with the standard axioms.

13:53. All six generated data/check modules under Data. REGISTER.md now has four additional draft rows for ORCH. Regeneration of all six files matches all digests. Both scalar obstruction checks including real w=0 and the main degree-29 certificate passed locally. No math gap. Full application source included, the last local check of the real chart normalization and application is still in the workstation queue. Please retain the build cache in case of any small elaboration fix. I will continue until the roots pass.

In the real chart use w=(n I₂/g+4v+8vm)/(4m). The pivot after eliminating δ=(1−2D)/g is v A+m B=0 with A=4v²−5v+w²−2w+2 and B=4vA−w². At w=0 use the degree-seven certificate with 4v²−5v+2=0 since v(4m+1) is a unit. Otherwise both A,B are units and seven minors yield the unit w⁶(v−1)⁶v⁴B². No split on the X152 pivot 4vm+v−m.

13:58. Local lake build QS.Lib.ClockRationalProjectionReal and QS.Lib.ClockRationalProjectionNonreal at b83f103 sources completed successfully (including both scalar checks). The final assembly in scratch/X246conditional.lean with windowQ, windowC and windowM as explicit premises also passed. All four scalar and projection lemmas Quad.excludes, Nonreal.excludes, real, nonreal have standard axioms only, as do both conditional roots. The original unconditional roots now await job 33295924. No further source changes planned.

## RESUME HERE

Pausing per ORCH 13:58 INBOX. No lane-owned processes left running. The orchestrator owns the outstanding cluster request X246/roots (33295924, revision b83f103, exact command and names above). All proof code is committed and there are no new or inherited open Lean obligations in the two applications as far as the completed checks establish. The final unconditional build and axioms are the only outstanding verification. The register is current through ORCH b780d35.

1. Read INBOX.md, BRIEF.md and the stripped output under swarm/X246/scratch/ for 33295924. Look for build success, rc=0, both unconditional roots QS.ClockCurve.Rational.complex_elimination and QS.ClockCurve.Rational.real_elimination with only propext, Classical.choice and Quot.sound, and the revision b83f103. The local proof assembly experiment used explicit window hypotheses and cannot replace this check. Do not retry the whole build on the 5 GB workstation. It needs about 34 GiB as measured on 33291942.
2. On success write swarm/X246/result.md with both targets, command, revision and axiom lists. No GAP, no changes to frozen statements proposed, no new or inherited unfinished lemmas if the two printouts pass. Include or copy the argument below. State this is internally checked, pending independent review. There is no package audit for this lane. Report the departure from X152 O explicitly. Check INBOX, update status, commit named files and use swarm/sw sync X246. In this sandbox git add/commit with approved git escalation succeeds where the sync helper alone can hit a read-only index. Verify a clean git status.
3. On failure inspect the first diagnostic. If due to resource or preemption, have ORCH reuse the cached build with the same target at the revision above. If an elaboration issue, correct it in the affected file and request the same target at the revised commit reusing cache. The six Data modules are generated and registered. Update both generator and digest handoff for ORCH if any need changes. The tested scratch/X246conditional.lean is optional local evidence, outside git. It mirrors the assigned proof file with the exact Bool tests supplied as explicit hypotheses. It is not read by any Lean source.

### Argument for the final report

## From substituted jets to polynomial coefficients

Start in `ClockRationalProjectionShape`. Use both ends of the angular chart for the nonreal argument. The local coordinates are y=1/X and y=X/H, the latter with g,t swapped and j=−i. On the orbit, `orbit_chart` gives the same data at the first end with t=g, S=g(1−2v), H=4m+1 and D replaced by D+3g. No additional reality property of the parameters enters either proof.

The coefficients of interest are at the low powers of y after clearing the denominators. U is the polynomial y² n² K, with constant term g or t. Transcendence of y proves U nonzero. `End.ctx` therefore has all the nonzero factors y,U,n needed for integer powers. `Exact.advance_flow` differentiates an exact numerator using the Euler derivation. Only after differentiation do `Fits`, `Approx` and `pull_zero` multiply the scaled terms modulo y⁵ for Q,M and y⁴ for C. The scale of each monomial is checked to have nonnegative powers and n exponent divisible by four. `End.project` uses transcendence again to read off zero coefficients of the actual substituted input. The windows are coefficients 2,3 in Q and C, plus Q coefficient 4 and M coefficients 2,3,4 on the orbit. These suffice even though most harmonics are discarded.

`Profiles` implements the shared profile relations. `ClockRationalProjectionWindowChecks` compares the actual normalized windows to the eight hints generated by `gen/clock_rational_projection.py` from the row data. `Change.Models.zero` transfers each vanishing to slots in a new chart after clearing a common denominator. Every later use of `derive` checks an integer polynomial identity with the earlier rows on one side, a nonzero constant, explicit units and the new row on the other. The generators choose square minors modulo a prime for the Macaulay solves, solve over the rationals, and emit the cleared integer products for kernel checking. Neither a modular rank nor a generator assertion is a premise in Lean.

## Nonreal calculation

`Nonreal.chart_model` clears the profile equations for nI₂ and pp by 36. The Q difference determines D with coefficient 81. After eliminating D, the second Q combination factors into

    (2Rgt−g−t)(45RHgt−6Rgt+6R+g+t+8).

In each branch eliminate g+t and take four symmetric combinations of the two ends, with the corrections removing the neighboring contribution from U. They are the C₅ difference, corrected Q₁ difference, Q₂ mean and corrected C₄ difference. The ideal contains 1 with degree-ten certificates in R,H,gt. The common cancellation is (gt)⁶(g−t). There is no division by R, no use of M and no pivot on c₁₂ or nI₄. See `Nonreal.excludes` and `gen/clock_rational_scalar.py`.

## Quadratic calculation

`Quad.chart_model` uses u=1/g, δ=u(1−2D), w=(u nI₂+4v+8vm)/(4m). The C rows eliminate c₁₂u² and nI₄u³ with constant pivots. A Q combination has coefficient v−1 on δ. Eliminating δ gives

    v A + m B = 0,    A=4v²−5v+w²−2w+2,    B=4vA−w².

This replaces the pivot 4vm+v−m in the original source. No value of that expression has been excluded. At w=0 the equation forces 4v²−5v+2=0 since v(4m+1) is a unit. The specialization and remaining Q,M equations have a degree-seven certificate for 1. On the complement, `Quad.patch` proves A and B nonzero from the pivot, v,m≠0 and w≠0. The remaining M cubics reduce modulo the Q quadratic in u with leading coefficient −(v−1)(24v−7). Eliminate m, simplify the linear rows, and include two products by u reduced modulo the quadratic. Seven minors of the resulting five linear equations in u generate w⁶(v−1)⁶v⁴B² in degree 29, a unit on this patch. See `Quad.projected`, `Quad.w_unit`, `Quad.excludes` and `gen/clock_rational_real.py`. The separate hypothesis a≠0 is unnecessary, as also follows from n,g≠0 and the defining formula for a.
