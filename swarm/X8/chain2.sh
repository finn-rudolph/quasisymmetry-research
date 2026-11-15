#!/usr/bin/env bash
set -eu
SW_TIMEOUT=1200 swarm/sw run X8 swarm/X8/vacuum_tower.py 2 7 swarm/X8/runs/mild_N2_nf7.pkl --amp .015 --zamp=-.015 --eta=-.9 --seed-amp .015 --accurate-axis --sigma-seed --fiber-start --iters 200 --seg 25 --solver gn --rcond 1e-8 > swarm/X8/runs/mild_N2_nf7.txt 2>&1
SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 3 7 swarm/X8/runs/mild_N3_nf7_w01.pkl --input swarm/X8/runs/mild_N2_nf7.pkl --amp .015 --zamp=-.015 --eta=-.9 --fiber-start --new-weight .01 --iters 500 --seg 50 --solver gn --rcond 1e-8 > swarm/X8/runs/mild_N3_nf7_w01.txt 2>&1
