# X214 single direct calculation

## pulse

Use pinned commit `1b83231455f5de2872ee406bb14c05ce09ae9add` with a private matching pressure cache. In the checkout root run

```sh
cd lean-pressure && lake build QS.Proofs.IndependentClockExclusionPulse
```

Request 2 cores, 96 GB, 1 hour (preemptable). Local SW_MEM_GB=5 through swarm/sw lean-pressure X214 with that same lake build succeeded on the dependency QS.Lib.IndependentClockExclusionPulse and exited 137 on the single closed check after 42 s. Calculation uses only existing rows and the kernel. No new trust assumptions.

Please return build log, exit, elapsed time and memory if available under `../out/X214/pulse/`. Success checks the fifth-order residual modulo scalars for companion 28. A false check means the explicit combination or the data convention needs correction. Resource exhaustion is unfinished. Working independently on the application to Series.moving.
