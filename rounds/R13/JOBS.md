# Round 13: cluster requests and jobs

Append only. Rows: `| time | request | event | job IDs | details |`; events REQ (a lane, via `swarm/sw ask`), SUB, OUT,
NOTE (orchestrator); times from `date '+%m-%d %H:%M'` or `swarm/ORCH/cluster_out.py`, which also copies the stripped
logs cited as evidence into `rounds/R<n>/cluster_out/<lane>_<request>/`. Request names are `<lane>/<request>`, the
request itself is the section `<request>` of `swarm/<lane>/cluster/README.md`. Rules: `rules/CLUSTER.md`. Jobs
submitted in earlier rounds: `rounds/R1-R7/JOBS.md`, `rounds/R<k>/JOBS.md` (their outcomes are logged here when they
report).

| time | request | event | job IDs | details |
|---|---|---|---|---|
| 11-28 21:02 | - | NOTE | - | Round 13 log opened. Jobs of earlier rounds still running: none (squeue at 11-28 21:02) |
| 11-28 22:48 | - | NOTE | - | Cluster checkout cleaned: 82 tracked data files (JSON, Singular inputs and outputs of M48, X34, X36, X41; no code) had been rewritten by those lanes' jobs, so the checkout was `+dirty` at every job start since at least 25 Nov (rounds/R13/LESSONS.md). Saved to ../out/ORCH/dirty_checkout_20261128/ (tracked.patch, files.tar.gz, files.txt, head.txt) and `git stash` (stash@{0}); checkout pulled to 1b7150c, status clean. Check before every submission: swarm/ORCH/HOWTO.md, Cluster step 2 |
| 11-29 12:01 | M120/H0CERT | REQ | - | exact cofactor certificate for kappa^11 s^5 r2 in the degree-18 piece of the line ideal b = 0 (34184 x 34184 Dixon solve, 16 cores, 160 GB, 24 h): part (a), h0 = 0, every g0 != 0 (swarm/M120/cluster/README.md) |
| 11-29 12:07 | M120/H0CERT | SUB | 30963876 | swarm/M120/cluster/README.md H0CERT as requested (maccert.py degree 18, certcheck.py, sha256); mit_preemptable, 16 cores, 160G, 24 h; from a pinned worktree ../mhd_m120_h0cert at dfe606a (the lane is developing its code; a restart runs the pinned commit); out ../out/M120/H0CERT |
| 11-29 12:13 | M120/UNIVPURE | REQ | - | mod p probe: universal ideal (kappa, b, g free) at pure degrees 18 and 19: the forms phi(kappa, b, g) with phi r2 in the ideal, and the size of an exact certificate: prices part (b) (swarm/M120/cluster/README.md) |
| 11-29 12:16 | M120/UNIVPURE | SUB | 30964529 | swarm/M120/cluster/README.md UNIVPURE as requested (univ_probe.py at D = 18 and 19 in parallel, each Singular capped at 300 GB; expected 5-50 GB per step); mit_preemptable, 4 cores, 380G, 48 h; from a pinned worktree ../mhd_m120_univpure at 939a729; out ../out/M120/UNIVPURE |
| 11-29 12:26 | M120/LINEPURE | REQ | - | mod p probe: pure degree of the first target on the lines b = g and b = -g/4 at degrees 19-21 (prices exact line certificates for part (b)) (swarm/M120/cluster/README.md) |
| 11-29 12:31 | M120/LINEPURE | SUB | 30965684 | swarm/M120/cluster/README.md LINEPURE as requested (univ_probe.py --line 1:1 and -1:4 at D = 19, 20, 21, six Singular processes capped at 60 GB each); mit_preemptable, 8 cores, 380G, 48 h; from a pinned worktree ../mhd_m120_linepure at 5b12581 (contains the --line=$L fix f46776c); out ../out/M120/LINEPURE |
| 11-29 13:00 | M120/UNIVPURE2 | REQ | - | mod p probe: universal ideal at pure degrees 20 and 21 (forms phi with phi r2 in the ideal; leading monomials kept for a certificate job): decides whether part (b) has a universal certificate within reach (swarm/M120/cluster/README.md) |
