#!/usr/bin/env bash
# M38 calibration job CAL: how often does the multistart of MS10a find a PLANTED zero?
# Usage (repository root):
#   bash swarm/M38/cluster/cal_job.sh OUT MODE K0 K1 [NPROC=64] [TMAX=3400]
#   MODE = iso   : planted ISOLATED zero at each of the plants K0..K1 of plants.json (0..19); TMAX seconds per plant
#   MODE = plane : planted 3-plane through each of the plants K0..K1 (plants 0..7 only: structural chart)
#   MODE = near  : sanity check, about 1 minute per plant: starts next to the plant, every start must be a HIT
# Objective, walls and start mode are those of MS10a (--pre 1 --beta 0.75 --gamma 0.25 --sig 0.1 --amax 4).
# Output: OUT/CAL{I,P,N}_<k>.txt (one line per HIT, one summary line per worker) and chunks OUT/CAL{I,P}_<k>/c_w*_*.npz.
set -u
OUT=$1; MODE=$2; K0=$3; K1=$4; NPROC=${5:-64}; TMAX=${6:-3400}
PY=${PYTHON:-python}
COMMON="--proc $NPROC --pre 1 --beta 0.75 --gamma 0.25 --sig 0.1 --amax 4 --hs 0 --amp 0 --maxit 2000 --plant swarm/M38/cluster/plants.json"
mkdir -p "$OUT"
# ORCH 17 Nov: after a preemption (SLURM_RESTART_COUNT > 0) skip the plants that finished, APPEND to the log of the
# unfinished one (cal_report.py counts only the worker summary lines of finished runs), and search.py draws new starts
# into chunk files c_r<count>_w*.npz.
R=${SLURM_RESTART_COUNT:-0}
for k in $(seq "$K0" "$K1"); do
  if [ "$R" -gt 0 ]; then
    case $MODE in iso) L="$OUT/CALI_$k.txt" ;; plane) L="$OUT/CALP_$k.txt" ;; *) L=/dev/null ;; esac
    if grep -q "chunked run finished" "$L" 2>/dev/null; then echo "plant $k ($MODE) finished before restart $R"; continue; fi
    echo "== SLURM restart $R: $(date)" >> "$L"
  fi
  case $MODE in
    iso)   mkdir -p "$OUT/CALI_$k"
           $PY swarm/M38/search.py --n 100000000 --tmax "$TMAX" --seed $((300 + k)) $COMMON --pidx "$k" --chunk 500 \
               --out "$OUT/CALI_$k/c.npz" >> "$OUT/CALI_$k.txt" 2>&1 ;;
    plane) mkdir -p "$OUT/CALP_$k"
           $PY swarm/M38/search.py --n 100000000 --tmax "$TMAX" --seed $((400 + k)) $COMMON --pidx "$k" --pdim 3 --chunk 500 \
               --out "$OUT/CALP_$k/c.npz" >> "$OUT/CALP_$k.txt" 2>&1 ;;
    near)  $PY swarm/M38/search.py --n 2 --seed $((500 + k)) $COMMON --pidx "$k" --near 1e-3 > "$OUT/CALN_$k.txt" 2>&1 ;;
    *) echo "unknown mode $MODE"; exit 2 ;;
  esac
  echo "plant $k ($MODE) done: $(date)"
done
