#!/bin/bash
# Last updated 2026-11-23 18:24 by M84 (Claude Opus 5.5)
# Run a command with msolve master (~/opt/msolve-master-<cpu>, built by swarm/M84/cluster/build_master.sh, commit
# 0ae16f24) first on PATH, the CPU type picked as in swarm/ORCH/cluster/shell_job.sbatch (which puts 0.11.0 on PATH).
# Usage (inside a job of shell_job.sbatch): bash swarm/M84/cluster/with_master.sh <command> [args ...]
# Note: master's `msolve -V` still prints 0.11.0; the line below records which binary ran.
if grep -q AuthenticAMD /proc/cpuinfo && grep -q avx512f /proc/cpuinfo; then B=znver4
elif grep -q GenuineIntel /proc/cpuinfo && grep -q avx512ifma /proc/cpuinfo && grep -q amx_tile /proc/cpuinfo; then B=spr
else B=v3; fi
export PATH=$HOME/opt/msolve-master-$B/bin:$PATH
echo "with_master: msolve = msolve-master-$B (commit $(git -C "$HOME/opt/msolve-master-src" log -1 --format=%h 2>/dev/null)), cpu$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2)"
exec "$@"
