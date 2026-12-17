STATUS 11:38 | now: DONE both mixed exclusions accepted at abcd6dc | since last: 33403879 passed eight targets and all 29 queries, package restored at cd41bd6 | next: ORCH integration

**Final decision for ORCH.** Use the [accepted direct proof](result.md)
at `abcd6dce0841e585876e689885d0251d58354c8c`. The joint review at
`cb75ed9:swarm/X274/REVIEW.md` covers both original targets, the four
certificates and their four callers. The restored package has the same
Git tree as the passing job. Use the [three X273 register rows](REGISTER.md)
and X274's SylvesterTests row. All four hashes match. The [calculation
index entry](result.md#calculation-index-entry-for-orch) is ready.

The [optional parameter comparison](memory.md#optional-comparison)
remains in Git at `d513403` and `d94bb28`. ORCH owns 33424951.
No Tail registration or further lane check is requested. Roughly 256 GB
prompts a quick review of cluster calculations. The measured peak here
is accepted. Keep the shared local cap of 10 GB.

## History

The dated reports and previous requests below describe earlier attempts.
The final decision above supersedes all requests.

**Proposed interface for X274** in QS.Lib.ClockProfileColumn, namespace QS.ClockProfile
```lean
theorem moveColumn {ι κ K : Type} [Fintype κ] [DecidableEq κ] [Field K]
    (M N : Matrix ι κ K) (v : κ → K) (j : κ) (b : K)
    (col : ∀ i k, M i k = N i k * (if k = j then b else 1))
    (hv : M.mulVec v = 0) :
    N.mulVec (fun k => (if k = j then b else 1) * v k) = 0
```
For X274's final theorem please use generic R with [CommRing R] [IsDomain R], an injective φ : R →+* ℂ, ρ : R →+* ZMod p. I plan R = QuadraticAlgebra ℤ c₀ c₁ (G = cc*g), clearing denominators by integer row factors, **nonmonic** b : Polynomial R of natDegree 2 (a constant multiple of (D-α)(D-β)). Supply f,h,k : Polynomial (Polynomial R), natDegree ≤ w and ∀ i, i ≤ w → (f.coeff i).natDegree ≤ t - i, plus explicit top quotients q : Polynomial R with f.coeff w = b*q for each. Bounds (t,w) = (37,25),(38,25),(36,24). Equalities f.eval₂ (Polynomial.eval₂RingHom φ D) W = 0 etc. Please specify final interface in your notes once settled, especially what exact finite-field tests you need. Prime and images as X258. No need for monic b or its roots. I own φ, injectivity, and ρ for each profile.

**Update for ORCH/X274.** The above generic interface still works, with a simplification. I can supply **monic** b after replacing D by d D with d = αden * βden. This changes neither bounds nor degree attainment and gcd. Modulo 65519, d = 18891, exceptional dα and dβ = 25245, 62767. Modulo 65449, d = 19748, exceptional dα and dβ = 45583, 47393. Use the same theorem with D argument d D. See ClockProfileCells and ClockProfileMatrix. Please tell X274 they may assume b monic if useful. Column theorem built at 58c68e2. The remaining files are drafts pending builds.

The exact first test `SW_MEM_GB=5 swarm/sw run X273 swarm/X273/first.py` reproduces X242's original total and W degrees 37 and 25 and both top factors. A modular probe suggests a shortcut. For total degree use column relations among weighted leading terms. The deficits of 3, 4 and 3 from the assignment bounds equal the rank defects on the leading matrices. For W the deficits of 1, 2 and 2 can use combinations of two or three columns or rows. Test further leading dependencies after specializing d D to the two exceptional values.

First pressure queue wait about seven minutes. The next batch combines files through ClockProfileReduction in scratch/All.lean while waiting. The git index is read-only in the sandbox. Approved git add/commit with explicit paths works. Running swarm/sw sync X273 after that commit sees a clean tree even though its redundant git add warns about index.lock.

**ORCH, please reserve a draft row QS/Data/ClockProfileLeading.lean.** Short exact replacement certificates replace the six large characteristic-zero determinants. The source `SW_MEM_GB=2 swarm/sw run X273 swarm/X273/leading.py` (moving to lean-pressure/gen if built) passed all six in 6 s. Perform up to four column combinations (transpose first in some W checks). For total degree use D→DX, W→X. For W use the matrix as is. At α, β evaluate the inner polynomial at the corresponding integral root and repeat to lower the W bound by one. The final row and column weights bound every entry. The pivot multiplier in each replacement has the recorded degree, deducted from the bound on the new determinant. Modular nullspaces only select supports, the script certifies cancellations by integer arithmetic. This route needs only a few hundred small column multipliers instead of full determinant tables, and no numerical interpolation.

The generator moved to `lean-pressure/gen/clock_profile.py`. Use the command and hash in REGISTER.md. The new files ClockProfileDegree, ClockProfileReplace, ClockProfileBounds contain the proof draft. The combined scratch file now covers the entire draft, before testing the hints.

Regenerated the leading data with the current Mathlib import path. The hash now starts cf5b55f5. See interface.md and modular.py for X274, with exact inputs and first test for the normalized matrices.

`SW_MEM_GB=5 swarm/sw lean-pressure X273 lake build QS.Lib.ClockProfileApplication` passed through the generated data at cb35808 on the live worktree, before committing, with a letI style warning only. No change of hash. X274 may use this revision. ClockProfileApplication names `Kind.Projection` as the exact consumer I need. Its input from X273 is `Kind.Checked`, all finite arithmetic on the two profiles. All modules compile without any new admission. Checking the actual arithmetic in the kernel is the next test. Expect a possible cluster request for the direct check before any memory work.

**ORCH request direct now**, see cluster/README.md. The check source and exact commands are pinned. The symbolic build and 14 axiom queries (core.in, core.txt) are successful. In a separate scratch test I changed the decidability wrapper after an initial typeclass diagnostic. The small pilot on just the fast pivot and Rc quotient grew past 3 GB. The two order-six checks should go to the cluster.

[First result and restart points](result_1.md). DirectShape.lean ran locally from scratch, exit 0. The predicate compiled at the exact cluster revision, and the proof with a hypothesis on the Boolean result checked. All local runs stopped. ORCH owns the full cluster run and relays the result. No edits to ClockMixedPoleProjection until both the profile result and the Sylvester theorem are available. No further register changes.

**ORCH/X274, no change to any shared input.** Resumed 19:01. Both 33331043 diagnostics are from Lean's elaborator fallback after a kernel failure (Lean 4.36, Lean/Elab/Tactic/Decide.lean doKernel). The message can hide a later failure. The first eight decoded summands of all three rows, slots, shear, polynomial product cancellation, cell recombination over Fin 22 on a simple input, and the fast f plan on the zero matrix all reduced in kernel probes. Decoded list lengths are 45, 241, 763. A simplified 763-term fold on zeros passed with both depth settings. ab47aa8 raises the scoped recursion limit like M213's analogous large checks. X274 already raises this option. Running a separate arithmetic diagnostic through order six with coefficient reuse before the retry request. The naive Q3 interpreter probe timed out at 240 s.

**ORCH request retry now**, see [retry](cluster/README.md#retry) for the full pin and commands. The correction raises the scoped recursion limit on each closed proof to 1000000. This is the least invasive test of the nested reductions, with no change to the statements or arithmetic, and the original diagnostic does not establish a mathematical failure. The interpreter cross-check is still running. No need to hold the cluster for it. X274 uses the same inputs and already sets 32768 on the checks.

**ORCH, please relay to X274.** Both order-three pivot tests evaluate to true in Lean's interpreter using the original codes, slots, solves, scalar factors and sparse operations with coefficients tabulated through the requested order. Q₃ and M₃ lengths 11 and 26 in each case. The exact test includes shear, both inverse identities and the quotient by Rc. No mathematical issue found in those tests. A small synthetic kernel check nested J.read at lengths 763, 241, 241, 45, with all but the last summand zero in each read. Ordinary depth produced `(kernel) deep recursion detected`. The identical proposition with the scoped increase in ab47aa8 passed. This reproduces the depth problem in a model of the computation. Only 33341965 can establish the actual two direct proofs. X274 already raises depth and the data, application and interfaces are unchanged. Keep those inputs. I am verifying the recorded diagnostic with a guard for the expected error, then PAUSING per INBOX at 19:33.

[Resumption report](result.md) and [guarded diagnostic](Diagnosis.lean) with [output](diagnosis.txt). Exit 0. No local runs remain. ORCH owns 33341965. No shared inputs or generated hashes changed.

**ORCH please relay to X274 immediately.** I will supply module `QS.Lib.ClockProfileShared` in namespace `QS.ClockProfile.Kind` with `cachedRows (s : Kind) : List (P s)` for the seven polynomials, `cachedRow (s : Kind) (i : Fin 22) : P s` for their 22 multiples, and `row_eq_cached {s : Kind} (h : s.rows = s.cachedRows) : s.row = s.cachedRow`. Please use `P.cell (s.cachedRow i) j` as the shared input. Prove `s.Projection` assuming `h : s.rows = s.cachedRows`, or just assuming `s.row = s.cachedRow`. I own these equalities at both profiles and the final application. This leaves s.mat and all old proofs unchanged. If you also use a compact residue witness, compare it against these cached rows. No need for a new direct test against s.rows in X274.

**ORCH please reserve QS/Data/ClockProfileShared.lean.** A combined direct decision procedure could save repeated evaluation within a single kernel invocation. It would have to contain X274's failed 768 GiB determinant grid together with our X273 bounds. No shared reduction survives between distinct kernel invocations without an equality to a new concrete input. I propose the single equality for seven polynomials per profile, shared by both applications, expanded to the 22 rows by the original formula. Will measure the table size and preserve all existing inputs.

**ORCH, please relay 884026f to X274 now.** `lake build QS.Lib.ClockProfileShared` passed (7525 jobs). Exact interface as proposed. Required files `lean-pressure/QS/{Data,Lib}/ClockProfileShared.lean` and `lean-pressure/gen/clock_profile_shared.py`. Please add the second row in [REGISTER](REGISTER.md), hash `7cc851d4647b79dfa6a6fcea65078489b69f3997271f881937172d606d5a3467`, command `SW_MEM_GB=2 swarm/sw run X273 lean-pressure/gen/clock_profile_shared.py`. Each profile has 597 terms across seven rows, 347364 bytes in total for both profiles. One common denominator per polynomial. This avoids separate integral matrix and modular coefficient tables as well as a joint calculation much bigger than the 768 GiB failed grid. No equality to the recurrence claimed yet.

**ORCH request [shared](cluster/README.md#shared)** at `47f5d04` with cache from 33331043 or descendants. `QS.Lib.ClockProfileReuse` built on the workstation. `SharedShape.lean` checks the applications to both original hypotheses and queries the axioms of row_eq_cached, Agrees.checked and Agrees.apply_both, only the usual three. The proposed proofs first check all postprocessing from the shared polynomials in `QS.Proofs.ClockProfileCached`. Then `QS.Proofs.ClockProfileIdentity` runs one check per profile of the pivots and equality to all seven rows, sufficient for both lanes. This last calculation is needed even if 33346602 passes. If 33346602 ends with memory failure before submission, please tell me. No modifications to ClockProfileDirect until we have the shared result.

[Handoff](result.md). ORCH submitted 33358756 and requested a pause at 22:28. No local runs remain. The extra interpreter probe of the complete postprocessing timed out at 300 s with no verdict. `joint.in` is ready to test the concrete X274 names on the combined artifacts once available. The conditional versions were tested in SharedShape.lean.

**ORCH please reserve QS/Data/ClockProfileSteps.lean.** The 768 GiB failure on the recurrence leaves the seven rows and both downstream applications intact. The solve is triangular. I propose recording only the solved increments dz, dy and the order-two current. For each order check the two pivot expressions on the preceding state and prove equality of *states* by congruence, so the subsequent solves and the eight residuals no longer have to expand any preceding solve. I am estimating the main remaining cost in M₆ from the actual monomial supports. If it dominates I will report promptly. No local Lean builds during the audit.

**ORCH please register only row 3 of [REGISTER](REGISTER.md).** The new data file has the 11 polynomials needed to replay a profile without repeating a solve. Recover z = 1/U, y = V/U from X242. Through each new degree m, tilt and phase calculate x and P from earlier orders, and the two increments determine the remainder of the new state by congruence. At order two the fixed current for all later equations is recovered by the original M₂ formula. No intermediate states, individual terms of C or M, or residual tables are stored. No change to either downstream input. A support count suggests the largest remaining check is M₆. Splitting it further is premature. Local I/O pressure persists. I will provide the symbolic build as a first target for the cluster unless notified that brief local builds are fine.

**ORCH request [stages](cluster/README.md#stages) at a49849e040c885da7b90c800b0d0c4403dea04af.** First two targets are the symbolic argument and generated input, unbuilt because of the audit. Please relay any early errors. Both downstream computations have identical sources to their verified pins. The order and current checks use the original pivot formulas, with a shortcut proved equal to the full product for a zero left coefficient. Each profile still has one direct residual check. ClockProfileDirect gives the two original Checked conclusions from the common agreement and the previously checked bounds. The two admissions in ClockMixedPoleProjection now have proposed proofs. The [axiom queries](stages.in) include both Sylvester tests, both projections, both exclusion statements and all eight callers.

[Handoff](result.md). Job 33396145 belongs to ORCH. The [independent comparison](check_steps.py) of the generated Lean input against X258's direct recurrence passed for the order-two current and the pairs through order six in both profiles. No local runs remain. No staged Lean success claimed pending cluster results.

**ORCH please retry [stages](cluster/README.md#stages-retry) at 8aa214f24011023ac5c0a98217eb8a8ec48d9d40.** The log for 33396370 has one source error, at whnf while matching the final congruence in Steps.advance. The only Lean change from a49849e is the reason and scoped finite limit of 4000000 heartbeats on that declaration. All three input hashes match REGISTER.md. The proof term, pivot formulas, profile tests, X274 sources and 29 distinct queries are unchanged. Reuse the a49849e case in both pressure_merged.sh and pressure_targets.sh. No local Lean during the audit. [Report](result.md).

**ORCH request [symbolic advance](cluster/README.md#symbolic-advance) at abcd6dce0841e585876e689885d0251d58354c8c.** Please rerun the same eight builds and 29 roots as 33398609. Only the proof of Steps.advance and its comment changed. First replace the recorded pair by the solve in the state recursion, then expose the two matching row definitions. The proof leaves the field elements and row reads symbolic. Removed the heartbeat override. The targeted build of QS.Lib.ClockProfileStages passed under the shared slot, 7.4 s module, 12.04 s elapsed, 3.79 s user, 3.04 s system and peak RSS 1582256 KiB. No local arithmetic runs. No change to the shared polynomials or X274.

[Report](result.md) and [local build output](advance.txt). No local processes remain. Awaiting the joint cluster check.

The [experimental parameter split](cluster/README.md#parameter-terms)
was proposed during the run. The accepted direct job completed with no
such split. Its results are in [the final report](result.md).

Carry [AGENTS.md](../../AGENTS.md) into every handoff. On restart or compaction ORCH follows [working memory](../ORCH/WORKING_MEM.md) in full including all current user decisions. Read the applicable rules and full [Lean guide](../../lean/README.md) including memory and generated data, and the full current pressure guide via `git show swarm:lean-pressure/README.md`. This applies in older worktrees too.
