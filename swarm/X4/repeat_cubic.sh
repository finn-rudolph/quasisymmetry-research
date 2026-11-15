#!/usr/bin/env bash
set -euo pipefail
# One Python process at a time; all logs and artifacts remain in X4.
export SW_TIMEOUT=3600
export M8_PRIME=16777213
swarm/sw run X4 swarm/X4/second_order.py 10 5 cone1 > swarm/X4/runs/second_M10_p16777213_cone1.txt 2>&1
swarm/sw run X4 swarm/X4/cubic_audit.py 10 cone1 > swarm/X4/runs/cubic_audit_M10_p16777213_cone1.txt 2>&1
export M8_PRIME=4194301
swarm/sw run X4 swarm/X4/mhs_tangent.py 10 5 > swarm/X4/runs/tangent_M10_p4194301.txt 2>&1
swarm/sw run X4 swarm/X4/second_order.py 10 5 cone0 > swarm/X4/runs/second_M10_p4194301_cone0.txt 2>&1
swarm/sw run X4 swarm/X4/cubic_audit.py 10 cone0 > swarm/X4/runs/cubic_audit_M10_p4194301_cone0.txt 2>&1
swarm/sw run X4 swarm/X4/second_order.py 10 5 cone1 > swarm/X4/runs/second_M10_p4194301_cone1.txt 2>&1
swarm/sw run X4 swarm/X4/cubic_audit.py 10 cone1 > swarm/X4/runs/cubic_audit_M10_p4194301_cone1.txt 2>&1
printf 'All repeated cubic audits completed.\n'
