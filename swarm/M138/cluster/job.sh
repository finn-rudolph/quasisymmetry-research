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
    # every homogenised generator is even in kappa (swarm/M138/kparity.py), so the kappa-odd block at D is kappa
    # times the even block at D - 1: PLANE36 runs both (its odd block checks K_35 = 0), later degrees the even one
    PAR=0; [ $D = 36 ] && PAR=both
    bash swarm/M138/cluster/gen.sh "$OUT" plane || exit 1
    OMP_WAIT_POLICY=ACTIVE $T python swarm/M138/probe.py "$OUT/core_plane.pkl" $D --w $KW,t=1,u=1 --s32 --parity $PAR \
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
  HLPROBE)   # dense probe on the h0 = 0 core's line (g0, s0) = x (5, 7), even kappa block, D = 27, 28, .. until K_D != 0
    bash swarm/M138/cluster/gen.sh "$OUT" h0 || exit 1
    python swarm/X69/brief/restrict.py "$OUT/core_h0_65521.pkl" 5:7:0 "$OUT/core_h0_line57.pkl" || exit 1
    python swarm/M138/corehash.py "$OUT/core_h0_line57.pkl" 23d9c529ad6b9779 || exit 1
    for D in $(seq 27 40); do
      if grep -q "RESULT D $D parity 0.*K_D dimension 0 of" "$OUT/HL_D$D.log" 2>/dev/null; then echo "D $D done before (K_D = 0)"; continue; fi
      OMP_WAIT_POLICY=ACTIVE python swarm/M138/probe.py "$OUT/core_h0_line57.pkl" $D --w $LW,t=1 --s32 --parity 0 \
        --threads $NT --maxgb $(( MEMGB - 40 )) --work "$OUT/work" --json "$OUT/HL_K$D.json" > "$OUT/HL_D$D.log" 2>&1
      grep -E "parity|RESULT|DONE|over|failed" "$OUT/HL_D$D.log"
      grep -q "RESULT D $D" "$OUT/HL_D$D.log" || { echo "HLPROBE: stopped at D $D (no result: size or failure)"; exit 3; }
      grep -q "K_D dimension 0 of" "$OUT/HL_D$D.log" || { echo "HLPROBE: LINE DEGREE $D"; exit 0; }
    done ;;
  WSCAN)     # line degree of the line (3,5,7) of the three-parameter core under other weightings, and the universal
             # even-block size at that degree (does the route's fit depend on the Kummer weights?)
    bash swarm/M138/cluster/gen.sh "$OUT" plane || exit 1
    python swarm/X69/brief/restrict.py "$OUT/core_all_65521.pkl" 3:5:7 "$OUT/core_line357.pkl" || exit 1
    python swarm/M138/corehash.py "$OUT/core_line357.pkl" a787efd405d8a7e5 || exit 1
    for W in 3,2,4,3,5 1,1,1,1,1 2,1,3,2,5 2,1,3,2,4 1,1,2,1,2 2,2,2,2,2 4,3,5,4,6 3,3,3,3,3 5,3,7,5,9 6,4,8,6,10; do
      IFS=, read a b c d e <<< "$W"; WW=s1v=$a,nr2=$b,nr3=$c,ni2=$d,ni3=$e
      python swarm/M138/elim.py "$OUT/core_line357.pkl" "$OUT/w$W" --w $WW --elim-drl 0 --threads $NT --timeout 3000 \
        --maxgb $MEMGB > "$OUT/w$W.log" 2>&1
      L=$(grep -oP "PURE DEGREE \K\d+" "$OUT/w$W.log")
      echo "WSCAN w=$W: $(grep -E 'BASIS|NO ANSWER' "$OUT/w$W.log" | head -1 | cut -c1-160) | line degree ${L:-none}"
      [ -n "$L" ] && python swarm/M138/sizes_even.py "$OUT/core_all_65521.pkl" $L $((L + 3)) --w $WW,t=1,u=1,v=1 | grep "even block"
    done ;;
  PLANESEQ)  # the plane's pure degree D_P: even block at D = 38, 39, .. until K_D != 0 (K_37 = 0 known: PLANE37)
    bash swarm/M138/cluster/gen.sh "$OUT" plane || exit 1
    for D in $(seq 38 42); do
      if grep -q "RESULT D $D parity 0.*K_D dimension 0 of" "$OUT/PS_D$D.log" 2>/dev/null; then echo "D $D done before (K_D = 0)"; continue; fi
      OMP_WAIT_POLICY=ACTIVE python swarm/M138/probe.py "$OUT/core_plane.pkl" $D --w $KW,t=1,u=1 --s32 --parity 0 \
        --threads $NT --maxgb $(( MEMGB - 40 )) --work "$OUT/work" --json "$OUT/PS_K$D.json" --lin 3:1,5:2,7:4 > "$OUT/PS_D$D.log" 2>&1
      grep -E "parity|RESULT|DONE|over|failed|gcd|products" "$OUT/PS_D$D.log"
      grep -q "RESULT D $D" "$OUT/PS_D$D.log" || { echo "PLANESEQ: stopped at D $D (no result: size or failure)"; exit 3; }
      grep -q "K_D dimension 0 of" "$OUT/PS_D$D.log" || { echo "PLANESEQ: PLANE DEGREE $D"; exit 0; }
    done ;;
  HPROBESEQ) # the h0 = 0 core's pure degree D_H (its plane is its universal problem): even block, D = 30, 31, ..
    bash swarm/M138/cluster/gen.sh "$OUT" h0 || exit 1
    for D in $(seq 30 36); do
      if grep -q "RESULT D $D parity 0.*K_D dimension 0 of" "$OUT/HS_D$D.log" 2>/dev/null; then echo "D $D done before (K_D = 0)"; continue; fi
      OMP_WAIT_POLICY=ACTIVE python swarm/M138/probe.py "$OUT/core_h0_65521.pkl" $D --w $LW,t=1,u=1 --s32 --parity 0 \
        --threads $NT --maxgb $(( MEMGB - 80 )) --work "$OUT/work" --json "$OUT/HS_K$D.json" --cols "$OUT/HS_cols_D$D" > "$OUT/HS_D$D.log" 2>&1
      grep -E "parity|RESULT|DONE|over|failed|gcd|basis form" "$OUT/HS_D$D.log"
      grep -q "RESULT D $D" "$OUT/HS_D$D.log" || { echo "HPROBESEQ: stopped at D $D (no result: size or failure)"; exit 3; }
      grep -q "K_D dimension 0 of" "$OUT/HS_D$D.log" || { echo "HPROBESEQ: PURE DEGREE D_H = $D"; exit 0; }
    done ;;
  *) echo "unknown request $REQ"; exit 2 ;;
esac
