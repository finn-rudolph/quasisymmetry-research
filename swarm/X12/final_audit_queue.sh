#!/usr/bin/env bash
set -euo pipefail
X12_CENTERED=1 SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/row_certificate.py swarm/X12/runs/optimized_certificate_center.json optimized_row_certificate > swarm/X12/runs/optimized_row_certificate.txt 2>&1
SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/summarize.py > swarm/X12/runs/summary.txt 2>&1
SW_TIMEOUT=120 swarm/sw run X12 swarm/X12/strict_json.py > swarm/X12/runs/strict_json.txt 2>&1
SW_TIMEOUT=120 swarm/sw run X12 swarm/X12/final_check.py > swarm/X12/runs/final_check.txt 2>&1
