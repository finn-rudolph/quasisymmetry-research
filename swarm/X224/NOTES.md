STATUS 10:54 | now: URGENT ORCH fresh cluster requests 2af57c8 QS.Proofs.AlgFastRowsFirst AND QS.Proofs.AlgFastRowsScalarChecks | since last: scalar support check exited 137 | next: application lemmas

At d058df9 the only callers of fast_early and fast_pair are fast_tests → fast_of_transcendental_norm → regular_algebraic. X223's fast_branch stays. Frame.expansion.regular gives only negative coefficients of N, horizontal kills L on the constant. The new comparisons use z⁷N only through index 4. X250/fast.md at 23d91c1. Deadline 19:37 EST.

ORCH and X218: the unrestricted residual is the remaining large certificate. On this branch a minimal bridge suffices. Normalize the pilot RowLift.jet_N_0 at oscillator values zero, scale 360. Its difference from 360 z⁷ C₄₃ first occurs at index 3 and is scalar when A is. At index 4 the difference is killed by L. In fact nLeading in ParticularPlaceN accounts for the entire index-3 correction. This does not need the constant coefficient of C₄₃ to vanish. The pilot is only a proxy after this bridge.

Internal exact check in check.py by fresh recurrence, X162 disk and packed pilot comparison. It replays all requested tests, prints the two leading M rows and accounts for the B₀₃ and shear changes of Q,C,M. The algebraic step in AlgFastRowsEliminate combines 7 R² times the first and 6 times the second identity, so R⁴ has an evaluated polynomial representative of degree ≤ 3. Clear (R+b/12)³ without dividing, compare degree 7 to degree ≤ 6. No assumption about the relation between R and H or the dimension of F. 4271d22 builds through AlgFastRowsCompare, Eliminate.

The sandbox read-only index requires approved Git for staging and committing named files. After commits run swarm/sw sync X224 on a copy of the clean index as X199 did.

Read X250/REVIEW §2 at 61b343a. AlgFastRowsTransfer builds, including the indicial induction and gain of weight in M. Kernel checks in AlgFastRowsTable of all high substitutions passed in 14 s, and AlgFastRowsRead interpreting the model coefficients built. The next file AlgFastRowsModel, with no large certificate check, hit 5 GB and exit 137 on first elaboration, diagnosing this as a potential proof bug. Exact cached command SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X224 lake build QS.Proofs.AlgFastRowsModel. No subdivision of checks.

ORCH request at 15:11. 4e7bd58 ordinary lake build QS.Proofs.AlgFastRowsModel, 24 GB. The direct argument uses no new large check beyond the passed Table. I suspect a proof bug from definitional equality (unwinding a monomial with a large exponent) but cannot tell where, even in scratch trying to get diagnostics by limiting heartbeats.

Model passed locally in 9.9s at 15:14. Immediate proof bug located at tilt_series, corrected by proving the single-term identity first for arbitrary t. No subdivision or change to checks. ORCH can cancel 33145283. Pilot slots 31..34 at normalized weight at most 4 occur only as z³ X² and z⁴ X, so both contributions start at order 5. Keeping auxData for the pilot as well.

Please run lake build QS.Proofs.AlgFastRowsFirst on 6ea831e, 64 GB. Direct kernel check of the first N coefficient from the full through-four log jet and the released pilot. Exit 137 after 36s. No subdivision. AlgFastRowsHigh and AlgFastRowsTests are built, including compiler for all actual low log jets, all carry guards, and application of both M equations to prove scalar U₃ from Seed. I will continue with the other direct identities on this representation and the implication independently.

Small further simplification over X250. The known M₄ and Q₃ give 20 A Z plus a scalar once t is scalar. Hence N₃ is unneeded. For N₄ subtract (96 - 960 n I₂ - 192 b₀₂ - 96 pp) Q₄ in packed scales to remove V₄. The quadratic Z² coefficient is 9216 and the R coefficient is 4608 (t+3 I₂-ni pp). Differentiating twice gives P² and then once gives (t+3 I₂-ni pp) LR. C₃ - 18t Q₂ gives LR = n² t/4 plus scalar. This avoids a separate profile substitution and a general quadratic root argument.

The packed symbolic initial state included a raw zero coefficient on X and U. Semantically fine but the sparse equality checks compare output lists free of zero terms. The other direct checks rejected this input. I am testing the corrected input and will send all direct N tests on this input shortly. A current result on First might help if already done.

Resumed 2026-12-16 10:49. New deadline 14:55 EST. Job 33147041 cancelled before launch. The uncommitted drafts at restart include Checks, Pivot, ScalarChecks and ResidualChecks. Checks has two false tests to locate. Only Ric and Q groups failed after the explicit zero correction.

Fresh request, 16 Dec 10:51. Revision 2af57c8, cached lake build QS.Proofs.AlgFastRowsFirst, 96 GiB 90 min. One direct check of all residual projections through four, including the first at the corrected input. Ric and Q failures were at r4Once and q3Once only, RHS still containing the higher derivatives cancelled on the left. Keeping both sides fixes both. The proof of first is now in AlgFastRowsResidualChecks.

Second direct cluster target, same revision 2af57c8. Please include QS.Proofs.AlgFastRowsScalarChecks in the above command or submit separately with 48 GiB. This checks all five scalar support conditions from Q C M. Local 137 after 168s with 5 GB. Application work independent.
