#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1
# M135 LIFTTIME: timing of CERT21D's lifting steps on the real LU, old (M122) and new (M135) sweeps, and a bit-for-bit
# comparison of the digits with CERT21D's own digits.  READS ONLY in CERT21D's work directory W (the LU file through
# ABCD_LUFILE, which M135's program never writes; abcd.in; the residual abcd.ckpt.dres of step 500; abcd.out, the digits
# of steps 501-1180); writes only in OUT.  Usage (from ~/orcd/scratch/orch):
#   sbatch -p mit_preemptable -c 32 --mem=400G -t 03:00:00 -J M135-lifttime -o out/M135/lifttime/slurm-%j.out \
#     out/M135/lifttime/lifttime.sbatch out/M135/lifttime out/M120/LUPROBE21B/work_cert_D21_k_2_g_17_r2
set -u
ulimit -c 0
OUT=$(realpath "$1"); W=$(realpath "$2")
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
cd "$OUT" || exit 2
echo "host $(hostname) job ${SLURM_JOB_ID:-none} restart ${SLURM_RESTART_COUNT:-0} start $(date -Is)"
lscpu | grep -E 'Model name|^Socket|Core\(s\)|Thread\(s\)|NUMA|L3' 
numactl -H 2>/dev/null | head -12
grep -E 'Cpus_allowed_list|Mems_allowed_list' /proc/self/status
free -g | head -2
sha256sum dixon_abcd.c
cc -O3 -march=native -fopenmp dixon_abcd.c -o dixon_m135 2>&1 | grep -v avx10 || true
cc -O3 -march=native -fopenmp bw.c -o bw 2>&1 | grep -v avx10 || true
OMP_NUM_THREADS=32 OMP_WAIT_POLICY=ACTIVE ./bw 32
r=438966
RUNS=${RUNS:-A B C E D}   # which of the runs below (environment, e.g. RUNS="A B")
run() {   # run TAG STEPS_TOTAL "BATCHES" ENV..: one process (LU read once), the batches, then the digit comparison
    tag=$1; steps=$2; cmds=$3; shift 3
    case " $RUNS " in *" $tag "*) ;; *) return 0;; esac
    echo "== $tag: batches '$cmds' env $* ($(date -Is))"
    printf "$cmds" | env "$@" ABCD_LUFILE="$W/abcd.out.lu" ABCD_DIGITS_KEEP=1 OMP_NUM_THREADS=32 \
        /usr/bin/time -v ./dixon_m135 "$W/abcd.in" "$OUT/$tag.out" 32 resume "$W/abcd.ckpt.dres" > "$tag.log" 2> "$tag.time"
    echo "status $?"; cat "$tag.log"
    grep -E 'Elapsed|Maximum resident|Percent of CPU|User time|System time' "$tag.time"
    n=$((16 + 8 * r + 4 * r * steps))
    if cmp -n $n "$OUT/$tag.out" "$W/abcd.out"; then echo "$tag: DIGITS IDENTICAL to CERT21D's (steps 501-$((500 + steps)), $n bytes)"
    else echo "$tag: DIGITS DIFFER from CERT21D's"; fi
}
# A: ACTIVE spinning (as M135's maccert.py runs it): 10 new steps, 2 old steps, 20 new steps
run A 32 '10\n-2\n20\n0\n' OMP_WAIT_POLICY=ACTIVE GOMP_SPINCOUNT=10000000
# B: PASSIVE (the cluster wrapper's default, as CERT21D ran): 5 new steps, 1 old step
run B 6 '5\n-1\n0\n' OMP_WAIT_POLICY=PASSIVE
# C: ACTIVE, threads bound to cores: 10 new steps
run C 10 '10\n0\n' OMP_WAIT_POLICY=ACTIVE GOMP_SPINCOUNT=10000000 OMP_PROC_BIND=close OMP_PLACES=cores
# E: as A with M122's sequential reduction by the pivot rows (ABCD_PREDUCE=0): 5 steps
run E 5 '5\n0\n' OMP_WAIT_POLICY=ACTIVE GOMP_SPINCOUNT=10000000 ABCD_PREDUCE=0
# D: as A, memory interleaved over the NUMA nodes (numactl --interleave=all), 10 steps
if command -v numactl >/dev/null && [[ " $RUNS " == *" D "* ]]; then
    tag=D; echo "== D: numactl --interleave=all, ACTIVE ($(date -Is))"
    printf '10\n0\n' | env ABCD_LUFILE="$W/abcd.out.lu" ABCD_DIGITS_KEEP=1 OMP_NUM_THREADS=32 OMP_WAIT_POLICY=ACTIVE GOMP_SPINCOUNT=10000000 \
        numactl --interleave=all ./dixon_m135 "$W/abcd.in" "$OUT/D.out" 32 resume "$W/abcd.ckpt.dres" > D.log 2>&1
    echo "status $?"; cat D.log
    n=$((16 + 8 * r + 4 * r * 10)); cmp -n $n "$OUT/D.out" "$W/abcd.out" && echo "D: DIGITS IDENTICAL to CERT21D's"
fi
rm -f D.out D.out.d A.out B.out C.out E.out A.out.d B.out.d C.out.d E.out.d
echo "end $(date -Is)"
