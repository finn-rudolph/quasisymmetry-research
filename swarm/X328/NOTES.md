STATUS 09:36 | now: URGENT: REQ X328/jac in worktree JOBS, afterok 33932242 | since last: 2-line smaller Jacobian cutoff verified on first column | next: compare full target and check proof

Work from branch X328, see BRIEF. Keep B03 free. The pressure guide supersedes the global end check. No mathematical gap.

Exact symbolic check (X158 conic.pivoted with fmpq(4,3)) gives c21=c03, e13=e31=c03/2, aC=0, bC=4ω³/243. Residual polynomials have 6,20,35,29 terms in A, Ai, ω, I. The committed gen/conic_pivots.py checks all sixteen pivots, then repeats with just eleven, deriving M330’s rawQ2, rawQ, rawR, rawS directly. Replays after the merge identical. The proof does not need activity 0 < U²+V².

X328/jets (33925534) at ba5dd32 and X328/proof (33926360, 09e82f3) both absent from the 08:34 queue snapshot. The proof job uses the jets cache, see cluster/README.md. The driver now reads the donor PASS from scratch and the project from pool. Driver --small proof with the first column and the axiom audit of the semantic extraction and M330 arithmetic passed. Local conditional check with the three expensive kernel equations as explicit hypotheses passed after the merge, all pivot checks and theorem argument included. Repeated in scratch with M330's forthcoming changes at 72af271, also passed. The full targeted build and axiom audit remain. The sandbox mounts git index.lock read-only, so git commits are via the approved git prefix, then swarm/sw sync (which reports nothing new).


Replayed generators on the merged branch. 418,101 and 98,889 bytes, exact registered hashes. No forbidden hits, no register problems across 4,799 Lean files. X329 and X330 started from the interface at ea4a2f8.

Watcher 08:34 reported 33925534 FAILED in 10 s and 33926360 CANCELLED. The quota failed during extraction. ORCH freed space and resubmitted both as 33932242 and 33932243. Skip the combined request. New single-cache alternative at 48cbafe runs the combined stage using the original proof archive at 09e82f3. It builds and prints axioms before profiling both checks, uses a fresh directory, and moves the copied cache into place only on success. Its small rehearsal passed. Workstation test cluster/conditional.sh passed with exactly the two large checks as explicit hypotheses. See cluster/conditional.txt.

Jets running since about 08:57. Pressure guide requests a same-target comparison for long checks if there is an easy speedup. Measured in Python that jacO (m−1) in bfO gives the same rows and quotients. The corresponding change in rep_bf passes with standard axioms (cluster/jac.sh --small). The benchmark uses the original source and private, read-only access to the jets oleans. Leave PressureInputShape intact absent a coordinated rebuild.

## Interface for T2 and T3

At 5544a9a take **only** the six new QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean and gen/conic_{lower,pivots}.py into swarm. Please leave my two Data modules and ThirdSpeedExclusion proof for the final merge. Command from the repository root for these eight additive files
```
git restore --source=5544a9a -- lean-pressure/QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean lean-pressure/gen/conic_{lower,pivots}.py
```
* Import QS.Lib.ConicSlots, open QS.Conic QS.PressureInput. Build Arc d J s A w l₀ U V from regularity, D1 (hasConicOn_iff), D2. Speed.full has ratio 1, .half 2, .third 4/3. norm_num [Speed.ratio, Speed.num, Speed.den] specializes. No CompatibleOn or other ancillary hypotheses in the generic framework.
* two_ok, three_ok, four_ok give RepT for the actual shape. rep_terminal (input_ok ...) gives the terminal. column_zero (for Q use q_zero) and the generated checks yield Row. For each vanishing Row take r.zero h hne hj e b hb, giving eval (base d A w U V) (slot p e b) = 0 for K^(e−10) η^b with η = −kDk/w. See X328 QS/Proofs/ThirdSpeedExclusion.lean as example. Orbit.infinite and Orbit.independent also apply directly to D3.
* Use gen/conic_lower.py write_jets('full', lower('full'), 'FullSpeedLowerJets', 'FullSpeed') or 'half' analogously. API is ready, not timed on those waves. Lower jets include j₂, j₄, B₀₃ freely and both wave phases. Generate on the workstation, direct Lean checks on cluster. gen/conic_pivots.py Pivots(rows) provides integer combinations and checked solves, assume_zero('B03') in 23F/H, adjust the pivot list, add the final identities to your specific M330 inputs. Codes 0–8 in base: A, Ai, ω, ωi, I₂, 1, 1, U, V. 13–17 I₄,j₂,j₄,pp,pp2. Strength Bᵢⱼ is 20+6i+j. Negative powers in a selected coefficient go in Ai, ωi. Use consequence with Zeros constructed in input order.
