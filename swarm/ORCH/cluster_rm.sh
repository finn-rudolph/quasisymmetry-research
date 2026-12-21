#!/bin/bash
# Delete files and directories on the cluster (orchestrator only; when: rules/CLUSTER.md, Storage). Usage:
#   swarm/ORCH/cluster_rm.sh [--dry-run] [--inside-job-dir] <path> [...]
#   swarm/ORCH/cluster_rm.sh [--dry-run] --worktree <mhd_name|lean_name> [...]  git worktree remove (a pinned worktree,
#   or a lane's Lean worktree lean_<ID>; added 11 Dec with the user's go)
# <path>: relative to ~/orcd/scratch/orch (e.g. out/M83/RECON72/scr_Bn, mhd/swarm/X38/work/plane_campaign), or
# pool/<path> for ~/orcd/pool/orch/<path>, or home:lean/final_<name>[/<path>] for ~/lean/final_<name>[/<path>] in the
# cluster's home (the comparator's trees; added 12 Dec with the user's go); globs (quoted) are expanded on the cluster.
# Refused (exit 64; if one argument is refused, nothing is deleted):
#   - anything outside ~/orcd/scratch/orch, ~/orcd/pool/orch and ~/lean/final_*; their top levels (out, in, out/<lane>, in/<x>; a
#     regular file directly in out/ is allowed); a
#     checkout or worktree itself (mhd, mhd_*; worktrees only with --worktree) or its .git; a symlink given as a path
#   - a path holding a file git tracks
#   - a path that a queued or running job names (output file, path arguments) or that contains one; a path inside a
#     directory a job names only with --inside-job-dir, and never a <tag>.ckpt or anything in one, except a <tag>.ckpt
#     of an ended run beside the live one of an msolve_ckpt.sbatch job (its live one is <outdir>/<tag>.ckpt from its
#     own arguments; any other job's directory keeps every .ckpt in it)
#   - a worktree that a queued or running job runs in or names
# Each deletion is logged to swarm/.state/cluster_rm.log (time, size, path). Exit: 0 done, 1 a deletion failed, 64
# refused or bad arguments, 75 ssh failed. Written 2026-11-25 by the orchestrator.
set -u
usage() { echo "usage: swarm/ORCH/cluster_rm.sh [--dry-run] [--inside-job-dir | --worktree] <path or worktree> [...]" >&2; exit 64; }
DRY=0; INSIDE=0; MODE=path
while [ $# -gt 0 ]; do
  case $1 in --dry-run) DRY=1 ;; --inside-job-dir) INSIDE=1 ;; --worktree) MODE=worktree ;; -*) usage ;; *) break ;; esac
  shift
done
[ $# -ge 1 ] || usage
for a in "$@"; do case $a in *[[:space:]\'\"\;\&\|\$\`]*) echo "refused: unsafe characters in '$a'" >&2; exit 64 ;; esac; done
REMOTE=$(cat <<'EOS'
set -u
DRY=$1; INSIDE=$2; MODE=$3; shift 3
S=$(readlink -f ~/orcd/scratch)/orch; P=$(readlink -f ~/orcd/pool)/orch; H=$(readlink -f ~/lean)
shopt -s nullglob
show() { local x=$1; case $x in "$S"/*) echo "scratch:${x#$S/}" ;; "$P"/*) echo "pool:${x#$P/}" ;; "$H"/*) echo "home:lean/${x#$H/}" ;; *) echo "(outside)" ;; esac; }
# paths that queued or running jobs name: output files and path-like arguments (resolved), and working directories
refs=(); wds=(); declare -A LIVECK; ids=$(squeue -h -u "$USER" -o %i | paste -sd, -)
if [ -n "$ids" ]; then
  while IFS='|' read -r id wd line; do
    [ -n "$wd" ] || continue
    wds+=("$(readlink -m "$wd")|$id")
    if [[ $line == *msolve_ckpt.sbatch* ]]; then   # its args: <input> <outdir> <tag> <interval> ...: live <outdir>/<tag>.ckpt
      read -r -a tk <<< "${line#*msolve_ckpt.sbatch}"
      od=${tk[1]:-}; case $od in /*) ;; *) od=$wd/$od ;; esac
      [ -n "${tk[2]:-}" ] && LIVECK[$id]=$(readlink -m "$od/${tk[2]}.ckpt")
    fi
    for tok in $line; do
      tok=$(printf '%s' "$tok" | tr -d "\"'();\\\\")
      tok=${tok#*=}
      tok=${tok//\$HOME/$HOME}; case $tok in "~"/*) tok=$HOME/${tok#\~/} ;; esac   # a job's $HOME/... and ~/... paths
      case $tok in */*) ;; *) continue ;; esac
      case $tok in /*) p=$tok ;; *) p=$wd/$tok ;; esac
      refs+=("$(readlink -m "$p")|$id")
    done
  done < <(sacct -X -n -P -j "$ids" -o JobID,WorkDir,SubmitLine%3000)
fi
bad=0; todo=()
check_path() {
  local lit=$1 x rel top r rp id
  if [ -L "$lit" ]; then echo "refused: $(show "$lit") is a symlink"; return 1; fi
  x=$(readlink -m "$lit")
  case $x in "$S"/*) rel=${x#$S/} ;; "$P"/*) rel=${x#$P/} ;;
    "$H"/*) rel=${x#$H/}; [[ $rel =~ ^final_[A-Za-z0-9_]+(/.+)?$ ]] || { echo "refused: $(show "$x"): in home only lean/final_<name>"; return 1; } ;;
    *) echo "refused: $lit is outside scratch/orch, pool/orch and home lean/final_*"; return 1 ;; esac
  [ -e "$x" ] || { echo "refused: $(show "$x") does not exist"; return 1; }
  # A regular file directly in out/ (a loose log, not a lane's directory) may go (the user, 21 Dec).
  if [[ $rel =~ ^(out|in)(/[^/]+)?$ && ! ( $rel =~ ^out/[^/]+$ && -f $x ) ]] || [[ $rel =~ ^mhd[^/]*$ ]] ||
     [[ $rel =~ ^mhd[^/]*/\.git(/|$) ]]; then
    echo "refused: $(show "$x") is a top level, a checkout or its .git"; return 1; fi
  if [[ $rel =~ ^(mhd[^/]*)/(.+)$ ]]; then
    top=${x%%/${BASH_REMATCH[2]}}
    if [ -n "$(git -C "$top" ls-files -- "${BASH_REMATCH[2]}" 2>/dev/null | head -1)" ]; then
      echo "refused: $(show "$x") holds files git tracks"; return 1; fi
  fi
  # live checkpoint directories, resolved (a <tag>.ckpt may be a symlink to pool): never it, in it, or above it
  for id in "${!LIVECK[@]}"; do
    rp=${LIVECK[$id]}
    if [ "$rp" = "$x" ] || [[ $x == "$rp"/* ]] || [[ $rp == "$x"/* ]]; then
      echo "refused: $(show "$x") is, is in or contains job $id's live checkpoint directory $(show "$rp")"; return 1; fi
  done
  for r in "${refs[@]}"; do
    rp=${r%|*}; id=${r##*|}
    if [ "$rp" = "$x" ] || [[ $rp == "$x"/* ]]; then echo "refused: $(show "$x") is or contains $(show "$rp"), named by job $id"; return 1; fi
    if [[ $x == "$rp"/* ]]; then
      if [[ /${x#$rp/} =~ /[^/]*\.ckpt(/|$) ]]; then
        ck=$rp; IFS=/ read -r -a comps <<< "${x#$rp/}"; for c in "${comps[@]}"; do ck=$ck/$c; [[ $c == *.ckpt ]] && break; done
        if [ -z "${LIVECK[$id]:-}" ] || [ "${LIVECK[$id]}" = "$ck" ]; then
          echo "refused: $(show "$x") is in a checkpoint directory of job $id's $(show "$rp")"; return 1; fi
      fi
      if [ "$INSIDE" != 1 ]; then echo "refused: $(show "$x") is inside $(show "$rp"), named by job $id (--inside-job-dir)"; return 1; fi
    fi
  done
  for r in "${wds[@]}"; do
    rp=${r%|*}; id=${r##*|}
    if [ "$rp" = "$x" ] || [[ $rp == "$x"/* ]]; then echo "refused: $(show "$x") contains job $id's working directory"; return 1; fi
  done
  todo+=("$x")
}
check_worktree() {
  local n=$1 x r rp id
  [[ $n =~ ^(mhd|lean)_[A-Za-z0-9_]+$ ]] || { echo "refused: worktree name $n (mhd_<name> or lean_<name>)"; return 1; }
  x=$S/$n
  git -C "$S/mhd" worktree list --porcelain | sed -n 's/^worktree //p' | while read -r w; do readlink -f "$w"; done |
    grep -qx "$x" || { echo "refused: $n is not a worktree of $(show "$S/mhd")"; return 1; }
  for r in "${wds[@]}" "${refs[@]}"; do
    rp=${r%|*}; id=${r##*|}
    if [ "$rp" = "$x" ] || [[ $rp == "$x"/* ]]; then echo "refused: job $id runs in or names $(show "$x")"; return 1; fi
  done
  todo+=("$x")
}
for a in "$@"; do
  if [ "$MODE" = worktree ]; then check_worktree "$a" || bad=1; continue; fi
  case $a in pool/*) t=$P/${a#pool/} ;; home:lean/*) t=$H/${a#home:lean/} ;; /*) t=$a ;; *) t=$S/$a ;; esac
  m=($t)
  [ ${#m[@]} -gt 0 ] || { echo "refused: nothing matches $a"; bad=1; continue; }
  for lit in "${m[@]}"; do check_path "$lit" || bad=1; done
done
[ "$bad" = 0 ] || { echo "nothing deleted"; exit 64; }
for x in "${todo[@]}"; do
  sz=$(du -s --block-size=1M "$x" 2>/dev/null | cut -f1)
  if [ "$DRY" = 1 ]; then echo "would delete ${sz}M $(show "$x")"; continue; fi
  if [ "$MODE" = worktree ]; then git -C "$S/mhd" worktree remove --force "$x" && git -C "$S/mhd" worktree prune
  else rm -rf -- "$x"; fi
  if [ -e "$x" ]; then echo "FAILED ${sz}M $(show "$x")"; bad=1; else echo "deleted ${sz}M $(show "$x")"; fi
done
exit $([ "$bad" = 0 ] && echo 0 || echo 1)
EOS
)
out=$(timeout 1800 ssh -o BatchMode=yes engaging "bash -s -- $DRY $INSIDE $MODE$(printf ' %q' "$@")" <<< "$REMOTE" 2>&1); rc=$?
[ $rc -eq 255 ] || [ $rc -eq 124 ] && { echo "$out" >&2; echo "ssh failed or timed out (rc $rc)" >&2; exit 75; }
out=$(sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g; s#/orcd/pool/[0-9]+/[a-z0-9]+#~/orcd/pool#g; s#/pool/[0-9]+/[a-z0-9]+#~/orcd/pool#g' <<< "$out")
echo "$out"
mkdir -p swarm/.state
grep -E '^(deleted|FAILED) ' <<< "$out" | while read -r l; do echo "$(date '+%F %T') $l" >> swarm/.state/cluster_rm.log; done
case $rc in 0|1|64) exit $rc ;; *) exit 75 ;; esac
