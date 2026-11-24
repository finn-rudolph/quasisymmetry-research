#!/usr/bin/env bash
# Last updated 2026-11-24 14:29 by M85 (Claude Fable 5.2)
# M85 cluster/local driver (line g0 = 6; units of swarm/M83/theorem.md Sec. 9 and swarm/M85/work/units85.sh).
# Run from the repository root with python (python-flint, sympy), msolve and Singular on PATH and the repository root
# on PYTHONPATH (swarm/ORCH/cluster/shell_job.sbatch M85 '<this command>'). Inputs are regenerated through
# swarm/M83/cluster/job.sh gen (needs swarm/M52/work/core_iia_L10_nr2_top_allow.json, git-ignored, 22 MB).
# Scratch: $M85_SCRATCH (default swarm/M85/scratch, git-ignored); jobs of one request may share it (pickles).
# The result of every job is its stdout.
#
#   job.sh cert   P UNIT K TH TMO [EXTRA]     (T1) in family form: D(t) theta^K in I + theta^(K+1) + (EXTRA) theta^K
#                                             (swarm/M83/work/t1cert.py; EXTRA "T;U": localised at the corner)
#   job.sh ffams  UNIT K MO NTOTAL TH TMO I0 I1   full Groebner bases of J_K with t a variable (work/ffam.py; MO = drl
#                                             or block) at the primes number I0..I1-1 of the list: 65521, 65519,
#                                             1000003, then NTOTAL 31-bit primes; existing pickles are kept
#   job.sh frecon UNIT K MO NTOTAL TH TMO     (T2) in family form: missing families, reconstruction over Q, Singular
#                                             verification (work/frecon.py)
#   job.sh hprof  UNIT K MO NTOTAL TH TMO [SAMPLE]   the families, then the height profile of a sample of terms
#                                             (work/hprofile.py): how many primes a reconstruction would need
#   job.sh rad    P UNIT TH TMO [t0,t0,...]  (R1) of Lemma R for a corner unit with theta = product: the degrevlex
#                                             basis of J_1 mod P (work/ffam.py), then Singular radical (work/radp.py)
# M85_PAR=<n>: n msolve runs at a time in frecon / hprof (each with TH threads).
# TH = msolve threads, TMO = seconds per msolve run. M85_PKL=<dir>: a second directory with pickles (read only).
set -u
. swarm/M85/work/units85.sh
S=${M85_SCRATCH:-swarm/M85/scratch}; mkdir -p "$S"
export M83_SCRATCH="$S" M83_SING_KB=${M83_SING_KB:-60000000} M83_SING_TMO=${M83_SING_TMO:-40000}
export M85_SING_KB=${M85_SING_KB:-60000000} M85_SING_TMO=${M85_SING_TMO:-80000} M85_G3_TMO=${M85_G3_TMO:-20000}
VAL="65521,65519,1000003"
spec() { local v="U_$1"; SPEC=${!v:-}; [ -n "$SPEC" ] || { echo "unknown unit $1"; exit 64; }; ORDER=${ORD[$1]:-}; [ -n "$ORDER" ] || { echo "no variable order for $1"; exit 64; }; }
gen() { [ -s "$S/g6_N10_$1.json" ] || swarm/M83/cluster/job.sh gen "$1" > "$S/gen_$1.log" 2>&1 || { echo "gen failed for p = $1"; tail -3 "$S/gen_$1.log"; exit 2; }; }
primes() {   # the first $1 CRT primes: CRT28, CRT_MORE, then the next primes below
  python -c "
from sympy import prevprime
base = [int(x) for x in '$CRT28,$CRT_MORE'.split(',')]; q = min(base)
while len(base) < $1:
    q = prevprime(q); base.append(q)
print(','.join(map(str, base[:$1])))"
}
mode=${1:-}; shift || true
echo "== M85 job.sh $mode $*; $(date '+%Y-%m-%d %H:%M'); msolve $(command -v msolve)"
case $mode in
  cert)
    P=$1; spec "$2"; gen "$P"
    echo "input: sha256 $(sha256sum "$S/g6_N10_$P.json" | cut -c1-16) (65521: 1ac4ce6cdf43872d)"
    M83_EXTRA=${6:-} M83_ORDER=$ORDER python swarm/M83/work/t1cert.py "$S/g6_N10_$P.json" "$P" "$2" "$SPEC" "$3" "$S" "$4" "$5" 400 ;;
  ffams)
    spec "$1"; K=$2; MO=$3; CRT=$(primes "$4"); i=0; nf=0; pre=ffam; [ "$MO" = block ] && pre=tfam
    for P in ${VAL//,/ } ${CRT//,/ }; do
      if [ $i -ge "$7" ] && [ $i -lt "$8" ]; then
        if [ -s "$S/${pre}_g6_${P}_$1_k$K.pkl" ]; then echo "prime $P: family present"; else
          gen "$P"; M83_ORDER=$ORDER python swarm/M85/work/ffam.py "$S/g6_N10_$P.json" "$P" "$1" "$SPEC" "$K" "$S" "$MO" "$5" "$6" | cut -c1-300; fi
        [ -s "$S/${pre}_g6_${P}_$1_k$K.pkl" ] && nf=$((nf + 1))
      fi
      i=$((i + 1))
    done
    echo "families: $nf of $(($8 - $7)) present after this job" ;;
  rad)
    P=$1; spec "$2"; gen "$P"
    echo "input: sha256 $(sha256sum "$S/g6_N10_$P.json" | cut -c1-16) (65521: 1ac4ce6cdf43872d)"
    [ -s "$S/ffam_g6_${P}_$2_k1.pkl" ] || M83_ORDER=$ORDER python swarm/M85/work/ffam.py "$S/g6_N10_$P.json" "$P" "$2" "$SPEC" 1 "$S" drl "$3" "$4" | cut -c1-300
    python swarm/M85/work/radp.py "$S/ffam_g6_${P}_$2_k1.pkl" "$P" "${5:-3,6,27/5,12345}" ;;
  frecon|hprof)
    spec "$1"; K=$2; MO=$3; CRT=$(primes "$4"); pre=ffam; [ "$MO" = block ] && pre=tfam
    for P in ${VAL//,/ } ${CRT//,/ }; do gen "$P"; done
    echo "line systems ready: $(date '+%H:%M'); input 65521: sha256 $(sha256sum "$S/g6_N10_65521.json" | cut -c1-16) (local: 1ac4ce6cdf43872d)"
    # families: ${M85_PAR:-1} msolve runs at a time, $5 threads each; existing pickles are kept
    printf '%s\n' ${VAL//,/ } ${CRT//,/ } | M83_ORDER=$ORDER xargs -P "${M85_PAR:-1}" -I{} sh -c \
      '[ -s "$0/$7_g6_{}_$1_k$3.pkl" ] || python swarm/M85/work/ffam.py "$0/g6_N10_{}.json" {} "$1" "$2" "$3" "$0" "$4" "$5" "$6" | cut -c1-300' \
      "$S" "$1" "$SPEC" "$K" "$MO" "$5" "$6" "$pre"
    echo "families: $(ls "$S"/${pre}_g6_*_"$1"_k"$K".pkl 2>/dev/null | wc -l) of $(( $4 + 3 )) present; $(date '+%H:%M')"
    if [ "$mode" = hprof ]; then
      python swarm/M85/work/hprofile.py "$S" "$1" "$K" "$CRT" "$VAL" "$pre" "${7:-3000}"
    else
      [ -s "$S/g6_N10_Q.json" ] || M72_SCR="$S" python swarm/M83/work/chart72Q.py --chart N --ratio 1 --stage 10 --p 0 --line 0,1,6,0 --out g6_N10_Q --json "$S/g6_N10_Q.json" > "$S/genQ.log" 2>&1 || { echo "exact generator failed"; tail -3 "$S/genQ.log"; exit 2; }
      echo "exact rows: sha256 $(sha256sum "$S/g6_N10_Q.json" | cut -c1-16) (local: 248c1ead32914174)"
      [ -s "$S/rows_Q_full.json" ] || python swarm/M83/work/rows_full.py "$S/g6_N10_Q.json" "$S/rows_Q_full.json"
      python swarm/M85/work/frecon.py "$S${M85_PKL:+,$M85_PKL}" "$S" "$1" "$SPEC" "$K" "$S/rows_Q_full.json" "$S" "$CRT" "$VAL" "$pre"
    fi ;;
  *) sed -n '2,24p' "$0"; exit 64 ;;
esac
rc=$?
echo "== end rc=$rc $(date '+%Y-%m-%d %H:%M')"
exit $rc
