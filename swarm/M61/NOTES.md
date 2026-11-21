Last updated 2026-11-21 09:46 by M61 (Claude Opus 5.5)

# M61 notes

Status: step 1 nearly done (planted control and chart B on g0 = 6 running, `step1b.sh`); then step 3a (generic line
l1 at 65521 + three order variants, `step3a.sh`), chained in scratch `chain1.sh` (09:45-).

## Setup
- Generator `chart61.py` (copy of `prior/chart61.py`, ROOT fixed, default scratch dir `$M61_SCR` or
  `/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61L`; full sha256 printed).
- Runner `run61.py` (qslib run_msolve; RSS/F4-row sampler every 15 s into `<log>.rss`; `--keep swarm/M61/runs` copies
  log and RSS trace as .txt: `runs/log_<tag>.txt`, `runs/rss_<tag>.txt`; first line of each log = sha256 + RUN json).
- Split check `lcheck.py` (K59): line chart's E0 and L' vs the plane chart's L' restricted (fault-injected: both faults
  caught).
- `gen_x37.py`: copy of `swarm/X37/generate.py` (cache dir = scratch; `--kummer` option). Reads
  `swarm/M31/runs/iia_L10.json` (sha256 589e1d85...).
- Core: `swarm/M52/work/core_iia_L10_nr2_top_allow.json` sha256 f45b0a4a... (checked 09:30).

## Done (step 1)
- 09:28 Hash identity, no weights, 65521: plane AN fbc9658e2de35788..., plane B 2de6f2d2c236abf8..., line h0=1 AN
  4bf14a952ed566f2... = IIA10 inputs (M52 REVIEW verdict 3). exact (hash identity).
- 09:30 Weighted inputs identical to the prior art's (h0=1 (2,4,1,1,2) at 65521 893d02e9..., 65519 bb67d967...;
  g0=6 (2,5,1,1,2) at 65521 042cb63e...); g0=6 at 65519: 2557eb61...
- 09:30 vdim control at (3,5), plane chart AN stage-9 rows with --at, -l 2: 338; (2,4,1,1,2): 5408 = 16 x 338;
  (2,5,1,1,2): 6760 = 20 x 338. `runs/log_ctrl35_s9AN_*.txt`.
- 09:33 Weighted chart AN on h0 = 1, (2,4,1,1,2), -t 2 -l 44 -m 300: `[1]` at 65521 (109.7 s, 920 MB) and 65519
  (110.8 s, 920 MB); weighted F4 degree 17. `runs/log_lANr_h1_k24112_p*.txt`. CLAIM (reproduces prior art).
- 09:40 Split check (`runs/charts_split.txt`, lcheck): E0 = c4 and L'(line chart) = plane L' restricted for charts AN
  and B on h0=1, g0=6, l1=(1234+567t, 891+2345t), l2=(31415+9265t, 35897+9323t), at 65521 and 65519. exact (mod p
  polynomial identity).
- 09:38 Weighted chart AN on g0 = 6, (2,5,1,1,2), -t 2 -l 44 -m 300, 65521: `[1]` in 322.1 s, 2492 MB, weighted
  degree 21 (= prior art). `runs/log_lANr_g6_k25112_p65521.txt`. 65519: `[1]` in 330.0 s, 2492 MB, identical F4
  profile (40148 pairs reduced, largest matrix 115004 x 118983 at degree 21). `runs/log_lANr_g6_k25112_p65519.txt`.
  CLAIM (two primes). With chart B on g0 = 6 (M52: `[1]` at both primes; rerun in step1b) and the same E0 and L'
  (lcheck): the first target on g0 = 6, h0 (8h0 + 6) != 0, mod 65521 and 65519 (deliverable 1).
- 09:40 `core61.py` (copy of M52's core.py, output dir configurable) rebuilds the core byte-identically (f45b0a4a...,
  24 s): the cluster generator can build the core into its own output directory.
- Weighted plane input (2,4,1,1,2), 65521: sha256 d2b7b5545995ed8e..., 2.26 MB.
- Weighted generic-line inputs (2,4,1,1,2): l1 65521 2f975d23... (= prior art), 65519 521a720d...; l2 65521
  604baa65..., 65519 35f75a48...
- Plane AN structure: every row's DRL top form contains pure (h0, g0) monomials (total degree = parameter degree in
  all 23 rows; Newton face pd + ud = D in (parameter degree, weighted unknown degree)); so in DRL with h0, g0 first
  the leading monomials are pure parameter monomials. Parameter weight 2 would make the top forms pure parameter forms
  (degenerate); unknowns doubled (or parameters last in the order) put unknowns into the leading terms. Candidates
  to test on a generic line.
- X37 first chart on g0=6, stage 10 (gen_x37): sha256 dcfdc3a9... at 65521 (= X37's g6_chart.ms), 25e418a6... at
  65519; 39 polys, 14 unknowns + tt, degree <= 26, 1.07 MB. Not yet run.

## Dead ends

## Plan change (09:41)
Order of work: step 1, then steps 3-4 (gate, calibration, cluster request: the critical path), then step 2 (X37 /
pcross on g0 = 6, <= 1.5 h) and step 5 while the cluster runs.

## Next
1. g0=6 weighted results; then planted control (chart B stage-9 rows, g0=6, -l 2: 1124 x prod w) and chart B g0=6
   at both primes (`step1b.sh` in scratch).
2. Step 2: X37 g6 chart 30 min, SW_MEM_GB=6; pcross weighted on g0=6.
3. Step 3: generic lines l1, l2, (2,4,1,1,2), SW_MEM_GB=6, both primes.
