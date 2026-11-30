#!/usr/bin/env bash
# M123: generator for the cluster (and the workstation): M119's residual numerators, then msolve inputs of the
# stage-10 system on families of the weighted parameter space (lane/param_system.py), guards reweighted to g = 4.
#
# usage (from the repository root, python3 with python-flint, Singular on PATH):
#   bash swarm/M123/lane/gen_cluster.sh OUTDIR PRIME
# writes OUTDIR/full_residuals.txt (sha256 checked: f75c7748...) and, for each family below, OUTDIR/<tag>_p<PRIME>.ms
# (guard weight 1) and OUTDIR/<tag>_p<PRIME>_zg4.ms (guard weight 4), each linted, with their sha256.
#   plane1gs : (h, g, s, eps) = (1, a, b, 1)   the plane h = 1 (the brief's example), guards a, b       (g s != 0)
#   cone_hs  : (h, g, s, eps) = (1, a, 1, c)   the plane h = s through the origin, guards a, c          (g eps != 0)
#   chart_h1 : (h, g, s, eps) = (1, a, b, c)   every (h, g, s) with h != 0 (g/h, s/h, 1/h^2), guards a, b, c
set -euo pipefail
OUT=$1; P=$2
PY=${PY:-python3}   # the cluster env qs: python3; the workstation: PY=.venv/bin/python (python-flint)
ROOT=$(pwd)
mkdir -p "$OUT/m119"
cp swarm/M119/lane/* "$OUT/m119/"
( cd "$OUT/m119" && $PY "$ROOT/swarm/M119/review/gen_full.py" )
F="$OUT/m119/full_residuals.txt"
echo "f75c7748523b1cda42d96e7c05761142d43a24e9b91af806558f1510d9db8528  $F" | sha256sum -c -
cp "$F" "$OUT/full_residuals.txt"
gen() {   # tag params h g s eps guards
  local tag=$1; shift
  $PY swarm/M123/lane/param_system.py "$F" "$1" "$2" "$3" "$4" "$5" "$OUT/${tag}_p$P.ms" "$P" --guards "$6"
  $PY -B -m qslib.msolve reweight "$OUT/${tag}_p$P.ms" "$OUT/${tag}_p${P}_zg4.ms" --guards 4
}
gen plane1gs a,b 1 a b 1 a,b
gen cone_hs a,c 1 a 1 c a,c
gen chart_h1 a,b,c 1 a b c a,b,c
sha256sum "$OUT"/*.ms
