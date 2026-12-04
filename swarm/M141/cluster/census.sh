#!/bin/bash
# M141: sliced F_p census of the stellarator-symmetric pressure set (level <= 4, all symmetric constants, M23's chart).
# Usage (repository root): bash swarm/M141/cluster/census.sh P NB OUTDIR [NPROC] [K]
#   one process per (k0, B-range): k0 = 1..P-1, B-range = slice 0..NB-1 of the P^4 values (b20, b02, I2, pp).
# Builds the symbolic jets once (swarm/M141/lane/jets.py 4 -> lane/scratch/jets_M4.pkl, about 1 min), then runs the
# (P-1)*NB slices with NPROC single-threaded processes, then merges (lane/merge.py).
# Exit 0 only if every slice wrote its JSON (else exit 3: rerun the same command; finished slices are skipped).
# Environment (tests only): PYTHON (default python), K0S (the k0 values; default 1..P-1).
# Slice files: OUT/k<k0>_s<slice>.json and .log (fixed 4 Dec 15:5x: the names were single-quoted inside the sh -c
# string, so $0/$1 never expanded and all slices overwrote one file 'k$0_s$1.json').
set -u
P=$1; NB=$2; OUT=$3; NPROC=${4:-${SLURM_CPUS_PER_TASK:-$(nproc)}}; K=${5:-40}
PYTHON=${PYTHON:-python}; K0S=${K0S:-$(seq 1 $((P-1)))}
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 MALLOC_ARENA_MAX=2
JETS=swarm/M141/lane/scratch/jets_M4.pkl
if [ ! -f "$JETS" ]; then
  "$PYTHON" -B swarm/M141/lane/jets.py 4 > "$OUT/jets.log" 2>&1 || { echo "jets.py failed"; exit 2; }
fi
export P K NB OUT JETS PYTHON
for k in $K0S; do for s in $(seq 0 $((NB-1))); do echo "$k $s"; done; done | \
  xargs -P "$NPROC" -L 1 sh -c 'f="$OUT/k${0}_s${1}"; [ -f "$f.json" ] || "$PYTHON" -B swarm/M141/lane/census.py \
    --p "$P" --K "$K" --k0 "$0" --nslices "$NB" --slice "$1" --bchunk 1 --hbatch 600 --jets "$JETS" \
    --out "$f.json" > "$f.log" 2>&1'
missing=0
for k in $K0S; do for s in $(seq 0 $((NB-1))); do
  [ -f "$OUT/k${k}_s$s.json" ] || { echo "slice k0=$k s=$s: no JSON (see $OUT/k${k}_s$s.log)"; missing=$((missing+1)); }
done; done
# the helical family's F_p-points (exact; lane/helical_enum.py, about 1 min) tag the survivors in the merge
[ -f "$OUT/hel_enum.json" ] || "$PYTHON" -B swarm/M141/lane/helical_enum.py "$P" "$OUT/hel_enum.json" \
  > "$OUT/hel_enum.log" 2>&1 || echo "helical_enum.py failed (merge without the helical tags; see hel_enum.log)"
if [ -f "$OUT/hel_enum.json" ]; then
  "$PYTHON" -B swarm/M141/lane/merge.py "$P" "$OUT" "$OUT/hel_enum.json"
else
  "$PYTHON" -B swarm/M141/lane/merge.py "$P" "$OUT"
fi
[ "$missing" -eq 0 ] || { echo "census.sh: $missing slices missing"; exit 3; }
