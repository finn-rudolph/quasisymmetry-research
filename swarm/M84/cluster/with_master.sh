#!/bin/bash
# Last updated 2026-11-25 08:42 by M91 (Claude Opus 5.5)
# Run a command with this node's msolve master build first on PATH: the build qslib.msolve admits (the CPU type as in
# swarm/ORCH/cluster/shell_job.sbatch, ~/opt/msolve-master-<cpu>, commit 0ae16f24, with a pass of the master suite in
# qslib/msolve_passes.jsonl). Since M91 shell_job.sbatch puts that build on PATH itself; this wrapper is kept for old
# command lines and refuses (exit 5) when no admitted build exists, instead of running an unchecked one.
# Usage (inside a job of shell_job.sbatch, from the root of a checkout): bash swarm/M84/cluster/with_master.sh <command> [args ...]
# Note: master's `msolve -V` still prints 0.11.0; the line below records which binary ran.
MS=$(PYTHONPATH=$PWD${PYTHONPATH:+:$PYTHONPATH} python -B -m qslib.msolve which 2>/dev/null) || {
  echo "with_master: refused: $(PYTHONPATH=$PWD${PYTHONPATH:+:$PYTHONPATH} python -B -m qslib.msolve which 2>&1 | tail -1 | cut -c1-400)"; exit 5; }
export PATH=$(dirname "$MS"):$PATH
echo "with_master: msolve = ${MS/#$HOME/\~} (sha256 $(sha256sum "$MS" | cut -c1-16)), cpu$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2)"
exec "$@"
