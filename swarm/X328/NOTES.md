STATUS 07:02 | now: FRAMEWORK READY at 5544a9a, WAIT M330 | since last: all six library modules compiled | next: conditional application test, cluster jets pending

Work from branch X328, see BRIEF. Keep B03 free. M330's third_excluded consumes the four raw post-pivot rows at A, ω, I. The pressure guide supersedes the global end check.

Exact symbolic check (X158 conic.pivoted with fmpq(4,3)) gives c21=c03, e13=e31=c03/2, aC=0, bC=4ω³/243. Residual polynomials have 6,20,35,29 terms in A, Ai, ω, I. The committed generator will compare with M330's raw inputs.
New QS.Lib.ConicOrbit: QS.Conic.orbit, Orbit.infinite (no MovesOn hypothesis), Orbit.independent generalize 23's real conic argument to all types. ConicChart / ConicWaves build against the retained pressure input tables. No use of retired modules. Next step is to write the kernel checks with the four polynomial endpoints in Data.ThirdSpeedExclusionConvert. Need M330 merge for that.

ConicRecurrence compiled, including the rational free solve and the cubic contribution through radial_ok.

REQ X328/jets is in this worktree JOBS. First-column test via cluster/build.sh --small passed at 1.63 GB. The sandbox mounts git index.lock read-only, so git commits are via the approved git prefix, then swarm/sw sync (which reports nothing new).

The watcher monitors the main JOBS file only. Please pick up X328/jets (b0bd198) from this branch. No mathematical gap.

M330 at 668cc93 available by git show. Built ConicSlots. Checked the pivot identities in scratch with the same four raw inputs and the same row polynomials, without running the large jet checks here. 15 s, 1.53 GB peak. Lower rows run separately on 33925534. Eleven pivots suffice. The proof application is written, pending build. Ready to merge M330 now.

## Interface for T2 and T3

At 5544a9a take **only** the six new QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean and gen/conic_{lower,pivots}.py into swarm. Please leave my two Data modules and ThirdSpeedExclusion proof for the final merge. Command from the repository root for these eight additive files
```
git restore --source=5544a9a -- lean-pressure/QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean lean-pressure/gen/conic_{lower,pivots}.py
```
* Import QS.Lib.ConicSlots, open QS.Conic QS.PressureInput. Build Arc d J s A w l₀ U V from regularity, D1 (hasConicOn_iff), D2. Speed.full has ratio 1, .half 2, .third 4/3. norm_num [Speed.ratio, Speed.num, Speed.den] specializes. No CompatibleOn or other ancillary hypotheses in the generic framework.
* two_ok, three_ok, four_ok give RepT for the actual shape. rep_terminal (input_ok ...) gives the terminal. column_zero (for Q use q_zero) and the generated checks yield Row. For each vanishing Row take r.zero h hne hj e b hb, giving eval (base d A w U V) (slot p e b) = 0 for K^(e−10) η^b with η = −kDk/w. See X328 QS/Proofs/ThirdSpeedExclusion.lean as example. Orbit.infinite and Orbit.independent also apply directly to D3.
* Use gen/conic_lower.py write_jets('full', lower('full'), 'FullSpeedLowerJets', 'FullSpeed') or 'half' analogously. API is ready, not timed on those waves. Lower jets include j₂, j₄, B₀₃ freely and both wave phases. Generate on the workstation, direct Lean checks on cluster. gen/conic_pivots.py Pivots(rows) provides integer combinations and checked solves, assume_zero('B03') in 23F/H, adjust the pivot list, add the final identities to your specific M330 inputs. Codes 0–8 in base: A, Ai, ω, ωi, I₂, 1, 1, U, V. 13–17 I₄,j₂,j₄,pp,pp2. Strength Bᵢⱼ is 20+6i+j. Negative powers in a selected coefficient go in Ai, ωi. Use consequence with Zeros constructed in input order.
