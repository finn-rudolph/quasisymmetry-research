Last updated 2026-11-26 23:18 by the prior-art check of M107 (Claude Opus 5.5)

M107 prior-art check: scripts and logs of the first test (PRIOR_ART.md Sec. 4). Mod 65521 unless said; msolve master
(the workstation's admitted build) and Singular 4.4.1; every computation through `swarm/sw run M107` on cores 4-7.
Unrefereed. Regenerable inputs live in swarm/M107/scratch/ (git-ignored).

Scripts (all take the core pickle written by core107.py or coreq107.py)
  core107.py    M48's model-J stage-10 core mod p (as swarm/M106/gen106.py builds it), as a pickle in M93's format
                (names k3v1 k3v3 k4v4 h s g1); prints per-row degrees and a content sha256 (4f1bafca... at 65521)
  coreq107.py   the same core OVER Q (j48 + X29's exporter in characteristic 0); heights, primes of the denominators,
                and a row-by-row comparison with the mod-p core (--check)
  edge107.py    a parameter edge (h, s or g1 -> 0 or -> infinity) on a line through a random point: least k with
                a^k in I, boundary dimension and minimal primes (adapted from swarm/M93/prior/pedge.py)
  face107.py    the core on a guard face or corner (parameters set to 0, the rest symbolic): unit or dimension
  unit107.py    one boundary unit with the parameters symbolic: --xinf W --chart C (jet infinity in P(1; W)) or
                --edge E (theta = a parameter, or a product of parameters for a corner, e.g. --edge h,s), plus
                theta^(k+1): msolve's DRL basis and whether theta^k reduces to 0 ((T1f) with D = 1); --write-only 1
                writes the input for a cluster run (adapted from swarm/M93/prior/unit3.py, unitedge.py)
  recon107.py   the same unit at 31-bit primes from the exact core, CRT and rational reconstruction until stable;
                --save writes the basis over Q
  verify107.py  exact check in Singular over Q of Lemma G'' (2e47fe33) for a saved basis: (G'0) monic and
                p-integral, (G'1) a Groebner basis, (G'2) the unit's generators (rebuilt from the exact core) reduce
                to 0, (G'3) the leading ideal mod p
  lineq107.py   route 2's price: Singular std of one line (or plane) of the exact core over Q or mod p
  rerun.sh      reruns the cheap measurements into runs/ (about 8 min)
  M93's wscan.py and binf.py (swarm/M93/prior/) are used unchanged for the fibre boundary.

Logs (runs/)
  core_65521.txt, coreQ.txt        T1 (rerun.sh)
  fibre_boundary.txt               T2 (wscan over {1..8}^3; binf for (5,1,4), (4,1,2), (4,1,1), (8,2,1))
  edges_point.txt                  T4
  faces.txt                        T5
  units_3par.txt                   T3, T6 (the units that fit 2 GB)
  xinf_unit_overQ.txt              T7 (reconstruction and the exact Lemma G'' check, 18 s)
  s_edge_overQ.txt                 T8 (reconstruction, 19 primes; the exact check appended when it ended)
  line_overQ.txt                   T9
  The unfinished runs (T6: h-edge, corners, unweighted units at 2 GB) are recorded in PRIOR_ART.md Sec. 4; their
  inputs for the cluster and their hashes in PRIOR_ART.md Sec. 7.
