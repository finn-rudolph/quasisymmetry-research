Last updated 2026-11-22 14:47 by the prior-art checker of M72 (Claude Opus 5.5)

M72 prior-art check: scripts and records of the first test (certificate sizes on one generic line). Everything mod
p = 2^31 - 1 unless said; one engine (M31's qexp -> M52's core -> M52's chart code); a probe, not evidence for the graph.

Scripts (copies of other lanes' tools; the change in each is named in its header):
- chart72.py   = swarm/M61/chart61.py (sha256 85a20c7b...) + `--json` (line system in swarm/M53/cert_line.py's format;
                 the inverse row zt*target - 1 is the last row, label 'inv'); ROOT one level deeper; scratch via $M72_SCR.
- chartq72.py  = chart72.py over Q (fmpq_mpoly; rows made primitive integral; core labels kept);
                 M72_E0=c4 forces the plane chart's split row (K59: at a point the size rule picks c0);
                 M72_NODEDUPE=1 keeps rows that are constant multiples of others (needed for point systems).
- cert72.py    = swarm/M53/cert_line.py (sha256 db6a6a17...): support prime 2^31 - 1 (not 2147483629) and
                 `support ... --ord ORD` (Singular ring ordering of the lift, e.g. 'wp(2,4,1,1,2,8)').
- padedeg72.py = swarm/X38/prior/padedeg.py, gcdD72.py = swarm/X38/prior/gcdD.py (unchanged), singrun.py = M53's.
- core72.py    = swarm/M52/core.py writing to $M72_SCR (stage 11 did not fit 3 GB: FLINT allocation failure at 121 s).
- heights72.py : exact canonical solution of the fixed-support system at one parameter point (height proxy).
- ptsing72.py  : Singular std of a line system at one t, with or without the inverse row.

Records: measurements.txt (all raw outputs: supports, structs, series, Pade degrees, gcds, heights, point tests);
D/ (the mod-p denominators D(t) on l1: D_<chart><z>_<order>.txt, first line "P <prime>", then the coefficients;
B = chart B with M52's inverse row, Bz / Nz = chart B / chart N rows without the inverse row).

Reproduce (from the repository root, cores 12-15, M72_SCR = a scratch directory; each step seconds to minutes):
  export M72_SCR=<scratch>; L=1234,567,891,2345
  python swarm/M72/prior/chart72.py --chart N --ratio 1 --p 2147483647 --line $L --outdir $M72_SCR --out l1_N --json $M72_SCR/l1_N.json
  (likewise --chart B, AN, A; the json has sha256 as in measurements.txt)
  cd swarm/M72/prior
  python cert72.py support $M72_SCR/l1_N.json $M72_SCR/l1_N.supp --ord 'wp(2,4,1,1,2,8)'     # 1767 unknowns, inverse unused
  python cert72.py struct  $M72_SCR/l1_N.json $M72_SCR/l1_N.supp $M72_SCR/l1_N.st --order degasc   # 1503 x 1503
  python cert72.py series  $M72_SCR/l1_N.json $M72_SCR/l1_N.st $M72_SCR/serN --primes 0:1 --N 6000 --seed 2   # 139 s
  cd ../../..; python swarm/M72/prior/padedeg72.py $M72_SCR/serN_2147483647.npz 12 --save D.txt          # deg D = 2648
  chart B: the same with --chart B and --ord 'wp(2,4,1,2,8)' (330 unknowns, 264 x 264, deg D 647; N = 3000 suffices).
  heights: M72_NODEDUPE=1 python swarm/M72/prior/chartq72.py --chart N --ratio 1 --line=3,0,5,0 --json P.json --out p
           (chart B: also M72_E0=c4), then heights72.py P.json <struct from l1> c0,c1,c3,c4,c5,c6,c8,c9,c10,c11,c13,
           c14,c15,c16,c18,c19,c20,c21,c22,c23,c24,c25,c26,inv
