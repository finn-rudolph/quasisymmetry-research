# X214 single direct calculation

## pulse

Use pinned commit `1b83231455f5de2872ee406bb14c05ce09ae9add` with a private matching pressure cache. In the checkout root run

```sh
cd lean-pressure && lake build QS.Proofs.IndependentClockExclusionPulse
```

Request 2 cores, 96 GB, 1 hour (preemptable). Local SW_MEM_GB=5 through swarm/sw lean-pressure X214 with that same lake build succeeded on the dependency QS.Lib.IndependentClockExclusionPulse and exited 137 on the single closed check after 42 s. Calculation uses only existing rows and the kernel. No new trust assumptions.

Please return build log, exit, elapsed time and memory if available under `../out/X214/pulse/`. Success checks the fifth-order residual modulo scalars for companion 28. A false check means the explicit combination or the data convention needs correction. Resource exhaustion is unfinished. Working independently on the application to Series.moving.

## applied

Check the application of the successful 33144452 result at pinned commit `686cd7baf239c86766e68b6c5af3bfcd0ab6fe8a`. Please use a private copy of that job's project cache and let Lake check freshness. The direct proof file matches 1b83231 exactly. No package check. From the repository root in the matching private project run

```sh
cd lean-pressure
lake build QS.Proofs.IndependentClockExclusion QS.Proofs.IndependentClockExclusionGrowing
mkdir -p scratch
cat > scratch/Applied.lean <<'LEAN'
module
import QS.Proofs.IndependentClockExclusion
import QS.Proofs.IndependentClockExclusionGrowing
#print axioms QS.ClockExclusion.Series.Pulse.verified
#print axioms QS.ClockExclusion.Series.moving
#print axioms QS.ClockExclusion.Site.fast_jet
#print axioms QS.ClockExclusion.Site.Ordinary.impossible
#print axioms QS.IndependentClockExclusion.proof
LEAN
lake lean scratch/Applied.lean
```

Request 4 cores, 64 GB, 1 h preemptable. Return stripped build and axiom logs, exit and accounting under `../out/X214/applied/`. Expect only standard axioms on the first four, and **expected sorryAx on the main root** from five slow projections and 27. The main root must be reported separately. An unexpected axiom on an ordinary lemma needs investigation. A build or resource failure is unfinished. The same root built locally with only Pulse.verified admitted in the ordinary branch. No other changes in its dependency closure since that build. If the integrated revision will be tested first, its checks with the same roots suffice. Please keep the main JOBS rows on integration.
