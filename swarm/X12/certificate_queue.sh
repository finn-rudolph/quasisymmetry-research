#!/usr/bin/env bash
set -euo pipefail
export MALLOC_ARENA_MAX=2
SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/certificate_bounds.py > swarm/X12/runs/optimized_extension_minimum.txt 2>&1
X12_CENTERED=1 SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/row_certificate.py swarm/X12/runs/optimized_certificate_center.json optimized_row_certificate > swarm/X12/runs/optimized_row_certificate.txt 2>&1
X12_CENTERED=1 SW_TIMEOUT=900 swarm/sw run X12 swarm/X12/row_certificate.py swarm/X3/runs/certcenter_decimal.json row_certificate_centered > swarm/X12/runs/row_certificate_centered.txt 2>&1
