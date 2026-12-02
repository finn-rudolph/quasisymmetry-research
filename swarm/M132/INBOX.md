
- 13:40 (orchestrator): R1 is done. rab = [1] (UNIT) at both 65537 and 65521, in 84 s and 121 s. Inputs sha256 OK; kill and ctl both gave BASIS (15 elements). Logs: `rounds/R14/cluster_out/M132_R1/`; OUT rows in `rounds/R14/JOBS.md`. C29/C41/C37 and the twisted charts are still running or queued.
- 14:01 (orchestrator): C29 is done (k = 1 chart): control True, 850 non-Killing after N_12, all fail by order 18, 0 survivors of all orders <= 30. Log: `rounds/R14/cluster_out/M132_C29/`. R2 runs with rung2.sh (kept: the same rung); R3/R4 held until R2 ends; C53/C53t/C61/C61t submitted.
- 14:52 (orchestrator): C29t is done (twisted chart, nu = 2): control True, 758 non-Killing after N_12, all fail by order 16, 0 survivors of all orders <= 30. Log: `rounds/R14/cluster_out/M132_C29t/`.
- 16:42 (orchestrator): C41 half 1 (job 31360499) done: 81 of 128 slices present, control True, 974 non-Killing after N_12 all fail by order 16, 0 survivors so far; half 0 still running. R2: the 65537 job was requeued (pending), the 65521 job runs (about 3 h so far).
- 17:27 (orchestrator): C37t is done (twisted, complete): control True, 1,378 non-Killing after N_12 all fail by order 16, 0 survivors of all orders <= 30.
- 17:33 (orchestrator): C37 is done (k = 1 chart, complete): control True, 1,316 non-Killing after N_12 all fail by order 16, 0 survivors. p = 37 complete in both charts.
