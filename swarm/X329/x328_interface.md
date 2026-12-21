# X328's interface for T2 and T3 (copied by the orchestrator from X328's NOTES.md at 0601823, 21 Dec 07:05)

The six Lib modules and two generators named below are already on `swarm` (taken at 5544a9a). X328's own proof of 26C, `QS/Proofs/ThirdSpeedExclusion.lean` on branch X328, is the worked example; the orchestrator copies it here when it is ready.


At 5544a9a take **only** the six new QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean and gen/conic_{lower,pivots}.py into swarm. Please leave my two Data modules and ThirdSpeedExclusion proof for the final merge. Command from the repository root for these eight additive files
```
git restore --source=5544a9a -- lean-pressure/QS/Lib/Conic{Orbit,Chart,Waves,Recurrence,Columns,Slots}.lean lean-pressure/gen/conic_{lower,pivots}.py
```
* Import QS.Lib.ConicSlots, open QS.Conic QS.PressureInput. Build Arc d J s A w l₀ U V from regularity, D1 (hasConicOn_iff), D2. Speed.full has ratio 1, .half 2, .third 4/3. norm_num [Speed.ratio, Speed.num, Speed.den] specializes. No CompatibleOn or other ancillary hypotheses in the generic framework.
* two_ok, three_ok, four_ok give RepT for the actual shape. rep_terminal (input_ok ...) gives the terminal. column_zero (for Q use q_zero) and the generated checks yield Row. For each vanishing Row take r.zero h hne hj e b hb, giving eval (base d A w U V) (slot p e b) = 0 for K^(e−10) η^b with η = −kDk/w. See X328 QS/Proofs/ThirdSpeedExclusion.lean as example. Orbit.infinite and Orbit.independent also apply directly to D3.
* Use gen/conic_lower.py write_jets('full', lower('full'), 'FullSpeedLowerJets', 'FullSpeed') or 'half' analogously. API is ready, not timed on those waves. Lower jets include j₂, j₄, B₀₃ freely and both wave phases. Generate on the workstation, direct Lean checks on cluster. gen/conic_pivots.py Pivots(rows) provides integer combinations and checked solves, assume_zero('B03') in 23F/H, adjust the pivot list, add the final identities to your specific M330 inputs. Codes 0–8 in base: A, Ai, ω, ωi, I₂, 1, 1, U, V. 13–17 I₄,j₂,j₄,pp,pp2. Strength Bᵢⱼ is 20+6i+j. Negative powers in a selected coefficient go in Ai, ωi. Use consequence with Zeros constructed in input order.
