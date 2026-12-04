#!/bin/bash
# M141: sliced F_p census of the stellarator-symmetric pressure set (level <= 4, all symmetric constants, M23's chart).
# Usage (repository root): bash swarm/M141/cluster/census.sh P NB OUTDIR [NPROC] [K]
#   one process per (k0, B-range): k0 = 1..P-1, B-range = slice 0..NB-1 of the P^4 values (b20, b02, I2, pp).
# Builds the symbolic jets once (swarm/M141/lane/jets.py 4 -> lane/scratch/jets_M4.pkl, about 1 min), then runs the
# (P-1)*NB slices with NPROC single-threaded processes, then merges (lane/merge.py).
# Exit 0 only if every slice wrote its JSON (else exit 3: rerun the same command; finished slices are skipped).
set -u
P=$1; NB=$2; OUT=$3; NPROC=${4:-${SLURM_CPUS_PER_TASK:-$(nproc)}}; K=${5:-40}
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 MALLOC_ARENA_MAX=2
JETS=swarm/M141/lane/scratch/jets_M4.pkl
if [ ! -f "$JETS" ]; then
  python -B swarm/M141/lane/jets.py 4 > "$OUT/jets.log" 2>&1 || { echo "jets.py failed"; exit 2; }
fi
for k in $(seq 1 $((P-1))); do for s in $(seq 0 $((NB-1))); do echo "$k $s"; done; done | \
  xargs -P "$NPROC" -L 1 sh -c "[ -f '$OUT/k\$0_s\$1.json' ] || python -B swarm/M141/lane/census.py --p $P --K $K \
    --k0 \$0 --nslices $NB --slice \$1 --bchunk 1 --hbatch 600 --jets $JETS --out '$OUT/k\$0_s\$1.json' \
    > '$OUT/k\$0_s\$1.log' 2>&1"
missing=0
for k in $(seq 1 $((P-1))); do for s in $(seq 0 $((NB-1))); do
  [ -f "$OUT/k${k}_s$s.json" ] || { echo "slice k0=$k s=$s: no JSON (see $OUT/k${k}_s$s.log)"; missing=$((missing+1)); }
done; done
python -B swarm/M141/lane/merge.py "$P" "$OUT"
[ "$missing" -eq 0 ] || { echo "census.sh: $missing slices missing"; exit 3; }
