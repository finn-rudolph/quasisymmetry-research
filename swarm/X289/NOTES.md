STATUS 05:13 | now: confirmed shared lock scheduling | since last: all source drafted at 8a71568 | next: fix local diagnostics and report shared pin

X290 Order and Jets installed at 2ff0607. Use the actual Q,C,M,N of Curve.four_rows, including both early pairs. Preliminary symbolic calculations using the packed inputs indicate this avoids C42 for the second residue and the steep case. For the latter, with tP tending to -m, 0<m<1/2, tx tending to 1, the determinant has nonzero factors (m-1)(2m-5)(2m-3)(2m-1)(4m-7)(8m²-28m+11). For the second residue it is proportional to m^10 (m+1)^4 in X152 notation. Expect to need C42 only for exponent 1 with vanishing quadrupole residue. No proposed changes to frozen statements.

**Cluster request.** For e026d4c please run the cached pressure build `lake build QS.Lib.ClockZeroPlaceJets`. This is a first syntax check of the weight and jet lemmas, including X290 imports at 81bd74a. Please return any errors. Local Lean still paused per INBOX. Sync cannot write the worktree index so I commit via the approved Git interface before each sync.

**Second cluster request.** Run the cached pressure build `lake build QS.Lib.ClockZeroPlaceInitialChecks` at 8b4437e. This one is independent of the jets run. It checks all initial faces of Q,C,M including two equalities with the top parts in the particular problem, and checks through loss four and on the open interval up to loss six for the signed residue tests. I continue with applications. No local builds yet.

**Third cluster request.** At c87260f please run `lake build QS.Lib.ClockZeroPlaceSteepChecks` in cached pressure. Uses Code and Loss at the initial pin but independent of all application proofs. Direct sign change and four-row evaluation, no certificate inputs beyond the actual rows. Please advise when local single-thread checks become available again, so I can iterate on any syntax errors. Still observing local hold.

Local hold still in force. Initial at 8b4437e may fail the two normQ checks. At 26ba65f I retained independent rates before specialization. Please return any errors in the first runs before requeuing. Current applications through ClockZeroPlaceResidue remain unchecked. This handles the nonzero residues outside b=1 by reducing to the old first/second indicial tests, then cutting B and I₂ and eliminating all three unknowns at loss six with the four full equations.

Use the retained jets cache for bf36b04 (build two targets in one invocation to also catch errors in dependencies, 4 cores, 48 GiB). The first error was one missing import. If initial checks return, please rerun that separate job also at bf36b04 for the independent rate change.

Independent target for direct checks of small residue, including full 120 C42 (2 cores, 256 GiB, 06:00:00). The only remaining C42 case after all reduced rows is the exponent m=1 in the opposing tilt, with A=206/13, D=103/13 and n²Z=19/52 in the internal normalization. Its checked comparison retains the first oscillator and both seventh derivative slots. No generated tables.

Last independent arithmetic target for now (2 cores, 256 GiB, 06:00:00). The new reduction uses Q3 + (20 D²Q2 - 56 S DQ2 - (40 n² + 48 j n Z + 12 S²) Q2)/K after B and I₂ vanish. Then three linear equations in the limit yield the same D = 1/16 at nonregular tilt in either oscillator system. Continuing with the residue applications. Please relay timing for local Lean availability when the combined audit allows it.

**Shared retry f9ddde5** supersedes all previous requests. The early diagnostics are a collision of Formula.x and Curve.x, now qualified throughout. All targets for ONE cached pressure build (256 GiB, 4 cores, 06:00:00) are

`lake build QS.Lib.ClockZeroPlaceInitialChecks QS.Lib.ClockZeroPlaceSteepChecks QS.Lib.ClockZeroPlaceSmallChecks QS.Lib.ClockZeroPlaceSlowChecks QS.Lib.ClockZeroPlaceBand QS.Lib.ClockZeroPlaceResidue QS.Lib.ClockZeroPlaceSmallOrder`

If possible please forward intermediate diagnostics. All prior pending jobs will hit the same error at Code, including SlowChecks (use f9ddde5 in place of 56510ae).

Acknowledged 05:12 scheduling change. Using LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X289 for a single targeted local check. The initial arithmetic gives false in all five calls of reads. I will dissect that locally on the six-term Q face before requesting more checks. The corrected SlowCode and SmallCode at 8a71568 have the proper order cones and free k/s amplitude, and both assigned lemmas are wired with no new sorries in source. No claim of verification yet.
