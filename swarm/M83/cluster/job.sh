#!/usr/bin/env bash
# Last updated 2026-11-24 10:17 by M83 (Claude Fable 5.2)
# M83 cluster/local driver for the units of stratum (a) on the line g0 = 6 (theorem.md Sec. 8, 9). Run from the
# repository root with python (python-flint, sympy), msolve and Singular on PATH and the repository root on PYTHONPATH
# (swarm/ORCH/cluster/shell_job.sbatch M83 '<this command>' does that). Inputs are regenerated: the generators need
# swarm/M52/work/core_iia_L10_nr2_top_allow.json (git-ignored, 22 MB, sha256 f45b0a4addfcc69e...).
# Scratch (systems, msolve files, pickles of the family bases): $M83_SCRATCH, default swarm/M83/scratch (git-ignored).
# The result is what the scripts print; nothing else has to be kept.
#
#   job.sh gen    P                         the line system g6_N10_P.json (swarm/M72/prior/chart72.py), if missing
#   job.sh fam    P UNIT K TH TMO           block-order family of J_K = I + theta^K modulo P (tfam.py)
#   job.sh t1fam  P UNIT K TH TMO           (T1) by families: J_K and J_(K+1); prints both and whether the minimal
#                                           leading monomials agree
#   job.sh cert   P UNIT K TH TMO [EXTRA [INV]]  (T1) by a certificate D(t) theta^K in I + theta^(K+1) (t1cert.py);
#                                           EXTRA "U" or "U;Y": localised at the points where these vanish;
#                                           INV "h": on the open set h != 0
#   job.sh fams   UNIT K TH TMO I0 I1       the families J_K at the primes number I0..I1-1 of the list (0-based; the list:
#                                           65521, 65519, 1000003, then the 72 31-bit primes); existing pickles are kept
#   job.sh recon  UNIT K NCRT TH TMO        Lemma G' over Q(t) (trecon.py) with the first NCRT 31-bit primes and the
#                                           validation primes 65521, 65519, 1000003; missing families are computed
#   job.sh corner P SPECNAME                the zero set of the chart ideal on {all boundary variables = 0} over the
#                                           whole line (corner.py, line mode)
# TH = msolve threads, TMO = seconds per msolve run. Variable orders: ORD in work/units.sh.
set -u
. swarm/M83/work/units.sh
S=${M83_SCRATCH:-swarm/M83/scratch}; mkdir -p "$S"
export M83_SING_KB=${M83_SING_KB:-60000000} M83_SING_TMO=${M83_SING_TMO:-40000}
VAL="65521,65519,1000003"; ALLCRT="$CRT28,$CRT_MORE"
gen() {
  [ -s "$S/g6_N10_$1.json" ] && return 0
  local tmp="$S/gen_$1_$$"
  M72_SCR="$S" python swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10 --p "$1" --line 0,1,6,0 --out "gen_$1_$$" --json "$tmp.json" > "$tmp.log" 2>&1 \
    || { echo "generator failed for p = $1:"; tail -3 "$tmp.log"; exit 2; }
  mv "$tmp.json" "$S/g6_N10_$1.json"; rm -f "$tmp.log" "$S/gen_$1_$$.ms"
}
spec() { local v="U_$1"; SPEC=${!v:-}; [ -n "$SPEC" ] || { echo "unknown unit $1"; exit 64; }; ORDER=${ORD[$1]:-}; [ -n "$ORDER" ] || { echo "no variable order for $1"; exit 64; }; }
mode=${1:-}; shift || true
echo "== job.sh $mode $*; $(date '+%Y-%m-%d %H:%M'); msolve $(command -v msolve)"
case $mode in
  gen) gen "$1" ;;
  fam)
    P=$1; spec "$2"; gen "$P"
    M83_ORDER=$ORDER python swarm/M83/work/tfam.py "$S/g6_N10_$P.json" "$P" "$2" "$SPEC" "$3" "$S" "$4" "$5" ;;
  t1fam)
    P=$1; spec "$2"; gen "$P"; K=$3
    for kk in $K $((K + 1)); do
      M83_ORDER=$ORDER python swarm/M83/work/tfam.py "$S/g6_N10_$P.json" "$P" "$2" "$SPEC" "$kk" "$S" "$4" "$5" | tee "$S/t1fam_$2_${P}_$kk.out"
    done
    a=$(grep -o 'sha256 [0-9a-f]*' "$S/t1fam_$2_${P}_$K.out" | head -1); b=$(grep -o 'sha256 [0-9a-f]*' "$S/t1fam_$2_${P}_$((K + 1)).out" | head -1)
    if [ -n "$a" ] && [ "$a" = "$b" ]; then echo "T1FAM $2 k=$K p=$P: SAME minimal leading monomials for J_$K and J_$((K + 1)) ($a): (T1) holds off the roots of the leading coefficients of both families"
    elif [ -n "$a" ] && [ -n "$b" ]; then echo "T1FAM $2 k=$K p=$P: DIFFERENT minimal leading monomials ($a / $b): k = $K is not the order over the generic point of the line"
    else echo "T1FAM $2 k=$K p=$P: unfinished (a family gave no answer)"; exit 1; fi ;;
  cert)
    P=$1; spec "$2"; gen "$P"
    M83_EXTRA=${6:-} M83_INV=${7:-} M83_ORDER=$ORDER python swarm/M83/work/t1cert.py "$S/g6_N10_$P.json" "$P" "$2" "$SPEC" "$3" "$S" "$4" "$5" 400 ;;
  fams)
    spec "$1"; K=$2; i=0
    for P in ${VAL//,/ } ${ALLCRT//,/ }; do
      if [ $i -ge "$5" ] && [ $i -lt "$6" ]; then
        if [ -s "$S/tfam_g6_${P}_$1_k$K.pkl" ]; then echo "prime $P: family present"; else
          gen "$P"; M83_ORDER=$ORDER python swarm/M83/work/tfam.py "$S/g6_N10_$P.json" "$P" "$1" "$SPEC" "$K" "$S" "$3" "$4" | cut -c1-300; fi
      fi
      i=$((i + 1))
    done ;;
  recon)
    spec "$1"; K=$2; N=$3
    CRT=$(echo "$ALLCRT" | cut -d, -f1-"$N")
    for P in ${VAL//,/ } ${CRT//,/ }; do gen "$P"; done
    [ -s "$S/g6_N10_Q.json" ] || M72_SCR="$S" python swarm/M83/work/chart72Q.py --chart N --ratio 1 --stage 10 --p 0 --line 0,1,6,0 --out g6_N10_Q --json "$S/g6_N10_Q.json" > "$S/genQ.log" 2>&1 || { echo "exact generator failed"; tail -3 "$S/genQ.log"; exit 2; }
    echo "exact rows: sha256 $(sha256sum "$S/g6_N10_Q.json" | cut -c1-16) (local: 248c1ead32914174)"
    python swarm/M83/work/rows_full.py "$S/g6_N10_Q.json" "$S/rows_Q_full.json"
    M83_THREADS=$4 M83_FAM_TMO=$5 M83_ORDER=$ORDER python swarm/M83/work/trecon.py "$S" "$1" "$SPEC" "$K" "$S/rows_Q_full.json" "$CRT" "$VAL" ;;
  corner)
    P=$1; spec "$2"; gen "$P"
    python swarm/M83/work/corner.py "$S/g6_N10_$P.json" "$P" "$SPEC" line "$S" ;;
  *) sed -n '2,24p' "$0"; exit 64 ;;
esac
rc=$?
echo "== end rc=$rc $(date '+%Y-%m-%d %H:%M')"
exit $rc
