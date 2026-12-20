#!/bin/bash
# referee reruns of M311's quick scripts on copies (review/), cores 12-13
cd "$(git rev-parse --show-toplevel)"
R=swarm/M311/review
run() { out=$1; shift; s=$(date +%s); SW_CORES=12-13 swarm/sw run M311 "$@" > $R/$out 2>&1; echo "$out rc=$? $(( $(date +%s)-s ))s" >> $R/timing.txt; }
: > $R/timing.txt
run slab_xi_rerun.txt $R/slab_xi.py
run cyl_kernel_rerun.txt $R/cyl_kernel.py
run cyl_kernel_ell2_rerun.txt $R/cyl_kernel.py 2
run indicial_ell_rerun.txt $R/indicial_ell.py
run cyl_shear_rerun.txt $R/cyl_shear.py
run level_check_rerun.txt $R/level_check.py
run helical_formal_rerun.txt $R/helical_formal.py
run helical_order_P4_rerun.txt $R/helical_order.py 4 15
run helical_order_rho6_rerun.txt $R/helical_order.py 3 15 -12/25 2
