#!/usr/bin/env bash
# Last updated 2026-11-24 11:00 by the orchestrator (Claude Opus 5.5)
# M83's Lemma G' reconstruction (swarm/M83/cluster/job.sh recon) with MORE 31-bit primes than M83's lists hold
# (CRT28 + CRT_MORE in swarm/M83/work/units.sh: 72 primes, bound 1116 bits; M83/RECON72 Bn failed there, 11-24).
# Same steps as `job.sh recon`: line systems per prime (job.sh gen), exact rows (chart72Q.py, rows_full.py), then
# swarm/M83/work/trecon.py (families per prime, CRT + rational reconstruction, validation at 65521, 65519, 1000003,
# Singular over Q(t)). The primes: CRT28, CRT_MORE, then the next primes below CRT_MORE's smallest, NTOTAL in all.
# Usage, from the root of a (pinned) checkout, M83_SCRATCH set (existing families, systems and rows there are reused):
#   sbatch ... swarm/ORCH/cluster/shell_job.sbatch M83 'M83_SCRATCH=<dir> swarm/ORCH/cluster/m83_recon_more.sh UNIT K NTOTAL TH TMO'
set -u
. swarm/M83/work/units.sh
UNIT=$1; K=$2; N=$3; TH=$4; TMO=$5
S=${M83_SCRATCH:?set M83_SCRATCH}; mkdir -p "$S"; export M83_SCRATCH
export M83_SING_KB=${M83_SING_KB:-60000000} M83_SING_TMO=${M83_SING_TMO:-40000}   # as in job.sh
v=U_$UNIT; SPEC=${!v:-}; ORDER=${ORD[$UNIT]:-}
[ -n "$SPEC" ] && [ -n "$ORDER" ] || { echo "unknown unit $UNIT"; exit 64; }
BASE="$CRT28,$CRT_MORE"
EXTRA=$(python -c "
from sympy import prevprime
base = [int(x) for x in '$BASE'.split(',')]; q = min(base); out = []
while len(base) + len(out) < $N:
    q = prevprime(q); out.append(q)
print(','.join(map(str, out)))")
CRT=$(echo "$BASE${EXTRA:+,$EXTRA}" | cut -d, -f1-"$N")
VAL=65521,65519,1000003
echo "== m83_recon_more $UNIT k=$K: $(echo "$CRT" | tr ',' '\n' | wc -l) CRT primes (smallest $(echo "$CRT" | tr ',' '\n' | sort -n | head -1)); $(date '+%Y-%m-%d %H:%M')"
for P in ${VAL//,/ } ${CRT//,/ }; do
  swarm/M83/cluster/job.sh gen "$P" > "$S/gen_last.log" 2>&1 || { echo "gen failed for p = $P"; tail -3 "$S/gen_last.log"; exit 2; }
done
echo "line systems ready: $(date '+%H:%M')"
[ -s "$S/g6_N10_Q.json" ] || M72_SCR="$S" python swarm/M83/work/chart72Q.py --chart N --ratio 1 --stage 10 --p 0 \
  --line 0,1,6,0 --out g6_N10_Q --json "$S/g6_N10_Q.json" > "$S/genQ.log" 2>&1 || { echo "exact generator failed"; tail -3 "$S/genQ.log"; exit 2; }
echo "exact rows: sha256 $(sha256sum "$S/g6_N10_Q.json" | cut -c1-16) (local: 248c1ead32914174)"
[ -s "$S/rows_Q_full.json" ] || python swarm/M83/work/rows_full.py "$S/g6_N10_Q.json" "$S/rows_Q_full.json"
M83_THREADS=$TH M83_FAM_TMO=$TMO M83_ORDER=$ORDER python swarm/M83/work/trecon.py "$S" "$UNIT" "$SPEC" "$K" \
  "$S/rows_Q_full.json" "$CRT" "$VAL"
