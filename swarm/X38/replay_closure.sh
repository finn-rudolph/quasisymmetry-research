# Last updated 2026-11-21 10:06 by X38 (Codex)
# Small complete real analogue, same two primes, split/restart interface included.
set -euo pipefail
mkdir -p swarm/X38/work/closure_replay
x38_files=(swarm/M57/runs/D_degasc.json.xz swarm/M57/runs/D_nat.json.xz swarm/M57/runs/D_degasc_rev.json.xz)
export SW_TIMEOUT=600
for x38_pair in 0 1; do
    swarm/sw run X38 swarm/X38/closure.py close "${x38_files[@]}" --prime 2147483647 --chunk 1024 --pair "$x38_pair" \
        --save swarm/X38/work/closure_replay/p1 > "swarm/X38/runs/closure_M57_p1_pair${x38_pair}.txt" 2>&1
done
swarm/sw run X38 swarm/X38/closure.py close "${x38_files[@]}" --prime 2147483647 --chunk 1024 --merge \
    --save swarm/X38/work/closure_replay/p1 > swarm/X38/runs/closure_M57_p1_merge.txt 2>&1
swarm/sw run X38 swarm/X38/closure.py close "${x38_files[@]}" --prime 2147483629 --chunk 1024 \
    --save swarm/X38/work/closure_replay/p2 > swarm/X38/runs/closure_M57_p2.txt 2>&1
