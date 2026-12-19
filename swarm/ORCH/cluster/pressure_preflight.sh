#!/usr/bin/env bash
# From the cluster checkout. No builds, writes only in a temporary directory.
# Use --stdin with the join tar before staging, or no arguments after staging.
set -euo pipefail
if [[ $# -gt 1 || ( $# -eq 1 && $1 != --stdin ) ]]; then
  echo "Usage: $0 [--stdin]" >&2
  exit 2
fi
exec python3 -B swarm/ORCH/cluster/pressure_join.py "$PWD" "$@"
