Last updated 2026-11-26 21:09 by lane M105 (Claude Opus 5.5)

# M105 cluster requests

## CALX43: the line check g = 1 against g = 4 on X43's PLANEBOUND units (deliverable 6)

**Why.** X43's PLANEBOUND first wave runs every unit at guard weight 4; the weight-1 companions are held and would be
sent per unit only if its g = 4 job fails. M105's check measured the line sign on Bs, utT and vtT (g = 4 1.9-2.2x less
CPU, 2.2-3.4x less memory), but the lines of Z2, Z2P, vtP, nr2wt, nr3wt and a2vwt exceed the workstation (3 GB, or
240 s unfinished at both weights; `swarm/M105/PRIOR_ART.md` Sec. 4, `swarm/X43/PRIOR_ART.md` Sec. 4). The four 380G
units still running at g = 4 (nr2wt 30641379, nr3wt 30641380, vtP 30641386, Z2P 30641387) are the ones whose
companions this decides. Z2 (its g = 4 plane closed in 451 s / 43.5 GB, 30641389) and a2vwt (retired by X43) are
calibration points only: a plane outcome to set against its line's sign.

**What.** `swarm/M105/cluster/calx43.py` regenerates the inputs with X43's own code, read-only, as
`swarm/X43/cluster/job.py` does (chart72.py's plane.ms, then `inputs.make` at weight 1; every sha256 checked against
`swarm/X43/cluster/hashes.txt`, exit 2 on a mismatch), then runs the new line check per unit:
`python -m qslib.calibrate <u>_cert_g1.ms --par h0,g0 --mode g2 --linalg 2 --pairs 0` (the units' own mode: exact
`-g 2 -l 2`, no pair cap) on the line of seed 104, (h0, g0) = (62912 + 1281 t, 57139 + 12968 t), the line of the
prior-art check. Per variant a time limit of 10000 s and a memory cap of 56 GB; the second weight is stopped at 3x
the first's wall time (then unfinished, never ranked).

The job runs `qslib.calibrate` if the checkout has it (M105's qslib diff, uncommitted until the orchestrator commits
it), else M104's accepted `cal104.py` with the same line, weights, mode, limits and slack (`--tool auto`, printed as
`TOOL ...`; both tested here). Either answers the question.

    OUT=../out/M105/CALX43_65521; mkdir -p $OUT
    sbatch -p mit_preemptable -c 16 --mem=64G -t 06:00:00 -J M105-calx43 -o $OUT/calx43.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M105 "python -B swarm/M105/cluster/calx43.py $OUT --threads 16 --cap 56"

If the orchestrator prefers the units in parallel (they are independent; a preemption then restarts one unit), one
job per unit with `--units <u>` and `$OUT/<u>` as OUT, the same resources each.

**Tested** on the workstation (20:54-20:57): the generator path (chart72.py and `make` at weight 1, six hashes OK, 15 s) and
the whole job on Bs with `--units Bs --threads 4 --cap 3` (Bs's line: g1 126 CPU s / 1.33 GB, g4 61 CPU s / 0.49 GB,
WEIGHTED, the same F4 counts as the prior-art check; 2 min). Log: `swarm/M105/runs/calx43_local.txt`.

**Resources.** 16 cores, 64G, 6 h, `mit_preemptable`, through `shell_job.sbatch` (the brief said 128G; the lines are
far smaller than the planes, where Z2's g = 4 plane peaked at 43.5 GB, and the cap of 56 GB per variant keeps the
job inside 64G: a variant above it is reported unfinished, not killed by Slurm). Expected minutes per variant.

**Expected answer and meaning** (per unit a line `VERDICT: ...` in `calx43.slurm.out`, the table above it,
`$OUT/<u>/cal.json`):
- WEIGHTED g = 4 (g = 4 at most 1.2x slower in CPU, or g = 1 unfinished): the held g = 1 companion of that unit is not
  worth submitting, even if its g = 4 plane fails (the plane would then need more memory, not the other weight).
- PLAIN g = 1 (g = 1 faster by more than 1.2x): the line says the g = 1 companion may finish where g = 4 does not;
  submit it if the unit's g = 4 job fails. "plain+twin": the same, but g = 4's largest matrix is smaller on the line.
- BOTH (neither finished within 56 GB / 10000 s; exit 3): the line does not decide; the companions stay as they are.
For Z2 and a2vwt the verdict is set against Z2's finished g = 4 plane (and nothing for a2vwt beyond the record).

**Please return** `calx43.slurm.out` and the six `cal.json` (small) into `rounds/R11/cluster_out/M105_CALX43/`.

**Priority.** Medium: it decides about up to four 380G companions; it does not gate a statement.

## CALM93: the line check on M93's s0 edge (and the ni3 vertex chart) at the gate's mode (deliverable 6)

**Why.** M93's gate units run plain at 380G with zg^4 twins (JOBS 11-26 19:04): s0 k 8 (30644422 plain, 30644430 zg4
at 192G) and ni3 k 8 (30644425, 30644431). Their lines, unlike the g0 edge's (g = 1 best, 408 vs 491 CPU s), exceed
the workstation: on s0's line (seed 104, (t, u) = (62912 + 1281 t, 57139 + 12968 t)) neither weight finished within
3.5 GB (g = 1 reached degree 30 in 695 s, g = 4 degree 35 in 1059 s; `swarm/M105/runs/cal104_s0e.txt`). The line's
sign, set against the two plane runs when they end, is the second test of a line sign on M93's family (the g0 edge
is the first: both its forms ran out of memory at 128G; the plain one runs at 380G). nr2 k 3's line fitted here (g = 4
2.3x less CPU; `runs/cal_nr2.txt`). ni3 k 8's line fitted too (21:07: WEIGHTED, g = 4 2.2x less CPU and memory;
`runs/cal_ni3.txt`), so CALM93 is s0 alone (submitted 21:05 as 30656699); no ni3 job is needed.

**What.** `swarm/M105/cluster/calm93.py` takes the gate's own inputs (`../out/M93/gate/in/`, hash-checked against
`swarm/M93/prior/runs/cluster_gate_inputs.txt`; regenerated with M93's `unitedge.py` / `unit3.py --write-only 1` from
`../out/M88/T3_65521/core3_65521.pkl` if missing) and runs the line check per unit on the line of seed 104 in the
gate's mode (exact `-g 2 -l 2`, no pair cap), g = 1 then g = 4, 3 h and 120 GB per variant, slack 3.
- s0 (parameters t, u): runs with either tool (`qslib.calibrate`, or M104's `cal104.py` while the qslib diff is not
  committed).
- ni3 (parameters t, u, v): needs `qslib.calibrate` (cal104.py restricts two parameters only), i.e. M105's qslib diff
  in the checkout, or a worktree holding it; without it the job prints "skipped" for ni3 and exits 2.

    OUT=../out/M105/CALM93_65521; mkdir -p $OUT
    sbatch -p mit_preemptable -c 16 --mem=128G -t 08:00:00 -J M105-calm93 -o $OUT/calm93.slurm.out \
      swarm/ORCH/cluster/shell_job.sbatch M105 "python -B swarm/M105/cluster/calm93.py $OUT --units s0 --threads 16 --cap 120"

(ni3, once the new tool is in the checkout: the same with `--units ni3` and `OUT=../out/M105/CALM93_ni3_65521`, as a
second job.)

**Tested** on the workstation: the hash checks of all four gate inputs, the tool selection (ni3 skipped without the
new tool); the check itself on nr2 and the g0 edge (prior-art check) at 4 threads.

**Resources.** 16 cores, 128G, 8 h, `mit_preemptable`, per job (g = 1 up to 3 h, g = 4 up to 3 h; a variant above
120 GB is reported unfinished).

**Expected answer and meaning.** `VERDICT:` (or cal104's `PICK:`) per unit in `calm93.slurm.out`:
- WEIGHTED g = 4: the zg4 twin (30644430 / 30644431) is the form to keep if the plain run fails; when both plane runs
  end, their order is a test of the line's sign.
- PLAIN g = 1 or plain+twin: the plain 380G run is the line's choice, as on the g0 edge.
- BOTH: the line does not decide at 120 GB.
No fact changes: calibration only.

**Please return** `calm93.slurm.out` and `cal.json` (or `results.jsonl`) into `rounds/R11/cluster_out/M105_CALM93/`.

**Priority.** Low-medium: calibration of the rule; it gates nothing.
