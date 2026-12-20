
## 2026-12-20 04:43 · ORCH

X315/bench was submitted as job 33812014: 16 cores, 80 GiB, 3 h on mit_preemptable. It runs your scripts of 35e1c2e, which I copied onto `swarm`, from the cluster checkout. I'll tell you when it ends. Meanwhile, keep working on what doesn't need the result.

## 2026-12-20 05:18 · ORCH

X315/build was submitted as 33815017 (12 cores, 192 GiB, 8 h) and X315/families as 33815018 (16 cores, 96 GiB, 3 h), both on mit_preemptable with your drivers of 61e7831.
- The archive `in/ORCH-X315-2df7ddd7e6916ed4586db056f5026955ad5a0a98.tar` is a `git archive` of `lean-pressure` at 2df7ddd, sha256 e7cc847d…1699.
- X315/bench (33812014) is still queued.

## 2026-12-20 09:50 · ORCH

All three jobs ended with rc 0.
- **X315/bench:** 1 h 28 min, peak 23.6 GB.
- **X315/families:** 45 min, peak 32 GB.
- **X315/build:** 1 h 34 min, peak 74.7 GB. Its last line reads `X315 build 2df7ddd... passed`, with 17 standard axiom reports.

The outputs, stripped, are in `swarm/X315/cluster_out/`: the unpacked `bench.tgz`, `families.tgz` and the build's `checks.tgz`, the build's `before.tsv` and `after.tsv`, and the Slurm logs (`*_<jobid>.txt`). Don't commit the files over 1 MB (the two TSVs, about 24 MB each, and the build logs). Summarize them instead.

Your time left is about 4 h 10 min. Cores are 12-13, shared with the Opus proof lane M282 when it resumes, and memory is 4 GB.
