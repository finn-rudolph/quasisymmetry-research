#!/usr/bin/env bash
# First test of the X88 brief writer: rerun X75's certificates behind dim S <= 3 for orbit closures.
cd "$(git rev-parse --show-toplevel)"
O=swarm/X88/brief/rerun
run() { name=$1; shift; start=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run X88 "$@" > $O/$name.txt 2>&1; rc=$?; echo "$name rc=$rc $(( $(date +%s)-start ))s" >> $O/TIMES.txt; }
: > $O/TIMES.txt
for k in curve surface cylinder affine; do run position_$k swarm/X75/position_curve.py $k; done
run mixed_velocity_65537 swarm/X75/mixed_velocity.py
run mixed_velocity_65521 swarm/X75/mixed_velocity.py --prime 65521
run mixed_velocity_full swarm/X75/mixed_velocity.py --full
run velocity_ends swarm/X75/velocity_ends.py
run velocity_ends_axial swarm/X75/velocity_ends.py --axial
run velocity_ends_integrate swarm/X75/velocity_ends.py --integrate
run velocity_ends_double swarm/X75/velocity_ends.py --double
run velocity_ends_finite swarm/X75/velocity_ends_finite.py
run velocity_boundary_hilbert swarm/X75/velocity_boundary_hilbert.py
run height_projections swarm/X75/height_projections.py
run projective_slice swarm/X75/height_projections.py --projective 7 --prime 65537
echo DONE >> $O/TIMES.txt
