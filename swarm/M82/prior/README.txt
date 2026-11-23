Last updated 2026-11-23 18:07 by the prior-art checker of M82 (Claude Opus 5.5)

M82 prior-art check: the certificate-degree gate of the (ii-a) first target at stage 11 (chart N, M72's line l1).
Everything mod p = 2^31 - 1, one engine (M31's qexp -> M52's core builder -> M52/M61/M72's chart code -> M53's
fixed-support certificate tool); sizes, not evidence for the graph. Cores 4-7; every process under a 3 GB cap (the two
stage-12 core builds and the stage-11 core over Q: 6 GB).

Scripts (copies of other lanes' tools; the change in each is named in its header):
- run.sh        : runs a script on cores 4-7 under ulimit -v (as swarm/sw run). NOT usable for the FLINT core builds:
                  the stage-11 core died twice with "FLINT exception: Unable to allocate memory" at 0.8 GB (3 GB cap)
                  and 1.3 GB (6 GB cap) RESIDENT; its address space reaches 8.6 GB (VSZ) at 1.9 GB RSS.
- run_cg.sh     : the same with a cgroup cap on RESIDENT memory (systemd-run --user --scope -p MemoryMax=..G,
                  MemorySwapMax=0). All runs below used it.
- core_modp82.py = swarm/M52/prior/core_iia_modp.py (sha256 f4e70b85...), output into $M82_SCR (stage-L core mod p).
- core82q.py    = swarm/M72/prior/core72.py (= swarm/M52/core.py), output into $M82_SCR (stage-L core over Q).
- core_modp82s.py = core_modp82.py with gc.collect() + malloc_trim(0) after every elimination and the JSON streamed
                  one polynomial at a time (stage 12: 521 s, 3.6 GB peak; core_modp82.py was OOM-killed at 6 GB).
- chart82.py    = swarm/M72/prior/chart72.py; the JSON records the core's sha256 and the stage (chart72 wrote a
                  constant prefix). chartq82.py = swarm/M72/prior/chartq72.py with the same two changes.
- padedeg82.py  = swarm/M72/prior/padedeg72.py with X38's projection bug fixed (X38 REVIEW verdict 3): three
                  independent random projections and their lcm (and, with --const, the old constant projection).
- cmpcores82.py : the stage-L rows of the core over Q reduced mod p against the mod-p core, row by row.
- gcd3_82.py    : gcd mod p of several D(t) on a line; its roots read as guards or as lines g0 = c h0.
- Unchanged, called by path: swarm/M72/prior/cert72.py (support / struct / series), swarm/M72/prior/heights72.py.

Built cores (git-ignored, regenerable): swarm/M82/scratch/
  e828b64a8942f832a22aaf0353a7924d6f342090c0f251952e98f50d13292d95  core_iia_L11_p2147483647_allow.json (core_modp82.py 11)
  f8e500cfffd9cca6259b2e8a711b2e019a3e7febef70f41fb2914ed7d9bb56d1  core_iia_L11_nr2_top_allow.json (core82q.py 11 nr2, over Q)
  f9a08cb958ec32e6926a23da32aee7e1c9bbbb0b490b3fa414f4a6e4baaa158f  core_iia_L12_p2147483647_allow.json (core_modp82s.py 12)
  61ed873c178bc3ec89274f384d9d56bad58300b0eef3872f59d0a676e9491ced  l1_N11.json (chart N, stage 11, line l1)

Records: measurements.txt (raw outputs), D/ (the mod-p denominators D(t): first line "P <prime>", then the
coefficients; N10 = stage 10, N11 = stage 11, N12 = stage 12; w<digits> = the lift weights; l1 = (1234 + 567t, 891 + 2345t), l2 = (-713 + 1999t, 4021 - 877t)).

Reproduce (repository root; S = a scratch directory; each step seconds to a few minutes):
  export M82_SCR=$S; P=2147483647
  MEM_GB=3 swarm/M82/prior/run_cg.sh swarm/M82/prior/core_modp82.py 11 $P          # 110 s, 1.93 GB RSS; sha256 e828b64a...
  MEM_GB=6 swarm/M82/prior/run_cg.sh swarm/M82/prior/core82q.py 11 nr2              # over Q: 198 s, 2.23 GB RSS (run at 6, fits 3)
  MEM_GB=6 swarm/M82/prior/run_cg.sh swarm/M82/prior/core_modp82s.py 12 $P       # 521 s, 3.6 GB peak; sha256 f9a08cb9...
  MEM_GB=3 swarm/M82/prior/run_cg.sh swarm/M82/prior/cmpcores82.py $S/core_iia_L11_nr2_top_allow.json $S/core_iia_L11_p${P}_allow.json 11
  swarm/M82/prior/run_cg.sh swarm/M82/prior/chart82.py --core $S/core_iia_L11_p${P}_allow.json --stage 11 --chart N \
      --ratio 1 --p $P --line 1234,567,891,2345 --outdir $S --out l1_N11 --json $S/l1_N11.json   # sha256 61ed873c...
  swarm/M82/prior/run_cg.sh swarm/M72/prior/cert72.py support $S/l1_N11.json $S/w.supp --ord 'wp(2,4,4,1,2,2,8)'
  swarm/M82/prior/run_cg.sh swarm/M72/prior/cert72.py struct  $S/l1_N11.json $S/w.supp $S/w.st --order degasc
  swarm/M82/prior/run_cg.sh swarm/M72/prior/cert72.py series  $S/l1_N11.json $S/w.st $S/ser --primes 0:1 --N 6000 --seed 2
  swarm/M82/prior/run_cg.sh swarm/M82/prior/padedeg82.py $S/ser_$P.npz 12 --save D.txt                        # 1672
  Stage 10 (baseline): chart82.py with the default core (swarm/M52/work/core_iia_L10_nr2_top_allow.json, f45b0a4a)
      and --stage 10; weights wp(2,4,1,2,2,8) (2638) or wp(2,4,1,1,2,8) (2648, M72's).
  Heights: M72_NODEDUPE=1 chartq82.py --core $S/core_iia_L11_nr2_top_allow.json --stage 11 --chart N --ratio 1
      --line=3,0,5,0 --json $S/pq.json --out pq; then heights72.py $S/pq.json <struct from l1> \
      c0,c1,c3,...,c55 (all but c2, c7, c12, c30),inv
