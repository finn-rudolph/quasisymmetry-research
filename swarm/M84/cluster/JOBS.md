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
| 11-23 18:23 | 30256470 M84-mplane-65521, 30256472 M84-mplane-65519 | SUB | master at plane size (prompted by cmp: master 4-6x faster on two lines, symbolic preprocessing about 20x): `bash swarm/M84/cluster/with_master.sh bash swarm/M84/cluster/pcap_job.sh P ../out/M84/mplane_P 300 168000` via shell_job.sbatch (gen.sh, l1 calibration, then l1 and the IIA10W plane with msolve master 0ae16f24, -G g2 -l 44 -m 300, i.e. M61's settings; 65521 = the 23 h / 111 GB reference, 65519 = open at 0.11.0); 16 cores, 380G, 2-00:00:00, mit_preemptable; checkout 9a3c8db |
| 11-23 18:35 | 30256263 M84-ckpt | NOTE | first segment on node1395 (Xeon Gold 6230, v3 build) from 18:24:57; images at 18:29:59 (1.21 GB) and 18:35:04 (1.91 GB), each written in about 2-4 s, none in the checkout; `scontrol requeue` at 18:35:27 (Restarts=1), then `scontrol update NodeList=node1392` (same node layout as node1395: 40 CPUs, 248000 MB) |
| 11-23 18:28 | 30255678 M84-cmp | NOTE | preempted at 18:28:14 on node1922 after 6 of 8 runs (requeued, restarts from scratch; segment output saved as cmp/slurm.out.seg0, stripped copy `swarm/M84/runs/cmp_seg0.txt`); restarted 18:42:55 on node5001 (Xeon Platinum 8580, spr build) |
| 11-23 18:42 | 30255679 M84-ckref | OUT | COMPLETED on node1292 (EPYC 7352, v3 build): `[1]` in 1634 s (27 min 14 s), peak RSS 4.2 GB; 52635 pairs reduced, 32940 to zero; symbolic preprocessing 27.9 %, linear algebra 45.2 % (-l 2) |
| 11-23 18:47 | 30256263 M84-ckpt | NOTE | still pending after the requeue (eligible 18:37:39, priority about 31k behind jobs at 370-416k); NodeList cleared and ExcNodeList set to every mit_preemptable node except node[1375-1394,1396-1398] (same layout as node1395), so the restore must land on another node of that type |
| 11-23 18:51 | 30256263 M84-ckpt | NOTE | restarted 18:51:07 on node1375 (Xeon Gold 6230, same CPU signature): `restore ckpt_msolve_...dmtcp (1.8G, written 18:35:04)`; the restored msolve continues its F4 rounds in the same log |
