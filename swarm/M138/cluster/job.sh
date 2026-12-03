#!/bin/bash
# M138 cluster jobs. usage (repository root, inside swarm/ORCH/cluster/shell_job.sbatch): bash swarm/M138/cluster/job.sh REQ OUT
# REQ: PLANE36 PLANE37 PLANE38 PLANE39 (dense probe, generic plane 3:1:5:2:7:4 of the three-parameter core)
#      AFFW PLANEELIM (msolve -e 5 on that plane's generic affine line W, on the plane itself)
#      HLINE57 HLINE23 HAFFW HELIM (msolve -e 14 on the h0 = 0 core: lines (g0,s0) = x(5,7), x(2,-3); generic affine
#      line W; the whole core)
# Threads = SLURM_CPUS_PER_TASK; memory cap for msolve = SLURM_MEM_PER_NODE (MB) less 8 GB. Exit 3: no answer.
set -u
REQ=$1; OUT=$2; mkdir -p "$OUT"
NT=${SLURM_CPUS_PER_TASK:-4}; MEMGB=$(( ${SLURM_MEM_PER_NODE:-16384} / 1024 - 8 ))
KW=s1v=3,nr2=2,nr3=4,ni2=3,ni3=5
LW=s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13
T=; [ -x /usr/bin/time ] && T='/usr/bin/time -v'
echo "M138 $REQ: $NT threads, msolve cap $MEMGB GB, out $OUT"
case $REQ in
  PLANE[0-9][0-9]) D=${REQ#PLANE}
    bash swarm/M138/cluster/gen.sh "$OUT" plane || exit 1
    OMP_WAIT_POLICY=ACTIVE $T python swarm/M138/probe.py "$OUT/core_plane.pkl" $D --w $KW,t=1,u=1 --s32 \
      --threads $NT --maxgb 1400 --work "$OUT/work_D$D" --json "$OUT/K$D.json" --lin 3:1,5:2,7:4 ;;
  AFFW|PLANEELIM)
    bash swarm/M138/cluster/gen.sh "$OUT" plane || exit 1
    if [ $REQ = AFFW ]; then X="--sub 1:3:4:-2:5:2 --expect 79efc962a1d9bf4d"; else X="--expect e675cda28206ff9c"; fi
    $T python swarm/M138/elim.py "$OUT/core_plane.pkl" "$OUT/$REQ" --w $KW $X --elim-drl 0 \
      --threads $NT --timeout 42000 --maxgb $MEMGB ;;
  HLINE57|HLINE23|HAFFW|HELIM)
    bash swarm/M138/cluster/gen.sh "$OUT" h0 || exit 1
    case $REQ in
      HLINE57) X="--sub 5:0:7:0:0:1 --expect b6e71b7c43a23130" ;;
      HLINE23) X="--sub 2:0:-3:0:0:1 --expect 47e7ffec99925223" ;;
      HAFFW)   X="--sub 1:3:4:-2:5:2 --expect 210a9d18bf79d8a0" ;;
      HELIM)   X="--expect 3a881926079c608f" ;;
    esac
    $T python swarm/M138/elim.py "$OUT/core_h0_65521.pkl" "$OUT/$REQ" --w $LW $X --elim-drl 0 \
      --threads $NT --timeout 42000 --maxgb $MEMGB ;;
  *) echo "unknown request $REQ"; exit 2 ;;
esac
