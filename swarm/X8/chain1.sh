#!/usr/bin/env bash
set -eu
SW_TIMEOUT=1200 swarm/sw run X8 swarm/X8/vacuum_tower.py 2 15 swarm/X8/runs/qa_fixed_N2_nf15.pkl --fixed-axis --first-order --eta=-.9 --accurate-axis --sigma-seed --fiber-start --iters 150 --seg 25 --solver gn > swarm/X8/runs/qa_fixed_N2_nf15.txt 2>&1
SW_TIMEOUT=1200 swarm/sw run X8 swarm/X8/vacuum_tower.py 2 9 swarm/X8/runs/qa_N2_nf9.pkl --amp .045 --zamp=-.045 --eta=-.9 --accurate-axis --sigma-seed --fiber-start --iters 300 --seg 50 --solver gn > swarm/X8/runs/qa_N2_nf9.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 3 9 swarm/X8/runs/qa_N3_nf9_w01.pkl --input swarm/X8/runs/qa_N2_nf9.pkl --amp .045 --zamp=-.045 --eta=-.9 --fiber-start --new-weight .01 --iters 400 --seg 50 --solver gn > swarm/X8/runs/qa_N3_nf9_w01.txt 2>&1
