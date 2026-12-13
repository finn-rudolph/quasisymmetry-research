#!/usr/bin/env bash
# Run from the repository root. Never use an existing transcript as an input.
set -eu
export SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
lane=swarm/X159
mkdir -p "$lane/scratch"
verify_x159() {
    script_name=$1
    log_name=$2
    shift 2
    echo "$script_name $*"
    log="$lane/scratch/$log_name.tmp"
    if ! swarm/sw run X159 -u "$lane/$script_name.py" "$@" > "$log" 2>&1
    then
        tail -24 "$log"
        echo "unfinished at $script_name"
        exit 3
    fi
    mv "$log" "$lane/$log_name.txt"
}
for script in engine bridge exception fast fastfree tilt membership classify steep wide wideB other origin station indicial dominant balances hfront hfull hcurves
do
    verify_x159 "$script" "$script"
done
verify_x159 hfseries hfseries 18
verify_x159 hfbase hfbase 18
verify_x159 hfcert hfcert 20 15 15
verify_x159 hinv hinv
verify_x159 invseries invseries 16
verify_x159 invrank invrank 7
verify_x159 invnorm invnorm 0 8
verify_x159 invodd invodd
verify_x159 hfnormal hfnormal
verify_x159 hfnull hfnull
verify_x159 hexc hexc 8
verify_x159 hzero hzero 1 12
verify_x159 hminus hminus
verify_x159 hgraph hgraph
verify_x159 hoddcheck hoddbroad broad
verify_x159 hoddcheck hoddcheck
echo 'X159 checks finished.'
