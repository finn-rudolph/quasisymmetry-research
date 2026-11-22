#!/bin/bash
# M70 cluster generator: build the exact cores from git (Q-model -> odd core -> even core EC9 -> composed N; about 3 min,
# 4 processes) into $OUT/tmp, then write the msolve targets of E_T (kernel form, EC9 + N, DRL; swarm/M70/et_line2.py).
#   swarm/M70/cluster/gen_targets.sh OUT TARGET [TARGET ...]     (run from the repository root)
# TARGET is one of
#   L43     the s-line (23, 26, t) mod 43 through the E_T point t = 11 (control: t = 11 must be a solution)
#   L31     the generic s-line (3, 7, t) mod 2147483647 (expected: no solution)
#   P43     the plane h = 23 mod 43 (t = g, u = s) through (23, 26, 11) (control: (g, s) = (26, 11) must occur)
#   P31     the plane h = 1 mod 2147483647 (t = g, u = s)
#   H0_<p>  the guard plane h = 0 mod p (g, s symbolic): h0_{control,chartA,chartB,ET0}_p<p>.ms (swarm/M70/h0_rigid.py)
# Files: $OUT/<TARGET>.ms; the variable order is printed (P targets: z, w0..w3, 5 jets, u, t: "-e 10" eliminates to (u, t)).
set -eu
OUT=$1; shift
mkdir -p "$OUT/tmp"
export M70_TMP="$OUT/tmp"
PY=${PYTHON:-python}
if [ ! -f "$M70_TMP/Ncore_q.pkl" ]; then
  $PY swarm/M70/qmodel.py 15 4
  $PY swarm/M70/oddcore_q.py > "$OUT/oddcore_q.txt"
  $PY swarm/M70/evencore_q.py > "$OUT/evencore_q.txt"
  $PY swarm/M70/evencore_q.py --compose > "$OUT/Ncompose_q.txt"
  $PY swarm/M70/cores_summary.py
fi
for T in "$@"; do
  case $T in
    L43) $PY swarm/M70/et_line2.py 43 23,26,0 0,0,1 --variant ker --write "$OUT/L43.ms" ;;
    L31) $PY swarm/M70/et_line2.py 2147483647 3,7,0 0,0,1 --variant ker --write "$OUT/L31.ms" ;;
    P43) $PY swarm/M70/et_line2.py 43 23,0,0 0,1,0 0,0,1 --variant ker --write "$OUT/P43.ms" ;;
    P31) $PY swarm/M70/et_line2.py 2147483647 1,0,0 0,1,0 0,0,1 --variant ker --write "$OUT/P31.ms" ;;
    H0_*) [ -f "$M70_TMP/h0_chart.pkl" ] || $PY swarm/M70/h0_chart.py > "$OUT/h0_chart.txt"
          $PY swarm/M70/h0_rigid.py "${T#H0_}" --write "$OUT" ;;
    *) echo "unknown target $T" >&2; exit 64 ;;
  esac
done
sha256sum "$OUT"/*.ms
