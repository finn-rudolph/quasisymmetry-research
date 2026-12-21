#!/bin/bash
# Referee: M45 Floquet form of J^1 at M281's Solov'ev tori (float64 DOP853). Output: m45_mono.txt
cd "$(dirname "$0")/../../.."
R="env SW_CORES=14-15 swarm/sw run M281 swarm/M281/review/m45_mono.py"
$R 1 0.03 1.3 1.8
$R 2 0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.055,0.06,0.065,0.07 1.3 1.8
$R 3 0.03 1.3 1.8
$R 2 0.03 1.0 1.0
$R 2 0.03 1.8 2.6
