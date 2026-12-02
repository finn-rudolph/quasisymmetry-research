#!/bin/bash
# M132: sliced F_p census of the stellarator-symmetric (R4) at ALL constants and all W (lane/census_slice.py).
# Usage (repository root): bash swarm/M132/cluster/census.sh P NSLICES FIRST LAST OUTDIR [NPROC]
# Prepares the symbolic N_2..N_12 mod P once (cache in OUTDIR), then runs slices FIRST..LAST (inclusive) with NPROC
# parallel single-threaded processes (default: SLURM_CPUS_PER_TASK or nproc), then merges every slice JSON in OUTDIR.
# FAST=1: solve N_2 for l_GG (slices over the p^4 points (hF, hFF, omF, lFF)); use CHUNK of a few hundred at p > 40.
# TWIST=1: the twisted chart (gam = sqrt(nu) g, bet = sqrt(nu) b; use a separate OUTDIR).
# Exit 0 only if every slice of this range wrote its JSON.
set -u
P=$1; NS=$2; FIRST=$3; LAST=$4; OUT=$5; NPROC=${6:-${SLURM_CPUS_PER_TASK:-$(nproc)}}
mkdir -p "$OUT"
CACHE="$OUT/polys_p${P}_K12.pkl"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 MALLOC_ARENA_MAX=2
if [ ! -f "$CACHE" ]; then
  python -B swarm/M132/lane/census_slice.py --p "$P" --K 12 --prepare --cache "$CACHE" || exit 2
fi
CHUNK=${CHUNK:-4096}
seq "$FIRST" "$LAST" | xargs -P "$NPROC" -I{} sh -c \
  "[ -f '$OUT/slice_{}.json' ] || python -B swarm/M132/lane/census_slice.py --p $P --K 12 --full 3 --hurwitz 30 \
   ${TWIST:+--twist} ${FAST:+--fast} --chunk $CHUNK --slice {} --nslices $NS --cache '$CACHE' --out '$OUT/slice_{}.json' > '$OUT/slice_{}.log' 2>&1"
missing=0
for i in $(seq "$FIRST" "$LAST"); do [ -f "$OUT/slice_$i.json" ] || { echo "slice $i: no JSON (see $OUT/slice_$i.log)"; missing=$((missing+1)); }; done
python -B swarm/M132/lane/census_merge.py "$OUT" "$NS"
[ "$missing" -eq 0 ] || { echo "census.sh: $missing slices missing"; exit 3; }
