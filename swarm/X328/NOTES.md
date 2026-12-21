STATUS 10:08 | now: 26C proved, result.md ready | since last: Jacobian comparison passed, 623 s vs about 1110 s type checking | next: independent proof review

Work from branch X328, see BRIEF. Keep B03 free. The pressure guide supersedes the global end check. No mathematical gap.

Exact symbolic check (X158 conic.pivoted with fmpq(4,3)) gives c21=c03, e13=e31=c03/2, aC=0, bC=4ω³/243. Residual polynomials have 6,20,35,29 terms in A, Ai, ω, I. The committed gen/conic_pivots.py checks all sixteen pivots, then repeats with just eleven, deriving M330’s rawQ2, rawQ, rawR, rawS directly. Replays after the merge identical. The proof does not need activity 0 < U²+V².

Job 33932242 built and checked ThirdSpeedLowerJets in 1,407 s, 99,758,080 KiB peak, followed by a profile replay in 1,124 s. Job 33932243 passed the cached build including the proof and its axiom audit. Both use the sources committed at 09e82f3 (the jets files are identical at ba5dd32). M330 at 668cc93 supplies the arithmetic. Its newer revision at 72af271 also passed a scratch test with the three expensive checks as hypotheses. The sandbox mounts git index.lock read-only, so git commits use the approved git prefix, then swarm/sw sync (which reports nothing new).

Replayed generators on the merged branch. 418,101 and 98,889 bytes, exact registered hashes. No forbidden hits, no register problems across 4,799 Lean files. X329 and X330 started from the interface at ea4a2f8.

Watcher 08:34 reported 33925534 FAILED in 10 s and 33926360 CANCELLED. The quota failed during extraction. ORCH freed space and resubmitted both as 33932242 and 33932243. Skip the combined request. New single-cache alternative at 48cbafe runs the combined stage using the original proof archive at 09e82f3. It builds and prints axioms before profiling both checks, uses a fresh directory, and moves the copied cache into place only on success. Its small rehearsal passed. Workstation test cluster/conditional.sh passed with exactly the two large checks as explicit hypotheses. See cluster/conditional.txt.

Pressure guide requests a same-target comparison for long checks if there is an easy speedup. Measured in Python that jacO (m−1) in bfO gives the same rows and quotients. The corresponding change in rep_bf passes with standard axioms (cluster/jac.sh --small). The benchmark uses the original source and private, read-only access to the jets oleans. Leave PressureInputShape intact absent a coordinated rebuild.

Job 33935235 passed. See result.md for the profile comparison. The optional patch cluster/jac.patch is tested in scratch. I recommend it for a coordinated rebuild. On merging, keep the main JOBS log (requests already handled), the latest reviewed M330 chain and the two new X328 register rows.

## Interface for T2 and T3

The six new QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean and gen/conic_{lower,pivots}.py were imported into swarm at ea4a2f8.

* Import QS.Lib.ConicSlots, open QS.Conic QS.PressureInput. Build Arc d J s A w l₀ U V from regularity, D1 (hasConicOn_iff), D2. Speed.full has ratio 1, .half 2, .third 4/3. norm_num [Speed.ratio, Speed.num, Speed.den] specializes. No CompatibleOn or other ancillary hypotheses in the generic framework.
* two_ok, three_ok, four_ok give RepT for the actual shape. rep_terminal (input_ok ...) gives the terminal. column_zero (for Q use q_zero) and the generated checks yield Row. For each vanishing Row take r.zero h hne hj e b hb, giving eval (base d A w U V) (slot p e b) = 0 for K^(e−10) η^b with η = −kDk/w. See X328 QS/Proofs/ThirdSpeedExclusion.lean as example. Orbit.infinite and Orbit.independent also apply directly to D3.
* Use gen/conic_lower.py write_jets('full', lower('full'), 'FullSpeedLowerJets', 'FullSpeed') or 'half' analogously. Lower jets include j₂, j₄, B₀₃ freely and both wave phases. Generate on the workstation, direct Lean checks on cluster. gen/conic_pivots.py Pivots(rows) provides integer combinations and checked solves, assume_zero('B03') in 23F/H, adjust the pivot list, add the final identities to your specific M330 inputs. Codes 0–8 in base are A, Ai, ω, ωi, I₂, 1, 1, U, V. 13–17 I₄,j₂,j₄,pp,pp2. Strength Bᵢⱼ is 20+6i+j. Negative powers in a selected coefficient go in Ai, ωi. Use consequence with Zeros constructed in input order.
