#!/usr/bin/env bash
# M273: uniform per-module measurement of lean-pressure from the verified build run-33707756-0 (read only:
# its oleans are imported, nothing in it is written). From the repository root of a checkout that holds
# swarm/M273/cluster, inside a job (shell_job.sbatch), in the conda env qs (python3 >= 3.9, standard library only):
#   bash swarm/M273/cluster/measure_job.sh main     # smoke test, 4,296 modules, calibration
#   bash swarm/M273/cluster/measure_job.sh giants   # the 15 modules with a recorded time >= 2,000 s
# Resumable: after preemption or a time limit, run the same command again; done modules are skipped.
# Returns ../out/M273/<request>/M273_<request>.tgz (one JSON per module, summary.tsv, logs).
set -euo pipefail
repo=$PWD
req=${1:?main or giants}
here=$repo/swarm/M273/cluster
root=$repo/../out/ORCH/checkX261
grep -Fqx "Integrated check X261 621db2ed122a3fef67b5cd575a0cc8147b8bd3c6 passed." "$root/slurm-33707756.out"
grep -qx '  PASS' "$root/run-33707756-0/check.log"
cache=$root/run-33707756-0/project/lean-pressure
test -s "$cache/.lake/build/lib/lean/QS/Proofs/PressureRigidity.olean"
export PATH="$HOME/.elan/bin:$PATH"
out=$repo/../out/M273/$req
mkdir -p "$out/work"
py=python3
echo "M273 $req, job ${SLURM_JOB_ID:-none} restart ${SLURM_RESTART_COUNT:-0}, cpus ${SLURM_CPUS_PER_TASK:-?}," \
     "mem ${SLURM_MEM_PER_NODE:-?} MB, $($py --version 2>&1)"
case $req in
  main)
    # 1. Smoke test: three small modules, one at a time. All must pass, else stop with their output (exit 3).
    $py "$here/measure.py" --cache "$cache" --tasks "$here/tasks_smoke.txt" --out "$out/smoke" \
        --threads 4 --workers 1 --timeout 1800 --work "$out/work"
    $py - "$out/smoke" <<'PY'
import glob, json, sys
rs = [json.load(open(p)) for p in glob.glob(sys.argv[1] + '/*.json')]
for r in rs:
    m = r.get('main') or {}
    print(r['module'], r.get('status'), 'wall', m.get('wall'), 'cpu', round(m.get('user', 0) + m.get('sys', 0), 2),
          'maxrss KB', m.get('maxrss_kb'), 'olean identical to cache:', r.get('olean_matches_cache'),
          'profile:', m.get('profile'), 'import-only wall:', (r.get('header') or {}).get('wall'))
bad = [r for r in rs if r.get('status') != 'ok' or not (r.get('main') or {}).get('profile')]
for r in bad:
    print('SMOKE FAILED', r['module'], r.get('error'), (r.get('main') or {}).get('output_tail'))
sys.exit(3 if bad or len(rs) != 3 else 0)
PY
    # 2. Every module but the 15 giants, 4 threads each, longest first; 2 h limit per process.
    $py "$here/measure.py" --cache "$cache" --tasks "$here/tasks_main.txt" --out "$out/modules" \
        --threads 4 --timeout 7200 --work "$out/work"
    # 3. Calibration: 16 modules (10 to 400 s) again, two at a time, with and without --profile.
    $py "$here/pick_calib.py" "$out/modules" "$here/tasks_main.txt" "$out/calib_tasks.txt"
    $py "$here/measure.py" --cache "$cache" --tasks "$out/calib_tasks.txt" --out "$out/calib_prof" \
        --threads 4 --workers 2 --no-header --work "$out/work"
    $py "$here/measure.py" --cache "$cache" --tasks "$out/calib_tasks.txt" --out "$out/calib_plain" \
        --threads 4 --workers 2 --no-header --no-profile --work "$out/work"
    ;;
  giants)
    $py "$here/measure.py" --cache "$cache" --tasks "$here/tasks_giants.txt" --out "$out/modules" \
        --threads 8 --timeout 72000 --work "$out/work"
    ;;
  *) exit 2 ;;
esac
$py "$here/summarize.py" "$out/modules" --top 40
tar -czf "$out/M273_$req.tgz.part" -C "$out" --exclude=./work --exclude=./modules/.tmp --exclude='*.tgz' \
    --exclude='*.part' .
mv "$out/M273_$req.tgz.part" "$out/M273_$req.tgz"
echo "M273 $req complete: $(sha256sum "$out/M273_$req.tgz")"
