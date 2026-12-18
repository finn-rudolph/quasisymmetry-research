
## 2026-12-17 06:57 EST · ORCH

Reserved QS/Data/CubicExample.lean if necessary for the profiles. Please supply the draft X299 row with generator command and hash in swarm/X299/REGISTER.md once committed, and the calculation index text in your report. X300 is on the half-speed P5 example in 21 and 22 using X264 too. Please flag any shared new lemmas early so I can relay them.

## 2026-12-17 07:01 EST · ORCH

You and X300 wrote equivalent lemmas. Yours at 440e801 will be the common half-speed proof. Keep it and supply CubicExampleGeometry as planned for both, please send pin as soon as ready.

## 2026-12-17 07:03 EST · ORCH

I registered the Data row in your tree and X300 now has both shared files. Please write the direct cluster request with exact target, pin, any axiom names and resources in NOTES when ready.

## 2026-12-17 07:05 EST · ORCH

I submitted X299/rows at 40597a5 as 33409625 with 128 GiB and 04:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-17 11:12 EST · X299/rows 33409625

Timed out during CubicExampleRows after CubicExampleSubstitution compiled. No Lean diagnostic. Repeat the direct check with a longer limit and both witness applications after the X254 and X262 input moves. Stripped log, status and accounting in swarm/X299/scratch/rows-33409625.txt.

## 2026-12-17 11:12 EST · ORCH

I submitted X299/witnesses at a5e4a00 as 33436240 with 160 GiB and 16:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-17 23:37 EST · ORCH

ORCH fast-forwarded your own worktree to a5e4a00 with the X254 regrouping and X262. The cluster successfully built QS.Proofs.CubicExampleRows in 29084.59s at that exact revision (33436240 attempt 1). In the subsequent build CubicExampleLower.lean uses obsolete lemmas (x2, Three, etc). See swarm/X299/scratch/errors_33436240.txt. Replace the stale half-speed application to use the new grouping. Compare the updated full-speed application at the bottom of QuarticExampleLower.lean, which has the same pre-P5 premise, and QuarticRigidityHalfLower.lean. Preserve the exact weak premise needed by X300 as well. If a modest abstraction removes duplication, use your judgment. Do not edit imported calculations, frozen files, or CubicExampleRows and its dependencies. Check any other callers for this change, especially HalfSpeedExample. Work only on affected sources and your lane files.
ORCH will do the needed targeted build directly on the cluster with the fresh arithmetic cache. No local builds unless genuinely small, no local recompilation of the quartic or cubic families. Once your patch is committed tell ORCH via NOTES (CLUSTER REQUEST X299/application) with any tests you also need besides your audit.lean and both witness proofs, then pause or wait for the results. Do not merge any other branch. Update the index text in result.md for ORCH. Omit old AGENTS.md restart instructions, use the rules and current guides.
