Last updated 2026-11-18 22:20 by M41 (Claude Opus 5.5)

# M41 cluster requests: census of the exceptional set of (AX)(ii-a) and (i) over F_p

Lane brief: `swarm/M41/MISSION.md`; notes: `swarm/M41/NOTES.md`. All commands from the repository root of a checkout of
branch `swarm` (login node for `sbatch`). Every job is small: 1 core, 3G, at most 3 h on `mit_preemptable`, restart-safe
(a requeued task skips the points already written). The jobs need only the conda env `qs` (python-flint >= 0.6 with
`mpoly.subs`) and msolve on PATH, both set by `swarm/ORCH/cluster/shell_job.sbatch`.

## What a job does

`swarm/M41/cluster/census_job.sh PART P K k OUTDIR` regenerates M31's export of the raw (AX) conditions over Q into
`OUTDIR/exp/PART.json` (once; `swarm/M41/mkexport.py`, 1-30 s; byte-identical to the local copies, sha256 in
`swarm/M41/NOTES.md`), then runs `swarm/M41/census.py` on slab k of K of all parameter points: (ii-a) (h0, g0) in
F_P x F_P^*, (i) (h0, g0, s0) in F_P x F_P^* x F_P^*. Per prime a symbolic pre-elimination mod P (seconds), then per
point: substitute, linear elimination with numeric pivots, msolve `-g 1` per target (ii-a: Rabinowitsch nr2, ni2; (i):
the unit ideal). Output: `OUTDIR/<PART>_p<P>_L10.<k>-of-<K>.txt`, one JSON line per point (about 150 bytes).
`swarm/M41/cluster/submit_census.sh PART OUTDIR P1 P2 ...` submits one array job per prime (K from a cost model:
slabs of about 40 min; local timings: (ii-a) 0.7-1 s per point, 5-11 s on h0 = 0; (i) 0.2-0.3 s, 1.2 s on h0 = 0).

Summary (run on the cluster, a few lines per prime; please paste it into the OUT row or a file in your notes):

    python swarm/M41/summarize.py OUTDIR/iia_p*_L10.*.txt
    python swarm/M41/summarize.py OUTDIR/i_p*_L10.*.txt

Each line: `<group>: N points, routes {...}, HITS h, NOANS n, errors e, deg9 {...}, t s/point`, followed by the full
record of every HIT / NOANS / error point. Complete coverage: N = P (P - 1) for (ii-a), P (P - 1)^2 for (i).

## CEN1: (ii-a) at stage 10 over F_P^2 for 19 primes 67-157, and (i) at stage 10 over F_P^3 for 37-61

    OUT=~/orcd/scratch/orch/out/M41/cen1
    bash swarm/M41/cluster/submit_census.sh iia $OUT 67 71 73 79 83 89 97 101 103 107 109 113 127 131 137 139 149 151 157
    bash swarm/M41/cluster/submit_census.sh i   $OUT 37 41 43 47 53 59 61

Resources: 26 array jobs, 128 tasks in all, each 1 core, 3G (peak RSS seen locally 120 MB), at most 3 h (planned 40
min); total about 58 core-hours for (ii-a) and 65 for (i). Priority: (ii-a) first if the queue is short of cores.

Expected answer and meaning:
- `HITS 0, NOANS 0, errors 0` at every prime, N complete: no F_P-rational point of the exceptional set E_10 at any of
  these primes. Evidence: CLAIM. Strong against a curve component of E_10(ii-a) and a surface (or curve) component of
  E_10(i) (they would give about P resp. P^2 (P) hits per prime); against a finite E (the K7 pattern) only as strong as
  the detection rate: the positive control ((ii-b) line, `swarm/M41/runs/ctrl/`) has F_P-points at about half of the
  primes, so 19 resp. 7 primes without hit leave a single Galois orbit of that kind undetected with probability about
  2^-19 resp. 2^-7.
- HITS at a few isolated points (in pairs or Galois-like patterns): candidate points of a finite E_10 mod P. I will
  re-run each hit locally with `qslib.engines.axis` and Singular, then a line eliminant through it; nothing is lifted
  to Q from points (CRT works on eliminant coefficients only).
- HITS on a whole line or curve at one prime only: small-prime artefact (bad reduction), unless it repeats at other
  primes; HITS along a curve at every prime: a curve component of E_10 (main result; I post it at once).
- NOANS at a point: msolve timed out (900 s per run) or crashed there; please list them, I will re-run them locally.
My next step does not wait for this request (local censuses at 37-61 for (ii-a) and the controls continue).

## CEN2: (ii-a) at stage 10 on four special lines, at the 32 primes 211-397

The lines where a finite exceptional set is most likely (K7: the exceptional sets found so far lay on guard loci):
h0 = 0 (guard; the stage-9 non-symmetric cover is EMPTY there at generic g0; AXP2h undecided), 16 h0 + g0 = 0 (guard),
g0 = h0 and g0 = 3 h0 (where the stage-9 cover of (ii-a) loses points to infinity, M31). 8 h0 + g0 = 0 is decided
(AXP2b). A line census at prime P sees the F_P-rational points of E_10 on the line (about one per Galois orbit at
half of the primes), so many primes matter more than large ones.

    OUT=~/orcd/scratch/orch/out/M41/cen2
    PR="211 223 227 229 233 239 241 251 257 263 269 271 277 281 283 293 307 311 313 317 331 337 347 349 353 359 367 373 379 383 389 397"
    bash swarm/M41/cluster/submit_lines.sh iia $OUT hline:0 h0 10 $PR
    bash swarm/M41/cluster/submit_lines.sh iia $OUT gline:-16,0 g16 2 $PR
    bash swarm/M41/cluster/submit_lines.sh iia $OUT gline:1,0 g1 1.5 $PR
    bash swarm/M41/cluster/submit_lines.sh iia $OUT gline:3,0 g3 1.5 $PR

Resources: 128 array jobs (one per line and prime), about 190 tasks, each 1 core, 3G, at most 3 h (planned 40 min);
total about 40 core-hours (h0 = 0: 5-10 s per point; the other lines 1-2 s). Summary:
`python swarm/M41/summarize.py $OUT/iia_*_p*_L10.*.txt` (complete coverage: N = P - 1 points per line and prime).
Expected and meaning: as CEN1, per line. A hit on h0 = 0 at several primes (with stage-9 hits there too) is the
likeliest place for a finite E_10; I will locate it by a line eliminant at that prime.

CEN2 remainder in fewer, longer tasks (preferred after the 256-job cap; one task per line and group of primes;
`census_batch.sh` runs the primes in turn; same output names, so tasks already finished are skipped):

    OUT=~/orcd/scratch/orch/out/M41/cen2; S="sbatch -p mit_preemptable -c 1 --mem=3G -o $OUT/log/%x.out"
    for G in "241 251 257 263 269 271 277 281" "283 293 307 311 313 317 331 337" "347 349 353 359 367 373 379 383 389 397"; do
      $S -t 12:00:00 -J M41_h0 swarm/ORCH/cluster/shell_job.sbatch M41 "bash swarm/M41/cluster/census_batch.sh iia $OUT hline:0 h0 $G"
    done
    for L in "gline:-16,0 g16" "gline:1,0 g1" "gline:3,0 g3"; do set -- $L
      for G in "211 223 227 229 233 239 241 251 257 263 269" "271 277 281 283 293 307 311 313 317 331 337" "347 349 353 359 367 373 379 383 389 397"; do
        $S -t 08:00:00 -J M41_$2 swarm/ORCH/cluster/shell_job.sbatch M41 "bash swarm/M41/cluster/census_batch.sh iia $OUT $1 $2 $G"
      done
    done

That is 12 tasks (h0 = 0: about 8 h each at 10 s per point; the other lines about 2-3 h each).
