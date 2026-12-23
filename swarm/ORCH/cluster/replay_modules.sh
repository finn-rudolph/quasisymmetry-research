#!/usr/bin/env bash
# Replay every QS module of a saved build through Lean's kernel, one `leanchecker` process per module (orchestrator).
#   bash swarm/ORCH/cluster/replay_modules.sh <saved project> <output directory> <peaks.tsv>...
# <saved project> is a project-<job>/lean-pressure of clean_build.sh; only copied, never built in. The .tsv files are
# clean_build.sh's samples: a module's peak in the build is the estimate of what its replay needs.
# leanchecker loads a module's imports as built and adds the module's own declarations again, checking each. All modules
# together cover the project. Mathlib is taken as built. Results go to <output directory>/modules.tsv (module, exit
# status, s, peak GiB); a restart skips the modules that passed. Exit 0 only if every module passed.
set -euo pipefail
saved=$(cd "$1" && pwd -P) out=$2; shift 2
mkdir -p "$out"; out=$(cd "$out" && pwd -P)
here=$PWD work=/tmp/orch-replay-${SLURM_JOB_ID:?}
rm -rf "$work"; mkdir -p "$work"/{tmp,packages,toolchain,project/.lake/build}
trap 'cd /; rm -rf "$work"' EXIT
export TMPDIR=$work/tmp LEAN_ABORT_ON_PANIC=1
copy() {  # <from> <to>: a tree of many small files, in parallel
    (cd "$1" && find . -type d -print0) | (cd "$2" && xargs -0 -r mkdir -p)
    (cd "$1" && find . ! -type d -print0 | xargs -0 -r -P 32 -n 100 cp -dp --parents -t "$2")
}
copy "$(readlink -f "$HOME/lean/mathlib_base/.lake/packages")" "$work/packages"
copy "$(ls -d "$HOME"/.elan/toolchains/*"$(sed 's#.*:##' "$saved/lean-toolchain")")" "$work/toolchain"
copy "$saved/.lake/build" "$work/project/.lake/build"
cp "$saved"/{lakefile.toml,lake-manifest.json,lean-toolchain} "$work/project/"
ln -s "$work/packages" "$work/project/.lake/packages"
export PATH="$work/toolchain/bin:$PATH"
cd "$work/project"
LEAN_PATH=$(lake env printenv LEAN_PATH); export LEAN_PATH
echo "copies ready: $(du -sh "$work" | cut -f1), $(lean --version)"
python3 -B "$here/swarm/ORCH/cluster/replay_modules.py" "$saved/QS" "$out/modules.tsv" "$@"
