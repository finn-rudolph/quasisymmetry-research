#!/bin/bash
# M128, Job S, stage 1 (about 3 minutes, < 2 GB): generate the msolve inputs of the four configurations in both charts,
# check their sha256 against swarm/M128/cluster/SHA256SUMS.txt, run the positive controls (kill, ctl: exact, -g 2
# -l 2) and print the control read-out. Stage 2 (the decisive runs) reads OUT/in/<tag>_rab.ms (and _main.ms).
#
#   bash swarm/M128/cluster/jobS_prep.sh OUT        (from the repository root, conda env qs; OUT e.g. ../out/M128/JOBS)
#
# Writes OUT/in/<tag>_{main,rab,ctl,kill}.ms and OUT/ans/<tag>_{kill,ctl}.ms.{answer,log}, tag = s<seed>_p<p>_K12_g4
# (chart k, gam, bet, rho) and s<seed>_p<p>_K12_xbz_g4 (the quotient chart X, B, Z, rho; gen_jobS.py --chart xbz).
# Exit status: 0 = inputs as expected and all eight controls OK; 4 = an input differs from the tested one (sha256);
# 2 = the generator failed; 1 = a control failed or has no answer. Stage 2 must not be read if this is not 0.
set -u
OUT=${1:?usage: jobS_prep.sh OUT}
ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)
cd "$ROOT" || exit 64
PY=${PYTHON:-python}
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}" PYTHONDONTWRITEBYTECODE=1
mkdir -p "$OUT/in" "$OUT/ans"
echo "jobS_prep: host $(hostname) start $(date -Is) commit $(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null)"
"$PY" -c 'import flint, sympy, sys; print("python", sys.version.split()[0], "python-flint", flint.__version__, "sympy", sympy.__version__)'
for sp in "7 65537" "7 65521" "13 65537" "13 65521"; do
  set -- $sp
  for chart in "" xbz; do
    "$PY" swarm/M128/gen_jobS.py --seed "$1" --p "$2" --K 12 --gw 4 --kinds main,rab,ctl,kill ${chart:+--chart $chart} \
      --out "$OUT/in" || { echo "jobS_prep: GENERATOR FAILED (seed $1, p $2, chart ${chart:-k,gam,bet,rho})"; exit 2; }
  done
done
if ! (cd "$OUT/in" && sha256sum -c "$ROOT/swarm/M128/cluster/SHA256SUMS.txt"); then
  echo "jobS_prep: INPUTS DIFFER from the tested ones (sha256 above): do not run stage 2"; exit 4
fi
TAGS="s7_p65537_K12_g4 s7_p65521_K12_g4 s13_p65537_K12_g4 s13_p65521_K12_g4"
TAGS="$TAGS s7_p65537_K12_xbz_g4 s7_p65521_K12_xbz_g4 s13_p65537_K12_xbz_g4 s13_p65521_K12_xbz_g4"
CTL=(); for t in $TAGS; do CTL+=("$OUT/in/${t}_kill.ms" "$OUT/in/${t}_ctl.ms"); done
bash qslib/cluster/gen_solve.sh -G g2 -l 2 -t 600 -j "${SLURM_CPUS_PER_TASK:-4}" -o "$OUT/ans" -- "${CTL[@]}"
"$PY" swarm/M128/readout.py "$OUT/ans" $TAGS | tee "$OUT/prep_readout.txt"
n=$(grep -c '^   control: OK' "$OUT/prep_readout.txt")
echo "jobS_prep: controls OK: $n of 8; end $(date -Is)"
[ "$n" -eq 8 ] || { echo "jobS_prep: CONTROL FAILED: do not read stage 2"; exit 1; }
exit 0
