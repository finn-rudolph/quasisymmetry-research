Last updated 2026-11-18 23:05 by M41 (Claude Opus 5.5)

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

## CEN3: (ii-a) on the guard line h0 = 0 over F_p-bar: stage-9 exceptional set, then stage 10 (two primes)

On h0 = 0 the stage-9 non-symmetric cover of (ii-a) is empty at generic g0, and non-empty at finitely many g0 (mod 101
the census found exactly g0 = +-25, +-30, one jet each; all four are unit at stage 10). Plan: (1) the stage-9 eliminant
in g0 (targets nr2 and ni2), (2) stage 10 with that eliminant appended as an equation: `[1]` means NO stage-10
non-symmetric jet anywhere on h0 = 0 (g0 != 0) over F_p-bar (every stage-10 jet restricts to a stage-9 jet). Locally
step (1) does not fit in 3 GB (msolve -e: SIGSEGV at 2.8 GB after 434 s; -P 1: SIGSEGV at 2.8 GB after 458 s; mod 101).
This would decide the line AXP2h left open (7.8 h per target without answer), modulo p.

    OUT=~/orcd/scratch/orch/out/M41/cen3; mkdir -p $OUT; python swarm/M41/mkexport.py iia $OUT/iia.json
    for P in 65521 32003; do for T in nr2 ni2; do
      python swarm/M41/line_elim.py --part iia --p $P --L 9 --line h0=0,g0=t --pre 1 --target $T --rur 1 \
          --export $OUT/iia.json --threads 8 --timeout 40000 --work $TMPDIR --json $OUT/h0e9_${T}_p$P.json
      python swarm/M41/line_elim.py --part iia --p $P --L 10 --line h0=0,g0=t --pre 1 --target $T --unit 1 \
          --append $OUT/h0e9_${T}_p$P.json --export $OUT/iia.json --threads 8 --timeout 40000 --work $TMPDIR \
          --json $OUT/h0e10_${T}_p$P.json
      python swarm/M41/axis_line_test.py --part iia --p $P --L 10 --fixed h0=0 --sym g0 --target $T \
          --append $OUT/h0e9_${T}_p$P.json --work $TMPDIR --timeout 40000 >> $OUT/h0e10_axis_${T}_p$P.json
    done; done

One job per (P, T) (four jobs), 8 cores, 64G, 12 h, `mit_preemptable` (restart from scratch is harmless; each step
appends one JSON line). Expected: step 1 a record with `"status": "eliminant (RUR, t separating)"`, its degree and F_p
roots (the census mod 101 suggests a few dozen exceptional g0 over the closure); steps 2 and 3 `"status": "unit"`.
Meaning: unit at both primes = E_10(ii-a) does not meet h0 = 0 (CLAIM mod two primes; second engine in step 3).
NOT unit: the remaining g0 (factor of the eliminant) are exceptional at stage 10 too: I locate them and test stage 11.
"RUR: t does not separate": please send the record; I switch to msolve -e (needs more memory: 128G).

## CEN4: in-system positive control: (ii-a) at STAGE 9 on h0 = 0 at the 16 primes 211-283 (same primes as CEN2)

On h0 = 0 the stage-9 exceptional set of (ii-a) is finite and non-empty (mod 101: g0 = +-25, +-30), a K7-type set of
(ii-a) itself. A stage-9 census of the line at the CEN2 primes measures how often the census sees it (the analogue of
the (ii-b) control, but in the system under test); CEN2 (stage 10, same line, same primes) then shows whether any of
these points survives at stage 10. Same driver with the stage set by CEN_L=9:

    OUT=~/orcd/scratch/orch/out/M41/cen4; S="sbatch -p mit_preemptable -c 1 --mem=3G -o $OUT/log/%x.out"; mkdir -p $OUT/log
    for G in "211 223 227 229" "233 239 241 251" "257 263 269 271" "277 281 283"; do
      $S -t 12:00:00 -J M41_h0L9 --export=ALL,CEN_L=9 swarm/ORCH/cluster/shell_job.sbatch M41 "bash swarm/M41/cluster/census_batch.sh iia $OUT hline:0 h0 $G"
    done

Resources: 4 one-core jobs, 3G, about 6-8 h each (25 s per point locally at stage 9 on h0 = 0), 27 core-hours in all.
Summary: `python swarm/M41/summarize.py $OUT/iia_h0_p*_L9.*.txt` (N = P - 1 per prime). Expected: a few hits at about
half of the primes (pairs +-g0), each with one jet (vdim 1), and none of them a hit in CEN2 (stage 10).

## CEN5: (i) at stage 10 over F_P^3 at three more primes 67, 71, 73 (CEN1 found nothing at 37-61)

    OUT=~/orcd/scratch/orch/out/M41/cen1
    SLAB_SEC=7200 TLIM=06:00:00 bash swarm/M41/cluster/submit_census.sh i $OUT 67 71 73

Resources: about 30 one-core tasks of about 2 h (3G each; limit 6 h; restart-safe), about 70 core-hours in all
(CEN1 measured 0.24 s per point). Same output directory as CEN1 (new file names i_p67_L10.* etc.). Summary:
`python swarm/M41/summarize.py $OUT/i_p6[7]_L10.*.txt $OUT/i_p7[13]_L10.*.txt`. Expected: HITS 0 as at 37-61;
meaning: (i) then clean at 11 primes (with 31 locally), which leaves a single K7-type orbit (control: F_p-points at
~40 % of primes) undetected with probability about 0.6^11 = 0.4 %. A hit: as in CEN1.

## CEN3peek: no computation, a look at the first step of CEN3

Please copy the files `~/orcd/scratch/orch/out/M41/cen3/h0e9_*_p*.json` (one JSON line each: the stage-9 eliminant on
h0 = 0; small) into `rounds/R8/cluster_out/M41_CEN3/` as soon as any exists, and say which CEN3 jobs are still in
step 1 (stage-9 eliminant), step 2 (stage 10 appended) or step 3 (second engine), with elapsed time and peak memory if
the scheduler shows it. Expected: `"status": "eliminant (RUR, t separating)"` with the degree and the F_p-roots. If a
record says "RUR: t does not separate" or NOANS, the next step changes (msolve -e with 128G).

Note for CEN3 (19 Nov 03:30): the conditions are invariant up to sign under (h0, g0, s0) -> -(h0, g0, s0) with
a_n, s_j, ni_n -> minus themselves (`swarm/M41/sign_symmetry.py`, exact). On h0 = 0 the chart u = g0^2 with odd
unknowns = g0 * y (`swarm/M41/even_line.py`; same options as line_elim.py: --rur 1, then --append JSON --unit 1)
halves the eliminant's degree; locally at p = 101 it held 1.3-2.4 GB for an hour where the g0 chart died at 2.8 GB
after 8 min. If a CEN3 job is still in step 1 after 12 h, rerun step 1 in this chart:
`python swarm/M41/even_line.py --p P --L 9 --target nr2 --export $OUT/iia.json --threads 8 --timeout 40000
--work $TMPDIR --json $OUT/even_h0e9_nr2_pP.json` (64G).
