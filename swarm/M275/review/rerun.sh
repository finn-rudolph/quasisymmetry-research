#!/bin/bash
set -eu
R=swarm/M275/review
mkdir -p "$R/copy"
cp swarm/M275/lane/code/*.py "$R/copy/"
run_copy() {
    echo "$@"
    start=$SECONDS
    local filename=$1
    shift
    swarm/sw run M275 -u -W ignore "$R/copy/$filename" "$@"
    echo "completed in $((SECONDS-start)) s"
}
for script in check_axis_frame check_current_criterion check_example_module check_orthogonal_killing check_o2_note check_identities2 check_surface explore_no_parallel_current explore_no_parallel_current_general explore_no_parallel_current_allE; do
    run_copy "$script.py"
done
run_copy linear_rigidity.py 5 8
run_copy check_identities.py T8 T4 TS0
run_copy deformation_module.py --only 1,2,3,4,5,6,7,8,9,10 5 7 9
run_copy deformation_module.py --only 6 11
for base in 4/3,-2/5,3/7 7/5,1/3,-2/7 -5/4,3/5,1/2; do
    run_copy deformation_module.py --only 1,2,4 --base "$base" 9
done
