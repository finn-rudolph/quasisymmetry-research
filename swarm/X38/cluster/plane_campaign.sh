# Last updated 2026-11-21 10:16 by X38 (Codex)
# From repository root. The orchestrator alone sets X38_SCHEDULER=1 under Slurm.
set -euo pipefail
x38_phase=$1
x38_prime=$2
case "$x38_prime" in 2147483647|2147483629) ;; *) exit 2;; esac
x38_base="swarm/X38/work/plane_campaign/$x38_prime"
mkdir -p "$x38_base"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 MALLOC_ARENA_MAX=2
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
runpy() {
    if [ "${X38_SCHEDULER:-0}" = 1 ]; then
        # Scheduler affinity and job resource limits replace the workstation lane wrapper.
        test -n "${SLURM_JOB_ID:-}" || { echo 'Scheduler mode requires a Slurm job'; exit 2; }
        python "$@"
    else
        swarm/sw run X38 "$@"
    fi
}
case "$x38_phase" in
    bootstrap)
        export SW_TIMEOUT=1800
        runpy swarm/M60/exp60.py 11 sym sym sym "$x38_base/raw11.json"
        runpy swarm/M60/core60.py "$x38_base/raw11.json" "$x38_prime" t u v "$x38_base/core.pkl" --order lin
        runpy swarm/X38/probe.py convert "$x38_base/core.pkl" "$x38_base/line.json" -- 3,0 -7,2 2,11
        runpy swarm/X38/probe.py support "$x38_base/line.json" "$x38_base/support.json" --weighted --weights 2,1,3,2,5,1 --prime "$x38_prime"
        for x38_order in degasc degasc_rev degasc_r7; do
            runpy swarm/X38/campaign.py prepare "$x38_base/core.pkl" "$x38_base/line.json" "$x38_base/support.json" "$x38_base/$x38_order" --order "$x38_order"
        done
        ;;
    block)
        export SW_TIMEOUT=600
        runpy swarm/X38/campaign.py block "$x38_base/$3/plan.txt" "$4"
        ;;
    reduce)
        export SW_TIMEOUT=3600
        runpy swarm/X38/campaign.py reduce "$x38_base/$3/plan.txt"
        ;;
    resultant|merge)
        export SW_TIMEOUT=10800
        x38_args=(swarm/X38/closure.py close
            "$x38_base/degasc/D.npz" "$x38_base/degasc_rev/D.npz" "$x38_base/degasc_r7/D.npz"
            --prime "$x38_prime" --transpose --vertical 6 -12 --chunk 8192
            --require-global --fibre-limit 2000 --save "$x38_base/closure")
        if [ "$x38_phase" = resultant ]; then x38_args+=(--pair "$3"); else x38_args+=(--merge); fi
        runpy "${x38_args[@]}"
        ;;
    *) echo 'phase: bootstrap | block ORDER INDEX | reduce ORDER | resultant PAIR | merge'; exit 2;;
esac
