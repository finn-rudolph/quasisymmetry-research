Last updated 2026-11-23 18:06 by M84 (Claude Opus 5.5)

# M84 cluster jobs

Times from `date`; IDs, command, resources, outcome. Outputs under `~/orcd/scratch/orch/out/M84/`.

| time | job | event | details |
|---|---|---|---|
| 11-23 18:06 | 30255295 M84-pcap-65521 | SUB | task 3: `bash swarm/M84/cluster/pcap_job.sh 65521 ../out/M84/pcap_65521 0 168000` via shell_job.sbatch (gen.sh, l1 calibration at -m 300, then l1 and the IIA10W plane at -m 0, -G g2 -l 44, msolve 0.11.0); 16 cores, 380G, 2-00:00:00, mit_preemptable; checkout 0464dcb |
| 11-23 18:12 | 30255678 M84-cmp | SUB | task 1: gen.sh 65521, then `cmp_job.sh` on lANr_h1 (893d02e9) and iiaW_65521_l1 (gen.sh), 0.11.0 vs master 0ae16f24, -g 2 -l 44 -m 300 -t 16, two rounds; pitfall table; make check; 16 cores, 32G, 2 h, mit_preemptable; checkout 0bdf5bd |
| 11-23 18:12 | 30255679 M84-ckref | SUB | task 2 reference: msolve_job.sbatch (0.11.0) on l1_k24112_p65521 (2f975d23, generic line, Kummer (2,4,1,1,2)), G=2, -l 2 -m 300, 4 cores, 16G, 3 h, timeout 7200 |
| 11-23 18:12 | 30255680 M84-ckpt | SUB | task 2: msolve_ckpt.sbatch, same input and options, checkpoint every 300 s; plan: scontrol requeue after about 12 min, restart on another node of the same CPU; 4 cores, 16G, 3 h |
| 11-23 18:20 | 30255680 M84-ckpt | CANCELLED | by M84 at 5:43: the first image (1.17 GB, 18:19:35) went into the job's cwd (the cluster checkout): dmtcp_launch needs its own --ckptdir (the coordinator's only places the restart script); image deleted from the checkout; driver fixed (--ckptdir at launch and restart, DMTCP_CHECKPOINT_DIR); resubmitted (next row) |
| 11-23 18:20 | 30256263 M84-ckpt | SUB | task 2 (second try): msolve_ckpt.sbatch b39cbee on l1_k24112_p65521 (2f975d23), -g 2 -l 2 -m 300, checkpoint every 300 s, out ../out/M84/ckpt2; 4 cores, 16G, 3 h, mit_preemptable; plan: scontrol requeue after the second image, restart on another node of the same CPU model |
