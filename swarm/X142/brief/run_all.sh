#!/bin/bash
# X142 brief first test: regenerate kernel_scan.txt and outboard_hp.txt (from the repository root).
set -o pipefail
SW_TIMEOUT=3000 swarm/sw run X142 swarm/X142/brief/kernel_scan.py 2>&1 | grep -v 'Warning\|q_R = \|a_R = \|^\[sw\] ' > swarm/X142/brief/kernel_scan.txt
echo "exit ${PIPESTATUS[0]}" >> swarm/X142/brief/kernel_scan.txt
: > swarm/X142/brief/outboard_hp.txt
for args in "10.0 8 160 256" "10.0 16 300 320" "3.0 8 180 256" "3.0 12 260 256" "3.0 16 360 320" \
            "2.0 4 120 256" "2.0 8 200 256" "2.0 12 320 320" "1.5 6 160 256" "1.5 8 240 256" \
            "1.2 6 240 256" "1.2 8 340 320"; do
  echo "== outboard_hp.py $args" >> swarm/X142/brief/outboard_hp.txt
  SW_TIMEOUT=1800 swarm/sw run X142 swarm/X142/brief/outboard_hp.py $args 2>&1 | grep -v '^\[sw\] ' >> swarm/X142/brief/outboard_hp.txt
  echo "exit ${PIPESTATUS[0]}" >> swarm/X142/brief/outboard_hp.txt
done
