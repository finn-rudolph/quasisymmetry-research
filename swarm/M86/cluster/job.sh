#!/usr/bin/env bash
# Last updated 2026-11-25 13:38 by M86 (Claude Fable 5.2)
# M86 cluster driver (line g0 = 6). Run from the repository root with python (python-flint), msolve 0.11 and Singular
# on PATH and the repository root on PYTHONPATH (swarm/ORCH/cluster/shell_job.sbatch M86 '<this command>').
# Inputs are regenerated through swarm/M83/cluster/job.sh gen (needs swarm/M52/work/core_iia_L10_nr2_top_allow.json).
# Scratch: $M86_SCRATCH (default swarm/M86/scratch, git-ignored). The result of every job is its stdout.
#
#   job.sh vert P UNIT K T0 TH TMO     swarm/M86/work/vert.py: the (t - T0)-torsion of the family Sbar/(Ibar + theta^K)
#                                      modulo P and whether it meets BB_1 (theorem.md Sec. 4); TH msolve threads,
#                                      TMO seconds per msolve run. M86_BLOCK=1: block order instead of degrevlex.
#   job.sh vert2 P UNIT K T0 TH TMO [FLIST]   swarm/M86/work/vert2.py: hypothesis (V2) of Proposition V: does a vertical
#                                      associated prime over T0 lie in BB_1? (reuses the bases of vert in the same scratch)
# M86_SING_GB (default 100) and M86_SING_TMO (default 40000 s): limits of each Singular run.
set -u
S=${M86_SCRATCH:-swarm/M86/scratch}; mkdir -p "$S"
export M86_SCRATCH="$S" M86_SYS="$S" M86_CORES="" M86_MSOLVE=${M86_MSOLVE:-msolve} M83_SCRATCH="$S"
export M86_SING_GB=${M86_SING_GB:-100} M86_SING_TMO=${M86_SING_TMO:-40000}
gen() { [ -s "$S/g6_N10_$1.json" ] || swarm/M83/cluster/job.sh gen "$1" > "$S/gen_$1.log" 2>&1 || { echo "gen failed for p = $1"; tail -3 "$S/gen_$1.log"; exit 2; }; }
mode=${1:-}; shift || true
echo "== M86 job.sh $mode $*; $(date '+%Y-%m-%d %H:%M'); msolve $(command -v msolve)"
case $mode in
  vert)
    P=$1; gen "$P"
    echo "input: sha256 $(sha256sum "$S/g6_N10_$P.json" | cut -c1-16) (65521: 1ac4ce6cdf43872d; 65519: 0f09dbe751965591)"
    python swarm/M86/work/vert.py "$P" "$2" "$3" "$4" "$5" "$6" ;;
  vert2)
    P=$1; gen "$P"
    echo "input: sha256 $(sha256sum "$S/g6_N10_$P.json" | cut -c1-16) (65521: 1ac4ce6cdf43872d; 65519: 0f09dbe751965591)"
    python swarm/M86/work/vert2.py "$P" "$2" "$3" "$4" "$5" "$6" "${7:-}" ;;
  *) sed -n '2,14p' "$0"; exit 64 ;;
esac
