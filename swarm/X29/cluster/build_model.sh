#!/usr/bin/env bash
# Clean-checkout reproduction. No high-memory bypass of swarm/sw.
set -euo pipefail
case_name=${1:?usage: build_model.sh generic-s|a0-sw [PRIME]}
prime=${2:-32003}
seconds=${X29_CLUSTER_SECONDS:-10800}
[[ $prime =~ ^[0-9]+$ && $seconds =~ ^[0-9]+$ ]] || exit 2
((seconds>=1 && seconds<=10800)) || exit 2
case "$case_name" in
  generic-s)
    tag=cluster_generic_s_p${prime}
    arguments=(--pars 1,1,1,1,1 --free s --localize s)
    ;;
  a0-sw)
    tag=cluster_a0_sw_p${prime}
    arguments=(--pars 0,1,1,2,1 --free s,w --localize s,w --relations 'h=2+w;omega=2-s')
    ;;
  *) exit 2 ;;
esac
SW_TIMEOUT="$seconds" SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_compact.py \
  --stage 11 --prime "$prime" --tag "$tag" --checkpoint-from 9 "${arguments[@]}" \
  > "swarm/X29/runs/${tag}_build.txt" 2>&1
