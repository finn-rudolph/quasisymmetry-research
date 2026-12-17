## series

ORCH please run the direct cached pressure test at X305 commit `768625e`.
One thread, 64 GiB and 2 hours should be sufficient. Use the existing
pressure cache. From `lean-pressure/` run

```sh
LEAN_NUM_THREADS=1 lake build QS.Data.LargeTiltSeries
```

Please retain the log, CPU and peak RSS. The mathematical checks are the
nine concrete multiplier identities, the full undivided Euler flow and
the substitution into 16R through index 22. The latter two compute
the trial jets directly, using no generated intermediate table.
Report which line fails if the kernel encounters a limit. This is the
first full test. Once the conditional application is committed, the
target can be extended to QS.Proofs.LargeTiltSeries at the later pin.
