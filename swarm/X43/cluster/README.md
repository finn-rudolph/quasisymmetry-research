Last updated 2026-11-26 18:28 by X43

## PLANEBOUND

One independently schedulable job for each row and guard weight below. Phase 1, priority 1 at 65521. Each job computes the whole bivariate T1f contraction, including nonprincipal answers. Use msolve master, exact sparse -g 2 -l 2, followed by Singular. No checkpoint is needed. Each job gets 48 hours. The first 33 hours are for F4, up to 12 more for the contraction. Return stdout including every GEN, FAC, MEM and COUNT and the process exit status. Keep large bases in cluster scratch.

From the repository root with the project Python and OMP_WAIT_POLICY=PASSIVE, run the command below after replacing UNIT and W with the literal entries in the table and JOBSCR with a separate allocated directory for each job.

    python swarm/X43/cluster/job.py UNIT W JOBSCR --threads 16 --memory 340

| UNIT | W (separate jobs) | scope | request per job |
|---|---|---|---|
| nr2wt | 1, 4 | tau^4, whole chart | 16 cores, 380 GB |
| nr3wt | 1, 4 | tau^5, whole chart | 16 cores, 380 GB |
| a2vwt | 1, 4 | tau^4 at yn2=0 | 16 cores, 380 GB |
| vtP | 1, 4 | T W at T=W=0 | 16 cores, 380 GB |
| Z2 | 1, 4 | T at U=Y=0 | 16 cores, 380 GB |
| Z2P | 1, 4 | T U Y at T=U=Y=0 | 16 cores, 380 GB |
| Bs | 1, 4 | n, whole chart | 16 cores, 380 GB |
| Bn | 1 | n, whole chart | 16 cores, 380 GB |
| utP, rtP | 4 each | T U or T Z at the double corner | 16 cores, 380 GB |
| utT, vtT | 1, 4 each | T at U=0 or W=0 | 16 cores, 380 GB |

The companion weights can be cancelled after one complete answer for the identical contraction. Budgeting uses the line measurements in prior/results43.txt and M83/M85's cluster records. The bounds are allocations, not measured memory. Line vtP and nr2wt already exceed the workstation limit in multiple weightings. Hashes of the regenerated base and all inputs are in hashes.txt. The driver fails on a hash mismatch or an unfinished answer. A unit generator closes the listed modular T1f everywhere on its chart locus in R. Other generators give the exact exceptional ideal in the two base parameters (the common zero set). A zero ideal means no certificate of this order exists generically. None of these answers by itself tests characteristic-zero torsion. Local validation uses the rtT line control in work/contract.py and the small control detailed in NOTES.md.
