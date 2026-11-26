#!/usr/bin/env bash
# M104 generator for the cluster request M104/P1 (swarm/M104/cluster/README.md).
# Last updated 2026-11-26 15:05 by lane M104 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M104/cluster/p1_gen.sh <prime 65521|65519> <OUT dir>
# 1. M88's generator (swarm/M88/cluster/gen.sh <prime> <OUT>; read-only use): (AX)(i) at stage 11 on the plane h0 = 3,
#    weights x1 = (s1v, nr2, nr3, ni2, ni3) = (2,1,3,2,5), guard zg0 weight 1 -> <OUT>/w11h3_<prime>.ms; gen.sh checks
#    its sha256 against the workstation's (83fe8365... at 65521, f85dbd2e... at 65519) and exits 1 on a difference.
# 2. Re-weights it with swarm/M104/prof104.py --rekummer (Kummer substitution, K70, guard included; sound for [1]):
#      <OUT>/w11h3_<prime>_x1g4.ms   zg0 -> zg0^4
#      <OUT>/w11h3_<prime>_x2.ms     the five unknowns squared
#      <OUT>/w11h3_<prime>_x2g2.ms   the five unknowns squared, zg0 -> zg0^2
#      <OUT>/w11h3_<prime>_x2g4.ms   the five unknowns squared, zg0 -> zg0^4
# 3. Lints the four (two exact duplicate rows, M60 Sec. 4: lint warns, harmless) and compares their sha256 with the
#    files made on the workstation on 26 Nov 15:0x (exit 1 on a difference: fail-closed, gen_solve then solves nothing).
set -euo pipefail
P=$1; OUT=$2
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
bash swarm/M88/cluster/gen.sh "$P" "$OUT"
X2=s1v=2,nr2=2,nr3=2,ni2=2,ni3=2
for v in "x1g4 zg0=4" "x2 $X2" "x2g2 $X2,zg0=2" "x2g4 $X2,zg0=4"; do
  set -- $v
  "$PY" -B swarm/M104/prof104.py "$OUT/w11h3_$P.ms" --par t,u --rekummer "$OUT/w11h3_${P}_$1.ms" --w "$2" \
    | sed "s#$OUT/##"
done
"$PY" -m qslib.msolve lint "$OUT"/w11h3_${P}_x*.ms | sed "s#$OUT/##" | tail -2
case $P in
  65521) EXP="x1g4 cdc4b245e2e54bee8451c8466c87eb411ad881b933d9cd7ef33c88c1d3a47c4c
x2 b29a524b55dc700ec35ee929c13d2d69cbfe9bd4bb21c11308707c1c8db911b7
x2g2 426c2fb12d4e35efc2b82163e49f7e80c62cbef24e7d91231f7c7ebd146d729d
x2g4 5aea176a1e39b2f232b8ef15c0ea96122d65d8cf43ab5bffc4a16b24d0606038" ;;
  65519) EXP="x1g4 a0481e5f14b05fb26d4867b85b90a43712abe67547c54dde2e4d110c920341a0
x2 ec967a5948f3711289a24a7b08f2e7396d2b48ed918c770a1ad4cbfb65e4a9df
x2g2 722422c84bbb43f77e68ec15a54959a9f03f00276218e61645c011b29d15b799
x2g4 8d8e678cc0cc09063613355b51e7f3aae53cbba71f03ff41080f689cc44a79b2" ;;
  *) echo "p1_gen: no workstation hashes for prime $P"; exit 1 ;;
esac
while read -r tag h; do
  got=$(sha256sum "$OUT/w11h3_${P}_$tag.ms" | cut -c1-64)
  [ "$got" = "$h" ] || { echo "INPUT HASH MISMATCH w11h3_${P}_$tag.ms: got $got, expected $h"; exit 1; }
  echo "w11h3_${P}_$tag.ms sha256 $got OK"
done <<< "$EXP"
echo "p1_gen: all variant hashes as made on the workstation: OK"
