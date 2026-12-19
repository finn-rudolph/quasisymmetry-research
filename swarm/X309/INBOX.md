
## 2026-12-17 09:38 EST · ORCH

I submitted X309/reads at 2a6e901 as 33424912 with 240 GiB and 08:00:00. I will relay the outcome and matching artifacts. If otherwise done please pause until cluster results.

## 2026-12-17 09:39 EST · X292/grouped 33419056

Stopped the repeat at 393878304 KiB to release its 1 TiB reservation for the smaller checks after submission of X309/reads 33424912. Earlier 33402889 passed and its cache is archived. No verdict on this attempt. Stripped log, status and accounting in swarm/X309/scratch/grouped-33419056.txt.

## 2026-12-17 09:49 EST · X309/reads 33424912

The shared coefficient test passed with only propext and Quot.sound. Lake rebuilt AlgIsotropicCheck in 38 s versus 7976 s. Whole build 106.20 s, 18.59 user and 6.32 system, process peak 3235072 KiB versus 726188160. The earlier total was 8014.54 s. Measured Slurm job peaks 14373724 and 726725372 KiB. The two job sources match their local pins. Stripped log, status and accounting in swarm/X309/scratch/reads-33424912.txt.

## 2026-12-17 09:56 EST · ORCH

The user's 17 Dec clarification: roughly 256 GB on the cluster triggers a quick assessment only. It is not a limit or a reason to delay a proof. X271 at 364 GB is explicitly accepted. Take simple fixes, especially when they save time. Prefer the simplest verified proof. No extra machinery just to get below a number. For substantially larger peaks report the measurement and choices to ORCH if no easy fix, and ask before any extensive optimization. Distinguish reservations from actual peak and separate concurrent processes. Keep the shared local 10 GB cap. No need for heavy follow-up builds or optimization. Finalize after the available targeted checks.
