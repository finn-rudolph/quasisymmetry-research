#!/bin/bash
# Late referee check of X73 one_slope.md (complex case). From the repository root.
set -e
env SW_CORES=4-7 SW_MEM_GB=1 swarm/sw run X73 swarm/X73/review/late/os_faces.py > swarm/X73/review/late/os_faces.txt 2>&1   # about 3 s
