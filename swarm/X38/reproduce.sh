# Last updated 2026-11-21 09:38 by X38 (Codex)
# Run from the repository root: bash swarm/X38/reproduce.sh
# Rebuilds the principal two-prime experiment and a complete plane-sample calibration.
set -euo pipefail
mkdir -p swarm/X38/work swarm/X38/runs swarm/X38/runs/calibration
export SW_TIMEOUT=600
runlog() {
    local x38_log=$1
    shift
    swarm/sw run X38 "$@" > "swarm/X38/runs/$x38_log.txt" 2>&1
}
runlog export11 swarm/M60/exp60.py 11 sym sym sym swarm/X38/work/raw11.json
for x38_p in 2147483647 2147483629; do
    if [ "$x38_p" = 2147483647 ]; then
        x38_core=swarm/X38/work/core11.pkl
        x38_sys=swarm/X38/work/l11.json
        x38_supp=swarm/X38/work/l11_w2,1,3,2,5,1.supp
        x38_prefix=l11_best
    else
        x38_core=swarm/X38/work/core11_p2.pkl
        x38_sys=swarm/X38/work/l11_p2.json
        x38_supp=swarm/X38/work/l11_p2.supp
        x38_prefix=l11_p2
    fi
    runlog "core11_rebuild_$x38_p" swarm/M60/core60.py swarm/X38/work/raw11.json "$x38_p" t u v "$x38_core" --order lin
    runlog "${x38_prefix}_convert" swarm/X38/probe.py convert "$x38_core" "$x38_sys" -- 3,0 -7,2 2,11
    runlog "${x38_prefix}_support" swarm/X38/probe.py support "$x38_sys" "$x38_supp" --weighted --weights 2,1,3,2,5,1 --prime "$x38_p"
    for x38_order in degasc degasc_rev; do
        x38_tag="${x38_prefix}_${x38_order}"
        x38_st="swarm/X38/work/$x38_tag.st"
        x38_ser="swarm/X38/work/${x38_tag}_ser"
        x38_D="swarm/X38/runs/D_$x38_tag.txt"
        runlog "${x38_tag}_struct" swarm/X38/probe.py struct "$x38_sys" "$x38_supp" "$x38_st" --order "$x38_order" --prime "$x38_p"
        runlog "${x38_tag}_replay_series" swarm/X38/probe.py series "$x38_sys" "$x38_st" "$x38_ser" --N 4000 --prime "$x38_p"
        runlog "${x38_tag}_degree" swarm/X38/probe.py degree "${x38_ser}_${x38_p}.npz" --tails --save "$x38_D"
        runlog "${x38_tag}_verify" swarm/X38/probe.py verify "$x38_sys" "$x38_st" "${x38_ser}_${x38_p}.npz" "$x38_D"
    done
    runlog "${x38_prefix}_gcd" swarm/X38/probe.py gcd "swarm/X38/runs/D_${x38_prefix}_degasc.txt" "swarm/X38/runs/D_${x38_prefix}_degasc_rev.txt"
    for x38_g in 6 -12; do
        runlog "wline_${x38_p}_${x38_g}" swarm/X38/prior/wline10.py "$x38_p" 3,0 "${x38_g},0" 0,1 2,4,1,3,2 "swarm/X38/work/wline_${x38_p}_${x38_g}.ms" 2 120
        rg -q '^unit True' "swarm/X38/runs/wline_${x38_p}_${x38_g}.txt"
        runlog "special_${x38_p}_${x38_g}_convert" swarm/X38/probe.py convert "$x38_core" "swarm/X38/work/special_${x38_p}_${x38_g}.json" -- 3,0 "${x38_g},0" 0,1
        runlog "special_${x38_p}_${x38_g}_rank" swarm/X38/probe.py rank "swarm/X38/work/special_${x38_p}_${x38_g}.json" "$x38_supp" --prime "$x38_p" --point 17
    done
done
runlog l11_g_convert swarm/X38/probe.py convert swarm/X38/work/core11.pkl swarm/X38/work/l11_g.json -- 3,0 0,1 2,0
runlog l11_s_convert swarm/X38/probe.py convert swarm/X38/work/core11.pkl swarm/X38/work/l11_s.json -- 3,0 -7,0 0,1
for x38_coord in g s; do
    runlog "l11_${x38_coord}_rebind" swarm/X38/probe.py rebind swarm/X38/work/l11_best_degasc.st "swarm/X38/work/l11_${x38_coord}.json" "swarm/X38/work/l11_${x38_coord}.st"
    runlog "l11_${x38_coord}_replay_series" swarm/X38/probe.py series "swarm/X38/work/l11_${x38_coord}.json" "swarm/X38/work/l11_${x38_coord}.st" "swarm/X38/work/l11_${x38_coord}_replay" --N 3600
    runlog "l11_${x38_coord}_degree" swarm/X38/probe.py degree "swarm/X38/work/l11_${x38_coord}_replay_2147483647.npz" --tails --save "swarm/X38/runs/D_l11_${x38_coord}.txt"
done
runlog l11_best_prune swarm/X38/probe.py prune swarm/X38/work/l11.json swarm/X38/work/l11_best_degasc.st swarm/X38/work/l11_best_pruned.supp --other swarm/X38/work/l11_g.json --points 2
runlog l11_best_pruned_struct swarm/X38/probe.py struct swarm/X38/work/l11.json swarm/X38/work/l11_best_pruned.supp swarm/X38/work/l11_best_pruned.st
runlog sample_v101_replay swarm/X38/plane_samples.py sample swarm/X38/work/core11.pkl swarm/X38/work/l11_best_pruned.st swarm/X38/runs/calibration v101_replay --axis s --fixed 101 --N 2300
