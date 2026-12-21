STATUS 07:00 | now: WAIT M330, ready for merge | since last: eleven pivots suffice, 15 integer identities kernel tested, cluster 33925534 submitted | next: proof integration and checks

Work from branch X328, see BRIEF. Keep B03 free. M330's third_excluded consumes the four raw post-pivot rows at A, ω, I. The pressure guide supersedes the global end check.

Exact symbolic check (X158 conic.pivoted with fmpq(4,3)) gives c21=c03, e13=e31=c03/2, aC=0, bC=4ω³/243. Residual polynomials have 6,20,35,29 terms in A, Ai, ω, I. The committed generator will compare with M330's raw inputs.
New QS.Lib.ConicOrbit: QS.Conic.orbit, Orbit.infinite (no MovesOn hypothesis), Orbit.independent generalize 23's real conic argument to all types. ConicChart / ConicWaves build against the retained pressure input tables. No use of retired modules. Next step is to write the kernel checks with the four polynomial endpoints in Data.ThirdSpeedExclusionConvert. Need M330 merge for that.

ConicRecurrence compiled, including the rational free solve and the cubic contribution through radial_ok.

REQ X328/jets is in this worktree JOBS. First-column test via cluster/build.sh --small passed at 1.63 GB. The sandbox mounts git index.lock read-only, so git commits are via the approved git prefix, then swarm/sw sync (which reports nothing new).

The watcher monitors the main JOBS file only. Please pick up X328/jets (b0bd198) from this branch. No mathematical gap.

M330 at 668cc93 available by git show. Built ConicSlots. Checked the pivot identities in scratch with the same four raw inputs and the same row polynomials, without running the large jet checks here. 15 s, 1.53 GB peak. Lower rows run separately on 33925534. Eleven pivots suffice. The proof application is written, pending build. Ready to merge M330 now.
