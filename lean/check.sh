#!/usr/bin/env bash
# The check of the Lean project (lean/README.md, The check); the work is done by check.py next to it.
# On the workstation always through swarm/sw lean (memory cap, cores, timeout, toolchain on the path):
#   swarm/sw lean <ID> lean/check.sh [--comparator [--paranoid]]  the check: exit 0 pass, 1 fail, 3 unfinished
#   swarm/sw lean <ID> lean/check.sh blind <files> -o <dir>         the blind packet (<files> relative to lean/,
#                                                                   <dir> relative to the checkout's root)
#   swarm/sw lean <ID> lean/check.sh selftest [<case> ...]          the planted errors of check_tests/
# On the cluster, inside the lane's job: cd lean && ./check.sh ...
cd "$(dirname "${BASH_SOURCE[0]}")" || exit 2
exec python3 ./check.py "$@"
