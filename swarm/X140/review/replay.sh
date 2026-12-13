#!/usr/bin/env bash
# Run from the repository root. Copy the tracked scripts and evidence before comparing.
set -euo pipefail
export SW_THREADS=1 SW_CORES=0-3 SW_MEM_GB=3 SW_TIMEOUT=240 SW_ULIMIT=1
export MALLOC_ARENA_MAX=2
d=swarm/X140
target=$(mktemp -d "$d/review/copy.XXXXXX")
trap 'rm -rf -- "$target"' EXIT
mkdir "$target/brief"
for src in "$d/"{,brief/}*.{txt,py} "$d"/replay.sh; do
    git ls-files --error-unmatch "$src" >/dev/null
    cp "$src" "$target/${src#"$d/"}"
done
git diff --exit-code HEAD -- "$d"/*.py "$d"/brief/*.py "$d"/*.txt "$d"/brief/*.txt "$d/replay.sh"
sed -e "s|^lane=.*|lane=$target|" -e '/local output=/a\    SECONDS=0' \
    -e "s/printf 'PASS %s/printf 'PASS %s (%ss)/; /printf 'PASS %s/s/\"\$script\"$/\"\$script\" \"\$SECONDS\"/" \
    -e '/^printf .All/i replay_x140_check moment_residual' "$target/replay.sh" >"$target/driver.sh"
time bash "$target/driver.sh"
