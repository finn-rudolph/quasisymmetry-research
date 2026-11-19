Last updated 2026-11-18 22:08 by M41 (Claude Opus 5.5)

# M41 notes: exceptional set of (AX)(i), (ii-a) by census over F_p

Status: census tool works (`census.py`); positive control on the (ii-b) line running (all primes 100-1000).

## Plan (from MISSION.md, revised after PRIOR_ART.md)

1. Census tool on M31's raw exports over Q (`swarm/M31/runs/iia_L10.json`, `i3_L10.json`; untracked, local only;
   regenerated on the cluster by `mkexport.py`). Per prime: optional symbolic pre-elimination mod p with parameter
   pivots (guards), then per point: specialise, numeric-pivot elimination (points on guard loci), msolve per target.
   One output line per point; restart-safe slabs.
2. Positive control: (ii-b), stage 9 (`iib_L9.json`): (a) line g0 = -16 h0 at ~10 primes in 100-250 (eliminant +
   census); (b) full-plane census of (ii-b) stage 9 at one or two primes (the exceptional set is finite, on the line):
   a true two-parameter control.
3. (ii-a) census over F_p^2, stage 10: primes 29-61 locally (cheap), 67-251 on the cluster.
4. (i) census over F_p^3, stage 10, with a pre-eliminated core (target ~0.3 s per point); cluster.
5. Hits: re-run by the other route, then `qslib.engines.axis`, then Singular; line eliminant through the hit.

## Log
- 21:55 read rules, brief, prior art, panel, KNOWLEDGE K7/K8/K18-20/K24/K39/K40, bulletin.
- 22:00 `census.py` written and tested. Symbolic pre-elimination MOD p (lin_elim with parameter pivots) is cheap:
  (ii-a) 2-3 s, guards h0, g0, 16h0+g0 (+ p-specific extra guards, e.g. 5h0-g0 at 53); core 33 conditions in 8
  unknowns; a point costs 0.7-1.0 s (msolve 0.3-0.5 s per target). (i): 11 s, 116 MB, guards s0, h0, g0 only; core 25
  conditions in 5 unknowns (s1, nr2, nr3, ni2, ni3); a point costs about 0.2 s. On h0 = 0 (raw route or sub-core
  `--sub h0=0`): (ii-a) 7-11 s per point at p = 53 (4.5 s at 101), (i) 1.2 s. Core and raw routes agree on the tested
  points; at hits both are run automatically.
- Stage-9 calibration (deg9): (ii-a) vdim 338 at 5/5 generic points mod 53 (337 at (1,6) mod 101); (i) 536 at 3/4,
  535 at (1,6,1) (h0 = s0, known) mod 53. On h0 = 0 both parts are already decided at stage 9 at the tested points.
- `mkexport.py` regenerates M31's exports byte-identically (sha256 iia_L10 589e1d85a7eee1da, iib_L9 e33a5917ad3c6867;
  i3_L10 d098f96d8717556b). `line_elim.py`: eliminant on a line mod p (msolve -e). `ctrl_lines.py`: census of the
  (ii-b) line g0 = -16 h0 at stage 9 for all primes in a range. `run_local.py`: K local slabs.
